import bisect
n=[10,20,30,40,50,60,70,80]
position1=bisect.bisect_left(n,45)
position2=bisect.bisect_right(n,65)
bisect.insort_left(n,45)
bisect.insort_right(n,65)
print("Left Position:",position1)
print("Right Position:",position2)
print("Updated List:",n)