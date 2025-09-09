import json
from pathlib import Path
from app.config import EMPRESAS_FILE

def _load():
    if not EMPRESAS_FILE.exists():
        return []
    return json.loads(EMPRESAS_FILE.read_text(encoding='utf-8') or '[]')

def _save(data):
    EMPRESAS_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')

def list_companies():
    return _load()

def add_company(company_dict):
    data = _load()
    data.append(company_dict)
    _save(data)

def update_company(company_id, updated_dict):
    data = _load()
    for i,c in enumerate(data):
        if c.get('id') == company_id:
            data[i] = updated_dict
            _save(data)
            return True
    return False

def delete_company(company_id):
    data = _load()
    new = [c for c in data if c.get('id') != company_id]
    _save(new)
