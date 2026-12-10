from functools import lru_cache
@lru_cache(maxsize=5)
def multiply(a,b):
    print("Calculating..")
    return a*b
print(multiply(4,5))
print(multiply(4,5))
print(multiply(3,6))