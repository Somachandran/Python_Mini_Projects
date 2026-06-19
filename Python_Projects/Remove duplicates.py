#remove duplicates
#method 1
x = [1,1,2,3,3,4,5,6,7,5,4]
print(list(set(x)))
#method 2
numbers = [22,33,44,55,33,22,44,66]
unique_no = []
for num in numbers:
    if num not in unique_no:
        unique_no.append(num)
print("unique no:",unique_no)