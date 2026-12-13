import bisect
n=[2,4,6,8,10,12]
position=bisect.bisect_left(n,7)
print("Position:",position)
bisect.insort_left(n,7)
print("Updated List:",n)