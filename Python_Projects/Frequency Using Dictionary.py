#Frequency
word = "banana"
freq = {}
for ch in word:
    freq[ch] = freq.get(ch,0) + 1

print(freq)

#Frequency number
nums = [1,2,3,4,5,1,4,3,6,1,3]
freq = {}
for num in nums:
    freq[num] = freq.get(num,0)+1

print(freq)