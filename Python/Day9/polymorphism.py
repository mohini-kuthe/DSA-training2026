class RBI:
    def home_loan(self):
        print("Home Loan ROI=8%")

    def education_loan(self):
        print("Education loan=9%")

class SBI(RBI):
    def education_loan(self):
        print("Education loan=10%")
        super().education_loan()
    
obj=SBI()
obj.education_loan()

    