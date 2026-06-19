#most frequent element
nums = [1,1,2,3,3,3,4]
freq ={}
mfreq = ""
for num in nums:
 freq[num] = freq.get(num,0)+1
print(freq)
for key,value1 in freq.items():
 for value2 in list(freq.values())[:1]:
  if  value1 > value2:
   print(value1)