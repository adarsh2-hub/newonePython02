import bisect
n=[10,20,20,20,30,40]
position1=bisect.bisect_left(n,20)
print("Left Position:",position1)
position2=bisect.bisect_right(n,20)
print("Right Position:",position2)