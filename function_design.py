
def analyze_password(password, min_length=8, require_digit=True, require_upper=True, require_symbol=False, banned_words=None):
    active_rules = require_digit + 1
    missing = []
    if len(password) < min_length:
        missing.append('min_len')

    if require_digit:
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
        if not has_digit:
            missing.append('require_digit')

    if not missing:
        return True, 100, missing
    else:
        return False, (active_rules - len(missing))/active_rules * 100, missing


print(analyze_password("heslo12345"))
print(analyze_password("hesloooo"))
print(analyze_password("heslo"))
print(analyze_password("hes12345lo"))