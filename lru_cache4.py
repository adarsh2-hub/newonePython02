from functools import lru_cache
@lru_cache(maxsize=None)
def factorial(n):
    print("Calculating..")
    if n==0:
        return 1
    return n*(factorial(n-1))
print(factorial(5))
print(factorial(5))