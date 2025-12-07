class Nme:
    def __init__(self):
        self.__name="ranveer"
    def rich(self):
        print("the name of richest person  is",self.__name)
    def setmaxprice(self,surname):
        self.__name=surname
obj1=Nme()
obj1.rich()
obj1.setmaxprice("Jain")
obj1.rich()