#write a program to accept there paper marks and calculate total,percentage and check if he/she is passed inall the subject so print
#pass else print fail if percentage is greater than 65 and gender ="male" so he is eligible for  placememnt else not eligible

phy=int(input("Enter the marks for physics="))
chem=int(input("Enter the marks for chemistry="))
math=int(input("Enter the marks for maths="))
total=math+phy+chem
percent=total/3.0
print("Total="+total)
print("Percentage="+percent)
if phy>=40 and chem>=40 and math>=40:
    print("Pass")
else:
    print("Fail")
gender=input("Enter your gender M/F=")
if percent>=65 and gender=="M":
    print("Eligible for placement.")
else: 
     print("Eligible for placement.")
