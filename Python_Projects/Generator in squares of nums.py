# Create a generator that returns squares of numbers from 1 to n
def sqr_num(n):
    for j in range(1,n+1): 
        yield j**2
for i in sqr_num(5):
    print(i)