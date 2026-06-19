
def factorial(n):
    if n == 1:
        return n
    else:
        return n * factorial(n-1)
        
print("Factorial is:",factorial(5))