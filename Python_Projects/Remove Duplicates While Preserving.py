#Remove Duplicates While Preserving Order
input = [1,2,2,3,1,4,5]
uninum = []
for num in input:
    if num not in uninum:
        uninum.append(num)
print(uninum)