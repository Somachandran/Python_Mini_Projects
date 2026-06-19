#If-else
age = int(input("Enter your age:"))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not Eligible to vote .")

#short-hand if
age = 16
result = "Adult" if age >= 18 else "Minor"
print(result)