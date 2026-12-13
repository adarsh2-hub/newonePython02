import bisect
numbers=[10,20,30,40,50]
position=bisect.bisect_left(numbers,35)
print("Position:",position)
bisect.insort(numbers,35)
print("Updated list:",numbers)