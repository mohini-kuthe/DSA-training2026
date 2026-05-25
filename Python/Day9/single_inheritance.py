#Single Inheritance 
class College: #parent class
    def college_name(self):
        print("RBU")

class Student(College): #Child class
    def student_info(self):
        print("Name:Mohini Kuthe")
        print("Branch:Mechanical")

obj=Student() #object create child class
obj.college_name()
obj.student_info()



