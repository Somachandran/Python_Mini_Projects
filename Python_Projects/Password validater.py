#Password validater 
passw = "Python@123"
has_upper = False
has_lower = False
has_digit = False
has_special = False
special = "!@#$%^&*"
for ch in passw:

    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif ch in special:
        has_special = True

if len(passw) >= 8 and has_special and has_digit and has_lower and has_upper:
    print("Valid Password")
else:
    print("Invalid Password")