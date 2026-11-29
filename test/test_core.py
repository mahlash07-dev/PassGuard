import string
from core.generator import generate_password

def test_length():
    assert len(generate_password(length=20)) == 20
    
def test_has_digit():
    paswprd=generate_password(length=12)
    has_digit=False
    for ch in paswprd:
        for ch in string.digits:
            has_digit=True
    assert has_digit

def test_two_passwords_differ():
    assert generate_password() != generate_password()