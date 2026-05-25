#Write a Python Program to check whether the given email id is valid or not
import re
s=input("Enter Mail id:")
m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
if m!=None:
    print("Valid E-mail Id")
else:
    print("Invalid E-mail Id")