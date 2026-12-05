from functools import partial
def greet(name,age):
    print(name,age)
say_hello=partial(greet,age=21)
say_hello("My name is Adarsh and my age is:")