from functools import partial
def add(a,b,c):
    return a+b+c
add_numbers=partial(add,10)
print(add_numbers(30,100))
print(add_numbers(40,200))