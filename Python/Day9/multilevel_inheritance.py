#Multilevel Inheritance 
class College: #parent class
    def college_name(self):
        print("RBU")

class Student(College): #Child class
    def student_info(self):
        print("Name:Mohini Kuthe")
        print("Branch:Mechanical")

class Exam(Student): #Child class
    def subject(self):
        print("Subject1: Design Engineering")
        print("Subject2: Mechanical Engineering")


obj=Exam() #object create child class
obj.college_name()
obj.student_info()
obj.subject()
