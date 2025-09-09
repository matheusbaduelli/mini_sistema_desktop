import requests

BRASILAPI_CEP_URL = "https://brasilapi.com.br/api/cep/v2/{cep}"

def lookup_cep(cep: str, timeout: float = 5.0):
    cep_digits = ''.join(filter(str.isdigit, cep or ''))
    if len(cep_digits) != 8:
        return None
    url = BRASILAPI_CEP_URL.format(cep=cep_digits)
    try:
        r = requests.get(url, timeout=timeout)
        if r.status_code == 200:
            data = r.json()
            return {
                'logradouro': data.get('street') or data.get('logradouro'),
                'bairro': data.get('neighborhood') or data.get('bairro'),
                'cidade': data.get('city') or data.get('localidade'),
                'uf': data.get('state') or data.get('uf'),
            }
    except Exception:
        return None
    return None
