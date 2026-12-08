from functools import singledispatch
@singledispatch
def show(value):
    print("General:",value)
@show.register
def _(value:int):
    print("Integer:",value)
@show.register
def _(value:str):
    print("String:",value)
show(100)
show("Hello")
show(5.5)