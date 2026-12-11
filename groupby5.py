from itertools import groupby
numbers=[1,3,2,4,5,6,7,8,9,10]
for key,group in groupby(numbers,key=lambda n:n%2):
    label="Odd" if key==1 else "Even"
    print(label+",",list(group))