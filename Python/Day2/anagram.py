# Anagram Program in Python

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Convert to lowercase
str1 = str1.lower()
str2 = str2.lower()

# Remove spaces
str1 = str1.replace(" ", "")
str2 = str2.replace(" ", "")

# Sort and compare
if sorted(str1) == sorted(str2):
    print("Anagram")
else:
    print("Not Anagram")