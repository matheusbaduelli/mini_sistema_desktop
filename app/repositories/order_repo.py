import json
from app.config import PEDIDOS_FILE

def _load():
    if not PEDIDOS_FILE.exists():
        return []
    return json.loads(PEDIDOS_FILE.read_text(encoding='utf-8') or '[]')

def _save(data):
    PEDIDOS_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')

def list_orders():
    return _load()

def add_order(order_dict):
    data = _load()
    data.append(order_dict)
    _save(data)
