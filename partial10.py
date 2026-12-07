from functools import partial
def multiply(a,b):
    return a*b
multi=partial(multiply,a=5)
print(multi(b=4))