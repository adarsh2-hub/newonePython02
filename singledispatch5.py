from functools import singledispatchmethod
class Calculator:
    @singledispatchmethod
    def calculate(self,value):
        print("Unsupported type")
    @calculate.register(int)
    def _(self,value):
        print("Square:",value**2)
    @calculate.register(float)
    def _(self,value):
        print("Cube:",value**3)
    @calculate.register(str)
    def _(self,value):
        print("Uppercase:",value.upper())
obj=Calculator()
obj.calculate(5)
obj.calculate(2.0)
obj.calculate("Python")