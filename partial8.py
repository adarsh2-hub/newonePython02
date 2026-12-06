from functools import partial
def power(base,exponent):
    return base**exponent
base_exponent=partial(power,exponent=3)
print(base_exponent(2))
print(base_exponent(4))