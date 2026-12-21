def negative(*numbers):
    result=0
    for num in numbers:
        result-=num
    return result
print(negative(30,20,10,20))