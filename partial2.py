from functools import partial
def power(a,b):
    return a**b
square=partial(power,2)
print(square(5))
print(square(8))