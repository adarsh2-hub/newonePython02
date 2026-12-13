import bisect
numbers=[5,10,15,20,25]
position=bisect.bisect_right(numbers,18)
print("Position:",position)
bisect.insort_right(numbers,18)
print("Updated List:",numbers)