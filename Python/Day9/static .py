class Student:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
        print("your personal detail=",firstname,lastname)
    
    @staticmethod
    def contact_detail(mobile_no,rollno):
        print("Your Contact detail=",mobile_no,rollno)

Student.get_personal_detail("Mohini","Kapoor")
Student.contact_detail(987643210,27)