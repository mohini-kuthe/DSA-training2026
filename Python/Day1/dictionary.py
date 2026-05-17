#Write a program to accept student name and marks from the keyboard and creates a dictionary.Also display student marks by taking student name
student = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    
    student[name] = marks

search = input("Enter student name to display marks: ")

if search in student:
    print("Marks =", student[search])
else:
    print("Student not found")
