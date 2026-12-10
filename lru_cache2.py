from functools import lru_cache
@lru_cache(maxsize=3)
def cube(n):
    print("Calculating Cube..")
    return n*n*n
print(cube(3))
print(cube(3))
@lru_cache(maxsize=1)
def cube(n):
    print("Calculating Cube..")
    return n*n*n
print(cube(5))