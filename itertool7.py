from itertools import product
a=[1,2]
b=["A","B"]
result=product(a,b)
for item in result:
    print(item)