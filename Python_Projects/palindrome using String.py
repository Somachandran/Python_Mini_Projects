#palindrome using String
text = str(input("Enter a text:"))
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")