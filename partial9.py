from functools import partial
def stud_fee(amount):
    print("student fee amount:",amount)
fee=partial(stud_fee,amount=100000)
fee()