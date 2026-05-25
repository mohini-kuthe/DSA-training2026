#search() function
import re
a=input("Enter string to perform match operation:")
mtch=re.search(a,"python sss dynamic lannn")
print(mtch)
if mtch!=None:
    print(mtch.start()," ",mtch.end()," ",mtch.group())

else:
    print("there is no matching anywhere")