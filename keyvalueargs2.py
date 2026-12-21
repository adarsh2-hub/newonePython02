def employee_info(**details):
    for key,value in details.items():
        print(f"{key}:{value}")
employee_info(name="Gunda",age=21,salary=20000)