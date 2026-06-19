#Student Grade System
marks = [90,80,70,60,50]
max = marks[0]
min = marks[0]
total = 0
count = 0
for mark in marks:
    if mark > max:
      max.append(mark)
    if mark < min:
      min = mark
    total += mark
    count += 1
average = total / count   
print("Highest:",max)
print("Average:",average)
print("Lowest:",min)
if max in range(95 ,100):
   print("Grade: A")
elif max in range(85,95):
   print("Grade: B")
elif max in range(75,85):
   print("Grade: c")
else:
 print("Fail..")