import logging
logging.basicConfig(level=logging.INFO,format="%(levelname)s:%(message)s")
try:
    num1=int(input("Enter the first number:"))
    num2=int(input("Enter the second number:"))
    result=num1/num2
    logging.info(f"Division result:{result}")
except ZeroDivisionError:
    logging.error("Cannot divide by zero!")