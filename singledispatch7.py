from functools import singledispatch
@singledispatch
def calculate(value):
    print("Unsupported Value",value)
@calculate.register
def calculate_(value:int):
    print("Square:",value*value)
@calculate.register
def calculate_(value:float):
    print("Half:",value/2)
@calculate.register
def calculate_(value:str):
    print("Length of string:",value)
calculate(25)
calculate(26)
calculate(5)
calculate(8)