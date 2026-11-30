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
          if ch in string.punctuation:
               return True
    return False

def is_common_password(password):
    with open("data/common_passwords.txt", encoding="utf-8") as f:
        common = f.read().splitlines()
    if password.lower() in common:
        return True
    return False

def analyze_password(password):
    problems=[]
    if check_length(password) == "Weak":
        problems.append("too short")
    if not has_digit(password):
        problems.append ("no digit")
    if not has_upper(password):
        problems.append("no uppercase")
    if not has_lower(password):
        problems.append("no lowercase")
    if not has_symbol(password):
        problems.append("no symbol")
    if is_common_password(password):
        problems.append("common password")

    count=len(problems)
    if count==0:
        level="strong"
    elif count <= 2:
        level="good"
    elif count<= 4:
        level="normal"
    else:
        level="weak"

    return {"level":level  , "problems":problems}
         
     