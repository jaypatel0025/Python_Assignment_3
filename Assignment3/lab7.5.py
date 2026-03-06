class Grandparent:
    def gp(self):
        print("This is Grandparent class")

class Parent(Grandparent):
    def p(self):
        print("This is Parent class")

class Child1(Parent):
    def c1(self):
        print("This is Child1 class")

class Child2(Parent):
    def c2(self):
        print("This is Child2 class")

class Child3(Child1, Child2):
    def c3(self):
        print("This is Child3 class")

# Creating object
obj = Child3()

obj.gp()
obj.p()
obj.c1()
obj.c2()
obj.c3()
