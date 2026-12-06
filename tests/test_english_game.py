from copy import deepcopy
import json

import pytest
from fastapi.testclient import TestClient

from backend.main import create_app
from backend.rpg import noesis_engine as engine
from backend.rpg.english_course import get_chapters


def test_course_language_editions_preserve_answers_and_are_independent():
    zh, en = get_chapters('zh'), get_chapters('en')
    assert len(zh) == 3
    assert sum(len(c['nodes']) for c in zh) == 18
    ids = set()
    for chz, che in zip(zh, en):
        for nz, ne in zip(chz['nodes'], che['nodes']):
            assert nz['id'] == ne['id']
            assert all(nz['manual'].values())
            for qz, qe in zip(nz['questions'], ne['questions']):
                assert qz['id'] == qe['id'] and qz['id'] not in ids
                ids.add(qz['id'])
                assert qz['options'] == qe['options'] and qz['correct'] == qe['correct']
                assert len(set(qz['options'])) == 4 and qz['difficulty'] == 'easy'
                assert qz['options'][qz['correct']] in qz['explanation']
    assert len(ids) == 36
    zh[0]['nodes'][0]['questions'][0]['options'][0] = 'mutated'
    assert get_chapters()[0]['nodes'][0]['questions'][0]['options'][0] != 'mutated'


@pytest.mark.parametrize('faction', ['lumina', 'axiom', 'arbiter'])
@pytest.mark.parametrize('lang', ['zh', 'en'])
def test_real_battle_and_language_switch_keep_beginner_progress(faction, lang):
    state = engine.create_campaign(faction, content_lang=lang)
    battle = engine.start_battle(state, 'ch-1', 'en1-n1')
    assert battle['enemy_max_hp'] == 4
    assert battle['enemy_intent']['dmg'] <= 1
    assert 'correct' not in battle['current_question']
    original_id = battle['battle_id']
    engine.switch_language(state, 'en' if lang == 'zh' else 'zh')
    assert state['active_battle']['battle_id'] == original_id
    assert state['active_battle']['enemy_intent']['dmg'] <= 1
    for _ in range(20):
        active = state['active_battle']
        _, node = engine._find_node_anywhere(state, active['current_question_node_id'])
        question = engine._find_question(node, active['current_question_id'])
        result = engine.resolve_battle_turn(state, 'standard', question['correct'])
        if state['active_battle'] is None: break
    assert state['active_battle'] is None
    assert state['stats_log']['battles_won'] == 1
    assert state['stats_log']['total_answers'] == state['stats_log']['correct_answers'] > 0


def test_beginner_reduces_difficulty_without_inventing_answers():
    easy = engine.create_campaign('arbiter')
    normal = engine.create_campaign('arbiter', difficulty='standard')
    be = engine.start_battle(easy, 'ch-1', 'en1-n1')
    bn = engine.start_battle(normal, 'ch-1', 'en1-n1')
    assert be['enemy_max_hp'] < bn['enemy_max_hp']
    engine.resolve_battle_turn(easy, 'standard', 0)
    engine.resolve_battle_turn(normal, 'standard', 0)
    assert easy['stats_log']['correct_answers'] == normal['stats_log']['correct_answers'] == 0
    assert easy['active_battle']['player_hp'] > normal['active_battle']['player_hp']
    assert easy['weakness_rifts']
    assert easy['active_battle']['enemy_intent']['shield_gain'] == 1
    engine.switch_language(easy, 'en')
    assert easy['active_battle']['enemy_intent']['shield_gain'] == 1


def test_http_boundaries_hidden_answers_and_saved_difficulty(tmp_path):
    with TestClient(create_app(data_dir=tmp_path, dev=False)) as client:
        assert client.get('/health').json()['service'] == 'noesis-matrix'
        assert client.get('/').status_code == 200
        for path in ('/materials', '/docs', '/openapi.json', '/rpg/noesis/dev/saves'):
            assert client.get(path).status_code == 404
        assert client.post('/rpg/noesis/ingest').status_code == 422
        catalog = client.get('/rpg/noesis/catalog').json()
        assert all('correct' not in q for ally in catalog['allies'] for q in ally['trial_questions'])
        assert client.post('/rpg/noesis/campaigns', json={'difficulty': 'impossible'}).status_code == 422
        response = client.post('/rpg/noesis/campaigns', json={'lang': 'en', 'difficulty': 'standard'})
        assert response.status_code == 201
        assert response.headers['content-encoding'] == 'gzip'
        view = response.json()
        assert view['difficulty'] == 'standard'
        assert all('correct' not in q for c in view['chapters'] for n in c['nodes'] for q in n['questions'])
        cid = view['campaign_id']
        assert client.get(f'/rpg/noesis/campaigns/{cid}').json()['difficulty'] == 'standard'
        assert client.post(f'/rpg/noesis/campaigns/{cid}/language', json={'lang':'zh'}).json()['difficulty'] == 'standard'
