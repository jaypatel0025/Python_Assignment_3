x = 10   # global variable

class Demo:
    def show(self):
        x = 20   # local variable
        print("Local:", x)

d = Demo()
d.show()

print("Global:", x)
