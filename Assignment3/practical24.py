import re

text = "Python programming"

if re.match("Python", text):
    print("Match found at start")
