import re
import string

def check_length(password):
    if len(password) < 8 :
        return "Weak"
    elif len(password) < 12:
        return "Normal"
    else :
        return"Strong"
    
def has_digit(password):
    for ch in password:
            if ch in string.digits:
                 return True
    return False

def has_upper(password):
    for ch in password:
          if ch in string.ascii_uppercase:
               return True
    return False

def has_lower(password):
    for ch in password:
          if ch in string.ascii_lowercase:
               return True
    return False

def has_symbol(password):
    for ch in password:
          if ch in string.punctuation + " ":
               return True
    return False

def is_common_password(password):
    with open("data/common_passwords.txt", encoding="utf-8") as f:
        common = f.read().splitlines()
    if password.lower() in common:
        return True
    return False

def is_valid_password(password):
    allowed = string.ascii_letters + string.digits + string.punctuation + " "
    for ch in password : 
        if ch not in allowed:
            return False
    return True

def has_sequence(password):
    sequences = ["0123456789", "abcdefghijklmnopqrstuvwxyz", "qwertyuiop", "asdfghjkl", "zxcvbnm"]
    lower = password.lower()
    for seq in sequences:
        for i in range(len(seq) - 4):
            piece = seq[i:i+5]
            if piece in lower or piece[::-1] in lower:
                return True
    return False
def has_repeat(password):
    for i in range(len(password) -2):
        if password[i] == password[i+1] == password [i+2]:
            return True
    return False

def has_word_digits(password):
    return re.fullmatch(["A-Za-z]+[^A-Za-z0-9]?\d+[^A-Za-z0-9]*" , password]) is not None

def analyze_password(password):
    problems = []

    if check_length(password) == "Weak":
        problems.append("too short")
    if not has_digit(password):
        problems.append("no digit")
    if not has_upper(password):
        problems.append("no uppercase")
    if not has_lower(password):
        problems.append("no lowercase")
    if not has_symbol(password):
        problems.append("no symbol")
    if is_common_password(password):
        problems.append("common password")
    if has_sequence(password):
        problems.append("sequence")
    if has_repeat(password):
        problems.append("repeat")
    if has_word_digits(password):
        problems.append("word_digits")

    count = len(problems)
    if count == 0:
        level = "strong"
    elif count <= 2:
        level = "good"
    elif count <= 4:
        level = "normal"
    else:
        level = "weak"

    serious = ["too short", "common password", "sequence", "repeat", "word_digits"]
    for p in problems:
        if p in serious and level in ("strong", "good"):
            level = "normal"

    return {"level": level, "problems": problems}