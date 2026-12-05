from functools import partial
def greet(name,message):
    print(message,name)
say_hello=partial(greet,message="Hello")
say_hello("Adarsh")
say_hello("Rahul")