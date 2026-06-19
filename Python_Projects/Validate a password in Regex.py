#Validate a password
import re
passw = "Abcd!123"
pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*]).{8,}$"
if re.findall(pattern,passw):
    print("Valid Password.")
else:
    print("Invalid Password")