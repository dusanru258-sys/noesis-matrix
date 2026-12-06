"""Noesis Matrix's self-contained offline game server."""
import gzip
import os
from contextlib import asynccontextmanager
from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from starlette.concurrency import run_in_threadpool

from .db import connection, exclusive_store, initialize
from .rpg.noesis_routes import router
from .model_config import resolve_llm_config
from .upload_boundary import UploadBoundary

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'


@lru_cache(maxsize=32)
def compressed_asset(path, modified, size):
    return gzip.compress(path.read_bytes(), mtime=0)


def accepts_gzip(header):
    for token in header.lower().split(','):
        name, *parameters = token.strip().split(';')
        if name.strip() != 'gzip':
            continue
        try:
            quality = next((float(p.split('=', 1)[1]) for p in parameters if p.strip().startswith('q=')), 1)
        except ValueError:
            continue
        if quality > 0:
            return True
    return False


def create_app(*, data_dir=None, dev=None):
    dev = os.getenv('NOESIS_DEV', '0') == '1' if dev is None else dev
    normal = Path(data_dir or os.getenv('NOESIS_DATA_DIR') or ROOT / '.local/play').resolve()
    source = Path(os.getenv('NOESIS_DEV_SOURCE_DIR') or normal).resolve()
    store = Path(os.getenv('NOESIS_DEV_DATA_DIR') or ROOT / '.local/dev').resolve() if dev else normal
    if dev and (store == source or store in source.parents or source in store.parents):
        raise ValueError('Developer and normal data need separate, non-nested directories.')

    @asynccontextmanager
    async def lifespan(app):
        with exclusive_store(store):
            initialize(app)
            if dev:
                from .rpg.noesis_dev import initialize_dev
                initialize_dev(app)
            yield

    app = FastAPI(title='Noesis Matrix', version='1.0.0', lifespan=lifespan,
                  docs_url='/docs' if dev else None, openapi_url='/openapi.json' if dev else None)
    app.state.db_path = store / 'noesis.sqlite3'
    app.state.data_dir = store
    app.state.noesis_dev = dev
    app.state.noesis_dev_source_db = source / 'noesis.sqlite3'
    app.add_middleware(UploadBoundary)

    @app.middleware('http')
    async def boundary(request: Request, call_next):
        path = request.url.path
        if not dev and (path == '/rpg/noesis/dev' or path.startswith('/rpg/noesis/dev/')):
            return JSONResponse({'error': {'message': 'Developer mode is disabled.'}}, status_code=404)
        if path == '/':
            return RedirectResponse('/rpg/noesis/')
        if path in {'/rpg/noesis/', '/rpg/noesis/index.html'}:
            bundle = PUBLIC / 'rpg/noesis/demo.bundle.js'
            script = f'./demo.bundle.js?v={bundle.stat().st_mtime_ns}' if bundle.exists() else './app.js'
            page = (PUBLIC / 'rpg/noesis/index.html').read_text(encoding='utf-8').replace('./app.js', script)
            return HTMLResponse(page, headers={'Cache-Control': 'no-store'})
        use_gzip = accepts_gzip(request.headers.get('accept-encoding', ''))
        asset = (PUBLIC / path.lstrip('/')).resolve()
        if (request.method == 'GET' and use_gzip and PUBLIC in asset.parents and
                asset.suffix in {'.js', '.mjs', '.css'} and asset.is_file()):
            stat = asset.stat()
            data = await run_in_threadpool(compressed_asset, asset, stat.st_mtime_ns, stat.st_size)
            return Response(data, media_type='text/css' if asset.suffix == '.css' else 'text/javascript',
                            headers={'Content-Encoding': 'gzip', 'Vary': 'Accept-Encoding'})
        response = await call_next(request)
        if (use_gzip and response.headers.get('content-type', '').startswith('application/json') and
                int(response.headers.get('content-length', '0')) >= 1024):
            body = b''.join([chunk async for chunk in response.body_iterator])
            data = await run_in_threadpool(gzip.compress, body, mtime=0)
            headers = dict(response.headers)
            headers.pop('content-length', None)
            headers['content-encoding'] = 'gzip'
            headers['vary'] = ', '.join(filter(None, [headers.get('vary'), 'Accept-Encoding']))
            return Response(data, status_code=response.status_code, headers=headers, background=response.background)
        return response

    @app.get('/health')
    def health():
        with connection(app) as conn:
            conn.execute('SELECT 1')
        return {'service': 'noesis-matrix', 'status': 'ok', 'mode': 'offline',
                'public_demo': not dev, 'noesis_dev': dev, 'external_models': bool(resolve_llm_config()),
                'course_upload': True,
                'course': 'english-starter', 'default_difficulty': 'beginner',
                'launcher_id': os.getenv('NOESIS_LAUNCH_ID')}

    app.include_router(router)
    if dev:
        from .rpg.noesis_dev import router as dev_router
        app.include_router(dev_router)
    app.mount('/', StaticFiles(directory=PUBLIC, html=True), name='noesis')
    return app


app = create_app()
