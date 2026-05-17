# Remove special characters from string

var = 'gasgg54@#vscsd!s*'

newstr = ""

for i in var:

    z = ord(i)

    # Check lowercase letters
    if z >= 97 and z <= 122:
        newstr += i

    # Check uppercase letters
    elif z >= 65 and z <= 90:
        newstr += i

    # Check digits
    elif z >= 48 and z <= 57:
        newstr += i

print("String after removing special characters =", newstr)