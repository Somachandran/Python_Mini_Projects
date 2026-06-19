#check Anagram
l1 =list(("listen")) 
l2 = list(("silent"))
l1.sort()
l2.sort()
print(l1,l2)
print(type(l1))

if l1 == l2:
 print("Anagram")
else:
 print("Not an Anagram")