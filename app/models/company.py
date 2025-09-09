from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class Company:
    id: str
    nome: str
    cpf_cnpj: str
    cep: str
    logradouro: str
    numero: str
    bairro: str
    cidade: str
    uf: str
    email: str
    telefone: str

    def to_dict(self):
        return asdict(self)
