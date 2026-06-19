#palindrome String
text = "hi"
text1 = text[::-1].split()
if text == text1:
 print("Palindrome")
else:
 print("Not a Palindrome")