import bisect
n=[1,20,3,4,50]
position=bisect.bisect_left(n,60)
print("Position Left:",position)
bisect.insort_right(n,60)
print("Updated List:",n)