#Outline:Write a program to create a class Computer with a private attribute max_price and methods sell(to display) the selling price and setmaxprice(change the private attribute max_price). Now create an object for the class Computer. Try changing the value of max price and use the sell function to display the updated price. Use a setter function to update the value and again display the price.
class Computer:
    def __init__(self):
        self.__maxprice=9000
    def sell(self):
        print("the max price of computer  is",self.__maxprice)
    def setmaxprice(self,price):
        self.__maxprice=price
obj1=Computer()
obj1.sell()
obj1.setmaxprice(90987)
obj1.sell()
        