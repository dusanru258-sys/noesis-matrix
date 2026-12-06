"""Private, repository-local model configuration. Never return credentials to clients."""
import json
import os
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


def resolve_llm_config():
    if os.getenv('NOESIS_DISABLE_MODEL') == '1':
        return None
    key = os.getenv('NOESIS_LLM_API_KEY') or os.getenv('LLM_API_KEY')
    config = None
    if key:
        config = dict(provider='custom', api_key=key,
                      base_url=os.getenv('NOESIS_LLM_BASE_URL') or os.getenv('LLM_BASE_URL', 'https://api.openai.com/v1'),
                      model=os.getenv('NOESIS_LLM_MODEL') or os.getenv('LLM_TEXT_MODEL', 'gpt-4o-mini'),
                      vision_model=os.getenv('NOESIS_LLM_VISION_MODEL') or os.getenv('LLM_VISION_MODEL', 'gpt-4o-mini'))
    elif os.getenv('DEEPSEEK_API_KEY'):
        config = dict(provider='deepseek', api_key=os.environ['DEEPSEEK_API_KEY'],
                      base_url=os.getenv('DEEPSEEK_BASE_URL', 'https://api.deepseek.com'),
                      model=os.getenv('DEEPSEEK_MODEL', 'deepseek-chat'))
    elif os.getenv('LMUAI_API_KEY'):
        config = dict(provider='lmuai', api_key=os.environ['LMUAI_API_KEY'],
                      base_url=os.getenv('LMUAI_BASE_URL', 'https://api.lmuai.ai/v1'),
                      model=os.getenv('NOESIS_LMUAI_MODEL', 'claude-haiku-4-5'), vision_model='claude-haiku-4-5')
    elif os.getenv('DASHSCOPE_API_KEY'):
        config = dict(provider='dashscope', api_key=os.environ['DASHSCOPE_API_KEY'],
                      base_url='https://dashscope.aliyuncs.com/compatible-mode/v1', model='qwen-plus', vision_model='qwen-vl-plus')
    else:
        path = ROOT / '.local/model.json'
        if path.is_file():
            try:
                config = json.loads(path.read_text(encoding='utf-8-sig'))
            except (OSError, ValueError):
                return None
    if not isinstance(config, dict) or not all(isinstance(config.get(k), str) and config[k].strip()
                                              for k in ('api_key', 'base_url', 'model')):
        return None
    config = {k: v.strip() for k, v in config.items() if isinstance(v, str)}
    url = urlparse(config['base_url'])
    if url.scheme != 'https' or not url.hostname or url.username or url.password:
        return None
    config['base_url'] = config['base_url'].rstrip('/')
    config.setdefault('provider', 'custom')
    config.setdefault('vision_model', config['model'])
    return config
