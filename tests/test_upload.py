import io
import json
import time
import zipfile
from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from backend.main import create_app
from backend.db import connection
from backend.rpg import noesis_ingest as ingest

NOTES = '''Speed: The distance travelled per unit time, measured in metres per second.
Velocity: The rate of change of position with a specified direction.
Acceleration: The rate of change of velocity over an elapsed time interval.
Distance: The total length of the path travelled by an object.
'''


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    monkeypatch.setenv('NOESIS_DISABLE_MODEL', '1')


def wait(client, job):
    for _ in range(150):
        result = client.get('/rpg/noesis/ingest/' + job['job_id'] + '?lang=en')
        assert result.status_code == 200
        job = result.json()
        if job['status'] != 'running':
            return job
        time.sleep(.03)
    pytest.fail('Import failed to finish')


def file_content(extension):
    output = io.BytesIO()
    if extension in ('txt', 'md'):
        return NOTES.encode()
    if extension == 'docx':
        from docx import Document
        doc = Document()
        for line in NOTES.splitlines():
            doc.add_paragraph(line)
        doc.save(output)
    elif extension == 'pptx':
        from pptx import Presentation
        from pptx.util import Inches
        doc = Presentation()
        slide = doc.slides.add_slide(doc.slide_layouts[6])
        box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(5))
        box.text_frame.text = NOTES
        doc.save(output)
    elif extension == 'pdf':
        from pypdf import PdfWriter
        from pypdf.generic import NameObject, DictionaryObject, DecodedStreamObject
        writer = PdfWriter()
        page = writer.add_blank_page(width=612, height=792)
        font = DictionaryObject({NameObject('/Type'): NameObject('/Font'), NameObject('/Subtype'): NameObject('/Type1'), NameObject('/BaseFont'): NameObject('/Helvetica')})
        page[NameObject('/Resources')] = DictionaryObject({NameObject('/Font'): DictionaryObject({NameObject('/F1'): font})})
        stream = DecodedStreamObject()
        stream.set_data(('BT /F1 12 Tf 40 740 Td ' + ' 0 -20 Td '.join('(' + line + ') Tj' for line in NOTES.splitlines()) + ' ET').encode())
        page[NameObject('/Contents')] = writer._add_object(stream)
        writer.write(output)
    return output.getvalue()


@pytest.mark.parametrize('extension', ['txt', 'md', 'docx', 'pptx', 'pdf'])
def test_formats_create_playable_course_preserve_source_and_hide_answers(tmp_path, extension):
    with TestClient(create_app(data_dir=tmp_path, dev=False)) as client:
        original = client.post('/rpg/noesis/campaigns', json={}).json()
        response = client.post('/rpg/noesis/ingest',
            files=[('files', (f'motion.{extension}', file_content(extension)))],
            data={'lang': 'en', 'difficulty': 'standard', 'faction_id': 'arbiter'})
        assert response.status_code == 202, response.text
        job = wait(client, response.json())
        assert job['status'] == 'completed', job.get('error')
        assert '_store' not in job
        campaign = job['campaign']; cid = campaign['campaign_id']
        assert campaign['course_source'] == 'uploaded' and campaign['difficulty'] == 'standard'
        assert campaign['faction_id'] == 'arbiter' and campaign['generation_mode'] == 'local'
        nodes = campaign['chapters'][0]['nodes']
        assert len(nodes) == 4
        assert all(f'motion.{extension}' in n['manual']['source'] for n in nodes)
        assert all('correct' not in q and 'explanation' not in q for n in nodes for q in n['questions'])
        assert client.post(f'/rpg/noesis/campaigns/{cid}/battle/start', json={'node_id': nodes[0]['id']}).status_code == 200
        result = client.post(f'/rpg/noesis/campaigns/{cid}/battle/turn', json={'choice_index': 0})
        assert result.status_code == 200 and result.json()['campaign']['stats_log']['total_answers'] == 1
        localized = client.post(f'/rpg/noesis/campaigns/{cid}/language', json={'lang': 'zh'}).json()
        assert localized['course_source'] == 'uploaded' and localized['content_lang'] == 'en'
        assert localized['chapters'][0]['nodes'][0]['questions'] == nodes[0]['questions']
        assert client.get('/rpg/noesis/campaigns/' + original['campaign_id']).json() == original


def test_invalid_files_and_limits_never_create_campaigns(tmp_path):
    with TestClient(create_app(data_dir=tmp_path, dev=False)) as client:
        def post(name, content, **data):
            return client.post('/rpg/noesis/ingest', files=[('files', (name, content))], data={'lang': 'en', **data})
        assert post('empty.txt', b'').status_code == 422
        assert post('run.exe', b'payload').status_code == 415
        assert post('a.txt', NOTES.encode(), difficulty='invalid').status_code == 422
        assert post('a.txt', b'x' * (10 * 1024 * 1024 + 1)).status_code == 413
        assert client.post('/rpg/noesis/ingest', content=b'ignored', headers={'Content-Length': str(22 * 1024 * 1024)}).status_code == 413
        for name, content in [('fake.pdf', b'not a PDF'), ('fake.docx', b'not a zip'), ('short.txt', b'Hello world.')]:
            job = wait(client, post(name, content).json())
            assert job['status'] == 'failed'
        with connection(client.app) as conn:
            assert conn.execute('SELECT count(*) FROM noesis_campaigns').fetchone()[0] == 0


def test_macro_office_rejected_and_store_jobs_isolated(tmp_path):
    original = file_content('docx')
    buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(original)) as source, zipfile.ZipFile(buf, 'w') as output:
        for name in source.namelist():
            output.writestr(name, source.read(name))
        output.writestr('word/vbaProject.bin', b'not executable')
    with TestClient(create_app(data_dir=tmp_path/'one', dev=False)) as client:
        response = client.post('/rpg/noesis/ingest', files=[('files', ('macro.docx', buf.getvalue()))], data={'lang': 'en'})
        job = wait(client, response.json())
        assert job['status'] == 'failed'
        with TestClient(create_app(data_dir=tmp_path/'two', dev=False)) as other:
            assert other.get('/rpg/noesis/ingest/' + job['job_id']).status_code == 404


def test_model_failure_is_not_reported_as_ai_success(tmp_path, monkeypatch):
    monkeypatch.setattr(ingest, 'resolve_llm_config', lambda: {'model': 'text-model', 'provider': 'custom'})
    def fail(*args, **kwargs):
        raise RuntimeError('synthetic upstream failure')
    monkeypatch.setattr(ingest, '_call_llm_json', fail)
    with TestClient(create_app(data_dir=tmp_path, dev=False)) as client:
        r = client.post('/rpg/noesis/ingest', files=[('files', ('motion.txt', NOTES.encode()))], data={'lang': 'en'})
        job = wait(client, r.json())
        assert job['status'] == 'failed' and 'model' in job['error']
        with connection(client.app) as conn:
            assert conn.execute('SELECT count(*) FROM noesis_campaigns').fetchone()[0] == 0


def test_dev_import_registration_rollback(tmp_path, monkeypatch):
    from backend.rpg import noesis_dev
    monkeypatch.setenv('NOESIS_DEV_DATA_DIR', str(tmp_path/'dev'))
    monkeypatch.setenv('NOESIS_DEV_SOURCE_DIR', str(tmp_path/'source'))
    def fail(*args):
        raise RuntimeError('synthetic registry failure')
    monkeypatch.setattr(noesis_dev, 'register_save', fail)
    with TestClient(create_app(data_dir=tmp_path/'source', dev=True)) as client:
        r = client.post('/rpg/noesis/ingest', files=[('files', ('motion.txt', NOTES.encode()))], data={'lang': 'en'})
        assert wait(client, r.json())['status'] == 'failed'
        with connection(client.app) as conn:
            assert conn.execute('SELECT count(*) FROM noesis_campaigns').fetchone()[0] == 0


def test_import_concurrency_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(ingest, '_INGEST_JOBS', {
        'one': {'status': 'running'}, 'two': {'status': 'running'},
    })
    with TestClient(create_app(data_dir=tmp_path, dev=False)) as client:
        r = client.post('/rpg/noesis/ingest', files=[('files', ('motion.txt', NOTES.encode()))], data={'lang': 'en'})
        assert r.status_code == 429
