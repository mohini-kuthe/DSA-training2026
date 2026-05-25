import re
a=input("Enter string to perform match operation:")
mtch=re.match(a,"Python is very important language")
print(mtch)
if mtch!=None:
    print("match found at begining level")
    print(mtch.start()," ",mtch.end())

else:
    print("there is no matching at begining level")