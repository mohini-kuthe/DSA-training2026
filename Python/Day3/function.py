def hello():
    print("Hello World")
hello()

print("----------------------------------------------------")
#----------------------------------------------------------

def arithmetic():
    a=int(input("Enter the value of a="))
    b=int(input("Enter the value of b="))
    sum=a+b
    sub=a-b
    mul=a*b
    div=a/b
    return sum,sub,mul,div
print(arithmetic())

print("----------------------------------------------------")
#------------------------------------------------------------

def arithmetic(a,b):
    sum=a+b
    sub=a-b
    mul=a*b
    div=a/b
    return sum,sub,mul,div
#positional argumnet
result=arithmetic(5,5)
print("Arithmetic=",result);

print("----------------------------------------------------")
#------------------------------------------------------------

#keyword argument
def credential(username,password):
    if username==password:
        print("login successfully");
    else:
        print("invalid credential.")
    pass
credential(username="admin",password="admin")

print("----------------------------------------------------")
#------------------------------------------------------------

#default argument
def cityName(city="Pune"):
    print(city)

cityName("Nagpur")
cityName("Mumbai")
cityName()

print("----------------------------------------------------")
#------------------------------------------------------------

#variable length argument/varible number of arguments
def cityName(*name):
    print(name)

cityName("Nagpur","Delhi","Mumbai","Pune")

print("----------------------------------------------------")
#------------------------------------------------------------

#modularity approach in function
import sys
def add():
    a=int(input("Enter the value of A:"))
    b=int(input("Enter the value of B:"))
    print(a+b)

def mul():
    a=int(input("Enter the value of A:"))
    b=int(input("Enter the value of B:"))
    print(a*b)

def sub():
    a=int(input("Enter the value of A:"))
    b=int(input("Enter the value of B:"))
    print(a-b)

def div():
    a=int(input("Enter the value of A:"))
    b=int(input("Enter the value of B:"))
    print(a/b)

while True:
    print("1.Addition")
    print("2.Multiplicatio")
    print("3.Substraction")
    print("4.DIvision")
    print("5.Exit")
    choice=int(input("Enter your choice="))
    if choice == 1:
        add()
    elif choice == 2:
        mul()
    elif choice==3:
        sub()
    elif choice == 4:
        div()
    elif choice ==5:
        sys.exit()
        



