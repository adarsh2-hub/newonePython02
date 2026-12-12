from itertools import islice
numbers=range(1,21)
result=islice(numbers,5,10)
print(list(result))