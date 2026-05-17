# TOWER OF HANOI
import time

class Tower:
    def __init__(self):
        print("WELCOME TO TOWER OF HANOI.")
        print()
        print("GIVEN PROBLEM     A=[3,2,1]      B=[]      C=[]")
        print()
        print("EXPECTED OUTPUT   A=[]    B=[]      C=[3,2,1]")

        # FIX: initialize properly
        self.A = [3, 2, 1]
        self.B = []
        self.C = []

    def tower(self, item):
        self.A.append(item)
        time.sleep(1)
        print("A", self.A)
        print("ITEMS IN TOWER A\n")

    # PASS 1
    def pass1(self):
        self.temp = self.A.pop() 
        self.C.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass One Completed===============\n")

    # PASS 2
    def pass2(self):
        self.temp = self.A.pop()
        self.B.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass Two Completed===============\n")

    # PASS 3
    def pass3(self):
        self.temp = self.C.pop()
        self.B.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass Three Completed===============\n")

    # PASS 4
    def pass4(self):
        self.temp = self.A.pop()
        self.C.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass Four Completed===============\n")

    # PASS 5
    def pass5(self):
        self.temp = self.B.pop()
        self.A.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass Five Completed===============\n")

    # PASS 6
    def pass6(self):
        self.temp = self.B.pop()
        self.C.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("Pass Six Completed===============\n")

    # PASS 7
    def pass7(self):
        self.temp = self.A.pop()
        self.C.append(self.temp)
        time.sleep(1)
        print("A=", self.A, " B=", self.B, " C=", self.C)
        print("FINAL PASS COMPLETED===============\n")


# DRIVER CODE
t = Tower()
t.pass1()
t.pass2()
t.pass3()
t.pass4()
t.pass5()
t.pass6()
t.pass7()