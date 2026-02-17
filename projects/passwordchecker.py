def password_Check(passwd):
    SpecialSym=['$','@','#','%']
    val = True

    if len(passwd) < 6:
        print('length should not be less than 6')
        val=False

    if len(passwd)>20:
        print('length should not be greater than 20')
        val=False

    has_digit=has_upper=has_lower=has_SpecialSym=False

    for char in passwd:
        if 48 <= ord(char) <= 57:
            has_digit=True
        elif 65 <= ord(char) <= 90:
            has_upper=True  
        elif 97 <= ord(char) <= 122:
            has_lower=True
        elif char in SpecialSym:
            has_SpecialSym=True

    if not has_digit:
        print('Password should have at least one digit')
        val=False

    if not has_upper:
        print('Password should have at least one uppercase letter')
        val=False

    if not has_lower:
        print('Password should have at least one lowercase letter')
        val=False

    if not has_SpecialSym:
        print('Password should have at least one special symbol')
        val=False

    return val

print(password_Check('Geek@123'))