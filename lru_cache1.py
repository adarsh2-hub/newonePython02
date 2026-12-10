from functools import lru_cache
@lru_cache(maxsize=3)
def square(n):
    print("Calculating...")
    return n*n
print(square(4))
print(square(4))