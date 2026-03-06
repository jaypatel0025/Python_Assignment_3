import re

text = "Python programming"

match = re.match("Python", text)

if match:
    print("Matched at the beginning")
else:
    print("No match")
