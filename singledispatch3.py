from functools import singledispatch
@singledispatch
def process(value):
    print("Number:",value)
@process.register
def process_(value:list):
    print("List items:",value)
@process.register
def process_(value:tuple):
    print("Tuple items:",value)
process(100)
process([10,20,30])
process((5,10,15))