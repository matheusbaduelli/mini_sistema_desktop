import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from app.services import validators

def test_strip_numbers():
    assert validators.strip_numbers('a1b2') == '12'

def test_email():
    assert validators.is_valid_email('test@example.com')
    assert not validators.is_valid_email('bad@com')

def test_phone():
    assert validators.is_valid_phone('(11)91234-5678')
    assert not validators.is_valid_phone('123')

def test_cpf_valid():
    assert validators.is_valid_cpf('529.982.247-25')
    assert not validators.is_valid_cpf('111.111.111-11')

def test_cnpj_valid():
    assert validators.is_valid_cnpj('04.252.011/0001-10')
    assert not validators.is_valid_cnpj('11.111.111/1111-11')
