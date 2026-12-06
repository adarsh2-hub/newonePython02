from functools import partial
def college(name):
    print(name)
details=partial(college,name="Government First Grade College Honnavar")
details()