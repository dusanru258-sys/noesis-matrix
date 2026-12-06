"""Local launcher: open the browser only after this exact server is ready."""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import urllib.request
from uuid import uuid4
import webbrowser


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dev', action='store_true')
    parser.add_argument('--port', type=int, default=8030)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    port = args.port
    for candidate in range(port, port + 30):
        with socket.socket() as probe:
            try:
                probe.bind(('127.0.0.1', candidate))
                port = candidate
                break
            except OSError:
                pass
    else:
        raise SystemExit('No free port found.')
    env = os.environ.copy()
    launch_id = uuid4().hex
    env.update(NOESIS_DEV='1' if args.dev else '0', NOESIS_LAUNCH_ID=launch_id)
    proc = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'backend.main:app', '--host', '127.0.0.1',
                             '--port', str(port), '--workers', '1'], cwd=Path(__file__).parent, env=env)
    base = f'http://127.0.0.1:{port}'
    try:
        for _ in range(100):
            if proc.poll() is not None:
                raise SystemExit('Server stopped before becoming ready.')
            try:
                with urllib.request.urlopen(base + '/health', timeout=.5) as response:
                    health = json.load(response)
                if health.get('launcher_id') == launch_id and health['noesis_dev'] == args.dev:
                    url = base + '/rpg/noesis/' + ('?dev=1' if args.dev else '')
                    print(url, flush=True)
                    if not args.no_browser: webbrowser.open(url)
                    break
            except (OSError, ValueError):
                pass
            time.sleep(.2)
        else:
            raise SystemExit('Server readiness timed out.')
        proc.wait()
    except KeyboardInterrupt:
        pass
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)


if __name__ == '__main__':
    main()
