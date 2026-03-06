import re

text = "Python programming is easy"

match = re.search("programming", text)

if match:
    print("Word found")
else:
    print("Word not found")
