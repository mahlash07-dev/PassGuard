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