def sum(n):
    if n==0:
        return 0
    else:
        return n+sum(n-1)
n=int(input("Enter the number:"))
result=sum(n)
print("sum of first",n,"number is:",result)