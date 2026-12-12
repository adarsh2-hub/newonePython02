from itertools import islice
numbers=range(1,11)
result=islice(numbers,2,7)
print(list(result))