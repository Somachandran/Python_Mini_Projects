#character Frequency
input = "hello"
freq = {}
for ch in input:
  freq[ch] = freq.get(ch,0)+1
print(freq)