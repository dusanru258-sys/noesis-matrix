"""Build readable public competition pages from the actual Markdown deliverables."""
from pathlib import Path
import re
import shutil
from urllib.parse import quote
import markdown

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'public/competition'
PAGES = {'README.md': 'readme.html', 'competition/AI_LOG.md': 'ai-log.html',
         'competition/FEEDBACK.md': 'feedback.html', 'competition/DEPLOYMENT.md': 'deployment.html',
         'competition/VERIFICATION.md': 'verification.html', 'THIRD_PARTY_NOTICES.md': 'notices.html'}
STYLE = '''body{margin:0;background:#091322;color:#e4edf7;font:16px/1.8 system-ui,sans-serif}
main{max-width:900px;margin:auto;padding:24px 20px 64px}a{color:#7be7ff}h1,h2,h3{line-height:1.3}
h2{margin-top:36px}nav{display:flex;flex-wrap:wrap;gap:16px;border-bottom:1px solid #37516a;padding-bottom:16px}
blockquote{margin:16px 0;border-left:3px solid #7be7ff;padding:8px 18px;background:#15253b}
pre{overflow:auto;background:#15253b;padding:16px;border-radius:8px}code{font-size:.9em}
table{border-collapse:collapse;width:100%;display:block;overflow:auto}th,td{border:1px solid #37516a;padding:10px;min-width:100px;vertical-align:top}img{max-width:100%}
@media(max-width:600px){body{font-size:15px}main{padding:20px 14px}td{min-width:150px}}
'''


def build():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for source, filename in PAGES.items():
        path = ROOT / source
        if not path.exists(): continue
        html = markdown.markdown(path.read_text(encoding='utf-8'), extensions=['tables', 'fenced_code', 'nl2br'])
        def href(match):
            link = match.group(1)
            if link.startswith(('http:', 'https:', '#', '/')): return match.group(0)
            resolved = (path.parent / link).resolve()
            try: relative = resolved.relative_to(ROOT).as_posix()
            except ValueError: return match.group(0)
            if relative in PAGES: return 'href="/competition/' + PAGES[relative] + '"'
            if relative.startswith('competition/evidence/'): return 'href="/' + quote(relative) + '"'
            return match.group(0)
        html = re.sub(r'href="([^"]+)"', href, html)
        page = ('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                '<title>Noesis Matrix — Competition</title><style>' + STYLE + '</style><main><nav>'
                '<a href="/rpg/noesis/">开始试玩 / Play</a><a href="/competition/readme.html">README</a>'
                '<a href="/competition/ai-log.html">AI 日志 / AI log</a><a href="/competition/feedback.html">反馈 / Feedback</a>'
                '</nav>' + html + '</main></html>')
        (OUTPUT / filename).write_text(page, encoding='utf-8')
    shutil.copy2(OUTPUT / 'readme.html', OUTPUT / 'about.html')
    for path in (ROOT / 'competition/evidence').glob('*'):
        if path.is_file() and path.suffix in {'.json', '.png'}:
            (OUTPUT / 'evidence').mkdir(exist_ok=True)
            shutil.copy2(path, OUTPUT / 'evidence' / path.name)


if __name__ == '__main__': build()
