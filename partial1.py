from functools import partial
def multiply(a,b):
    return a*b
double=partial(multiply,2)
print(double(5))
print(double(10))