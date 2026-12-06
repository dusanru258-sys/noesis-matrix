"""Cap multipart bodies, including requests with no Content-Length, before parsing."""
from starlette.responses import JSONResponse

MAX_REQUEST_BYTES = 21 * 1024 * 1024


class UploadBoundary:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope.get('method') != 'POST' or scope['path'] != '/rpg/noesis/ingest':
            return await self.app(scope, receive, send)
        headers = dict(scope.get('headers', []))
        try:
            declared = int(headers.get(b'content-length', b'0'))
        except ValueError:
            declared = MAX_REQUEST_BYTES + 1
        error = JSONResponse({'detail': '上传内容超过 20 MB。 / Upload exceeds the 20 MB total limit.'}, status_code=413)
        if declared > MAX_REQUEST_BYTES:
            return await error(scope, receive, send)
        # Bound the body once before Starlette spools multipart files to disk.
        parts, size = [], 0
        while True:
            message = await receive()
            if message['type'] == 'http.disconnect':
                return
            data = message.get('body', b'')
            size += len(data)
            if size > MAX_REQUEST_BYTES:
                return await error(scope, receive, send)
            parts.append(message)
            if not message.get('more_body', False):
                break
        async def replay():
            if parts:
                return parts.pop(0)
            return await receive()
        await self.app(scope, replay, send)
