# BasicSalary=20000

# So we have to calculate the 
# HRA of BasicSalary=20%
# TA of BasicSalary=30%
# DA of BasicSalary=45%
# Calculate GrossSalary=?

sal = int(input("Enter the salary = "))

hr = sal * 20 / 100
ta = sal * 30 / 100
da = sal * 45 / 100

gross = sal + hr + ta + da

print("Basic Salary =", sal)
print("HRA =", hr)
print("TA =", ta)
print("DA =", da)
print("Gross Salary =", gross)