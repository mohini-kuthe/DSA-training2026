# Multiple Inheritance

class SubjMarks:   # class 1

    math = int(input("Enter paper marks of math:"))
    DE = int(input("Enter paper marks for de:"))
    C = int(input("Enter paper marks for C:"))
    English = int(input("Enter paper marks for english:"))


class PractMarks:

    cpract = int(input("Enter practical marks for C:"))


class Result(SubjMarks, PractMarks):

    def total(self):

        if self.math >= 40 and self.DE >= 40 and self.C >= 40 and self.English >= 40 and self.cpract >= 40:

            print("Pass")

        else:

            print("Fail")


obj = Result()

obj.total()