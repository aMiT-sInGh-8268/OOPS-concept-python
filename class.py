class calculator:

    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        print("1.Addition is:",self.num1+self.num2)
    def sub(self):
            print("2.Subtraction is:",self.num1-self.num2)
    def mul(self):
            print("3.Multiplication is:",self.num1*self.num2)
    def div(self):
        if self.num2 != 0:
             print("4.Division is:",self.num1/self.num2)
        else:
            print("4.Cannot divide by zero.")

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

c1 = calculator(num1,num2)
c1.add()
c1.sub()
c1.mul()
c1.div()

