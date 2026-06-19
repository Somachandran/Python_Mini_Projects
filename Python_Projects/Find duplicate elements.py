#find duplicate elements
number = [1,2,3,2,4,5,1]
dup_no = []
nums = []
for num in number:
 if num not in nums:
  nums.append(num)
 else:
  dup_no.append(num)
  
dup_no.sort()
print(dup_no)