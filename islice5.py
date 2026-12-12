from itertools import islice
numbers=range(1,51)
result=islice(numbers,0,10,2)
print(list(result))