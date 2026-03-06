try:
    f = open("abc.txt")
    a = 10/0

except FileNotFoundError:
    print("File not found")

except ZeroDivisionError:
    print("Division by zero error")
