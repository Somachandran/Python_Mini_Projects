#word frequency
text = "python is easy and python is powerful"
freq = {}
for texts in text.split():
   freq[texts] = freq.get(texts,0) + 1
print (freq)