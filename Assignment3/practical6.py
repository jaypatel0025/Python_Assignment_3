f = open("file2.txt", "r")

print(f.read(5))
print("Cursor position:", f.tell())

f.close()
