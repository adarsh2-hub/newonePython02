from itertools import islice
numbers=range(10,101,10)
result=islice(numbers,3,7)
print(list(result))