# Input : "I*am*a*good*programmer"
# Output: "****Iamagoodprogrammer"

name = "I*am*a*good*programmer"

newname = ""
count = 0

for i in name:

    if i == "*":
        count += 1

    else:
        newname += i

# Add stars at beginning
result = ("*" * count) + newname

print(result)