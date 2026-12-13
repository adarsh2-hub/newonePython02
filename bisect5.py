import bisect
n=[3,6,9,12,15,18,21,24]
position1=bisect.bisect_left(n,14)
position2=bisect.bisect_right(n,14)
bisect.insort(n,14)
print("Left Position:",position1)
print("Right Position:",position2)
print("Updated List:",n)