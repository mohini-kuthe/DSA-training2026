class RBI:
    def __init__(self):
        print("Parent class Constructor")

class SBI(RBI):
    def __init__(self):
        print("Child class Constructor")
        super
    
obj=SBI()
