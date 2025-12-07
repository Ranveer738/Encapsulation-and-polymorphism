#Write a program to create two classes Dog and Cat, with the same attributes - (name and age) and methods - (info and make_sound). Create different objects for each class and pass the parameters. Showcase the concept of polymorphism in this program.
class DOg:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print("My name is this",self.name)
        print("My age is this",self.age)
    def make_sound(self):
        print("I make sound of bark")
class Cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print("My name is this",self.name)
        print("My age is this",self.age)
    def make_sound(self):
        print("I make sound of meow")
obj1=DOg("Rocky",11)
obj2=Cat("cutie",10)
for animals in(obj1,obj2):
    animals.info()
    animals.make_sound()


    