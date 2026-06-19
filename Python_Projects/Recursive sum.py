#recursive sum

def recsum(n):
    if n == 0:
     return 0
    return n + recsum(n - 1)
print(recsum(5))