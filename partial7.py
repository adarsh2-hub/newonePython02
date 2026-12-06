from functools import partial
def calculate(a,b,c):
    return a*b+c
add_multiply=partial(calculate,5)
print(add_multiply(5,7))