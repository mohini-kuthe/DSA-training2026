import re

count = 0

pattern = re.compile("function")

matcher = pattern.finditer("A function in python is defined by a def statement.python the general syntax looks like this: def function-name(Parameter list): statements, i.e. the function body.The parameter python list consists of none or more parameters.")

for i in matcher:
    count += 1
    print(i.start(), "...", i.end(), "...", i.group())

print("The number of occurrences:", count)