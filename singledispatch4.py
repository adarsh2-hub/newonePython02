from functools import singledispatch
@singledispatch
def calculate(value):
    print("Unsupported type")
@calculate.register(int)
def _(value):
    print("Square:",value**2)
@calculate.register(float)
def _(value):
    print("Half:",value/2)
@calculate.register(str)
def _(value):
    print("Length:",len(value))
calculate(5)
calculate(10.0)
calculate("Python")