# Student Registration System
class AgeError(Exception):
   pass
class Mark(Exception):
   pass
class Name(Exception):
   pass
try:
    name = str(input("Enter your name: "))
    if not name.isalpha():
       raise Name("Only give letters as input , number and others are not allowed")
    age = int(input("Enter your Age: "))
    if not age >= 18:
     raise AgeError("Age must be 18 or above")
    mark = int(input("Enter your mark: "))
    if mark < 1 or mark > 101:
       raise Mark("Marks should be in 1 to 100")

except AgeError as e:
   print(e)
except Mark as e:
   print(e)
except ValueError:
   print("Age and mark must be a number,please enter only numeric values")
except Name as e:
   print(e)
else:
   print("Registration Successful")
   print("Name: ",name)
   print("Age: ",age)
   print("Mark: ",mark)
finally:
   print("Program Ended")