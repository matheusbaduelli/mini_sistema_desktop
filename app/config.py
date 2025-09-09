from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)
EMPRESAS_FILE = DATA_DIR / 'empresas.json'
PRODUTOS_FILE = DATA_DIR / 'produtos.json'
PEDIDOS_FILE = DATA_DIR / 'pedidos.json'
