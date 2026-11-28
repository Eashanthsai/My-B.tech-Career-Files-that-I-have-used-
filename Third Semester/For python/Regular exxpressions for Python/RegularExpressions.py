import re
text = "Python is easy"
result = re.match("Python",text)

if result:
    print("Match Found")
else:
    print("Match Not Found")