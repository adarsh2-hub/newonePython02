from itertools import islice
numbers=iter(range(1,101))
result=[num for num in islice(numbers,10,30) if num%3==0]
print((result))