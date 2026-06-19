num = 153
original = num
sum = 0

while num >0:
    digit = num % 10
    sum = sum +digit ** 3
    num=num //10

if sum == original:
    print("Armstong number")
else:
    print("Not Armstong number")