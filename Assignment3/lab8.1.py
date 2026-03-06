class Demo:
    
    def add(self, a, b=0):
        print("Sum =", a + b)

d = Demo()

d.add(10)
d.add(10, 20)
