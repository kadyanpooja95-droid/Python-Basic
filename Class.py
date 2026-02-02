class Calculator:
    num =100 #class variables

    def __init__(self,a,b): #paramterized constructor
        self.firstnumber = a
        self.secondnumber = b
        print("i am called when parameter will pass")

    def getData(self):
        print("I am now executing as method in class")

    def Summation(self):
        return self.firstnumber  + self.secondnumber + self.num

#Note:- self keyword is mandatory when we will create a method in a class and self is
#global variable use for access everything from class
#constructor name should be init

obj=Calculator(1,2)
obj.getData()
print(obj.Summation())
print(obj.num)
