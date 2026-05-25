import re
obj=re.subn('[0-7]','@','ab3gd6nk17')
print(obj)
print("The string is=",obj[0])
print("The number of replacement is=",obj[1])