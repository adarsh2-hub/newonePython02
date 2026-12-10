from functools import lru_cache
@lru_cache(maxsize=5)
def power(base,exponent):
    print("Calculating..")
    return base**exponent
print(power(2,3))
print(power(3,2))
print(power(2,3))
print(power(4,2))
print(power(3,2))