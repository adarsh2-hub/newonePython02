from itertools import islice
names=["Adarsh","Rahul","Kiran","Arun","Ravi","Manoj","Vijay","Suresh","Ajay","Ramesh"]
result=islice(names,2,10,2)
print(list(result))