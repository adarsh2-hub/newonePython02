from itertools import groupby
data=["A","A","B","B","C"]
for key,group in groupby(data):
    print(key,list(group))