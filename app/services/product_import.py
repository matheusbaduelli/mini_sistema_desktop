import pandas as pd

REQUIRED_COLS = {'SKU', 'Produto', 'PrecoUnit', 'Unidade', 'Estoque'}

def import_products_from_excel(path):
    df = pd.read_excel(path, engine='openpyxl')
    cols = set(df.columns)
    if not REQUIRED_COLS.issubset(cols):
        missing = REQUIRED_COLS - cols
        raise ValueError(f'Missing columns: {missing}')
    products = []
    for _, row in df.iterrows():
        products.append({
            'sku': str(row['SKU']),
            'produto': str(row['Produto']),
            'preco_unit': float(row['PrecoUnit']),
            'unidade': str(row['Unidade']),
            'estoque': int(row['Estoque'])
        })
    return products
