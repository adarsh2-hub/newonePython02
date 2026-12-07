from functools import partial
def greet(name,message):
    print(message,name)
name_message=partial(greet,message="Welcome")
print(name_message(name="Adarsh"))