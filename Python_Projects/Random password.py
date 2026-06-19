#Random password
import random

ran = "abcdefghijklmnopqrstuvwxyz!@#$%^&*1234567890"
password = ""
for i in range(8):
    password += random.choice(ran)

print("Password is:",password)