#set operations
#union
s1 = {1,2,3,4}
s2 ={4,5,6}
print(s1,s2)
print("Union o",s1|s2)

print("Intersection o",s1 & s2)

print("Difference o",s1 - s2)

print("Symmetric Diffrence o",s1 ^ s2)
  
#ex
cricket = {"Arun","Soma","Sriram"}
football = {"Sriram","Kumar","Ravi"}

print("Both Sports:",cricket&football)
print("Any sports:",cricket|football)