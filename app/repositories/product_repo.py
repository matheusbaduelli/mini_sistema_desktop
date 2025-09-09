import json
from app.config import PRODUTOS_FILE

def _load():
    if not PRODUTOS_FILE.exists():
        return []
    return json.loads(PRODUTOS_FILE.read_text(encoding='utf-8') or '[]')

def _save(data):
    PRODUTOS_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')

def list_products():
    return _load()

def save_products(list_of_products):
    _save(list_of_products)
