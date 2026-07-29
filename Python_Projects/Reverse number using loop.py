#reverse number
num = 1234
reverse = 0
while num > 0:
    digit = num % 10 # Get the last digit
    reverse = reverse * 10 + digit
    num //= 10 # Remove the last digit
print(reverse) 
