import re

def strip_numbers(s: str) -> str:
    return re.sub(r"\D", "", s or "")

def is_valid_email(email: str) -> bool:
    if not email:
        return False
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", email) is not None

def is_valid_phone(phone: str) -> bool:
    s = strip_numbers(phone)
    return len(s) in (10,11)  # DDD+number (10 or 11 digits)

# CPF validation
def is_valid_cpf(cpf: str) -> bool:
    s = strip_numbers(cpf)
    if len(s) != 11:
        return False
    if s == s[0] * 11:
        return False
    def calc(digs):
        ssum = sum(int(a)*b for a,b in zip(digs, range(len(digs)+1,1,-1)))
        res = 11 - (ssum % 11)
        return '0' if res >= 10 else str(res)
    dv1 = calc(s[:9])
    dv2 = calc(s[:9] + dv1)
    return s[-2:] == dv1 + dv2

# CNPJ validation
def is_valid_cnpj(cnpj: str) -> bool:
    s = strip_numbers(cnpj)
    if len(s) != 14:
        return False
    if s == s[0] * 14:
        return False
    def calc(digs, multipliers):
        ssum = sum(int(a)*b for a,b in zip(digs, multipliers))
        res = ssum % 11
        return '0' if res < 2 else str(11 - res)
    mult1 = [5,4,3,2,9,8,7,6,5,4,3,2]
    mult2 = [6] + mult1
    dv1 = calc(s[:12], mult1)
    dv2 = calc(s[:12] + dv1, mult2)
    return s[-2:] == dv1 + dv2
