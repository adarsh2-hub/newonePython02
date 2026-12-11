from itertools import groupby
student=[("Adarsh","A"),
         ("Rahul","B"),
         ("Kiran","A"),
         ("Suresh","B"),
         ("Ravi","A")]
student.sort(key=lambda student:student[1])
for grade,group in groupby(student,key=lambda student:student[1]):
    print(grade,list(group))