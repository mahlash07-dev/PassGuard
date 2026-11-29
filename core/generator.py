import secrets
import string

def generate_password(length=16 , use_lower=True , use_upper=True , use_digits=True , use_symbols=True):
    groups=[]
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{};:,.?")
    
    all_chars = "".join(groups)
    chars=[]
    for group in groups:
        chars.append(secrets.choice(group))
    if length < len(groups):
        raise ValueError("طول رمز برای این تعداد دسته کم است")
    while len(chars) < length:
        chars.append(secrets.choice(all_chars))
    secrets.SystemRandom().shuffle(chars)
    return"".join(chars)