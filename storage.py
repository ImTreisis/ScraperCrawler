import json
from pathlib import Path

def save_json(filename, data):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'Saved: {path}')

def load_urls(filename):
    data = json.loads(Path(filename).read_text(encoding='utf-8'))
    if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
        raise ValueError('Expected a JSON list of URLs')
    return data
