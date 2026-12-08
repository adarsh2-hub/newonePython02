from functools import singledispatch
@singledispatch
def display(value:float):
    print("Float value:",value)
@display.register
def display_(value:int):
    print("Interger value:",value)
@display.register
def diplay_(value:str):
    print("String value:",value)
display(25)
display("Python")
display(3.5)