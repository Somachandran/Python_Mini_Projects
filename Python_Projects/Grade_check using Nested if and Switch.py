mark = int(input("Enter your Mark:"))
if mark > 90:
    print("Grade A")
elif mark > 70:
    print("Grade B")
elif mark > 50:
    print("Grade C")
elif mark > 35:
    print("pass.... ")
else:
    print("fail...")

#using match like switch
mark = 80
match mark:
      case 90 :
            print(" A")
      case 80:
            print("B")
      case 70:
            print("C")
