#1 two sum 
nums = [2,7,11,15]
target = []
for num in nums:
    for num1 in nums[1:]:
        if num1>0 and num >0:
         if num + num1  == 9:
          target.append(num + num1)
          print(nums.index(num)," + ",nums.index(num1)," = ",target)