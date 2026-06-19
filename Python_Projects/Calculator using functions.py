def calculater(a =2,b = 4):
    a = int(input("enter num 1:"))
    b = int(input("enter num 2:"))
    opt = input("Enter a operator:")
    if opt == "+":
       return(a+b) 
    elif opt =="-":
        return(a-b)
    elif opt =="/":
        return(a/b)
    else:
        return("Invalid option.")
print(calculater(2,5))  