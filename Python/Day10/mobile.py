# Write a Python Program to check whether the given mobile no is valid or not

import re

s = input("Enter Mobile number: ")

m = re.fullmatch("[6-9]\d{9}", s)

if m != None:
    print("Valid Mobile number")
else:
    print("Invalid Mobile number")