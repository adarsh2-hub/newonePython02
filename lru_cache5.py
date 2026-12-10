from functools import lru_cache
@lru_cache(maxsize=5)
def fibonacci(n):
    print("Calculating..")
    if n==0:
        return 0
    elif n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))
print(fibonacci(6))