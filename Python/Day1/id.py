# -------------------- VARIABLES --------------------

age = 33
pi = 3.14
name = "prashant"
result = True

# -------------------- ID OF VARIABLES --------------------

print(id(age))
print(id(pi))
print(id(name))
print(id(result))

# -------------------- TYPE CHECKING --------------------

math = 50
chem = 50
phy = 50

print(type(math))
print(type(chem))
print(type(phy))

# -------------------- ADDITION EXAMPLES --------------------

print(2 + 2)

# String concatenation
print("2" + "2")

# -------------------- USER INPUT --------------------

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print(a + b)

# -------------------- TYPE CONVERSION --------------------

# int() converts value into integer

print(int(3.14))      # Output: 3

# print(int(10 + 5j))
# Complex value cannot be converted into int

print(int(True))      # Output: 1
print(int(False))     # Output: 0

print(int("4"))       # Output: 4

# print(int("4.22"))
# Decimal string cannot be converted directly into int

# -------------------- IMPORTANT NOTES --------------------

# We cannot convert complex value to float/int directly

# Can't convert string names into float/int
# Example:
# print(float("prashant"))   -> Error