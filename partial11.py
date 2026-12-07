from functools import partial
def power(base,exponent):
    return base**exponent
base_exponent=partial(power,base=2)
print(base_exponent(exponent=5))