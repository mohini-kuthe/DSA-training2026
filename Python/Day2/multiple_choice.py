# ---------------------------------------------------------
# NESTED DICTIONARY EXAMPLE
# ---------------------------------------------------------

box = {}
jars = {}
crates = {}

box['biscuits'] = 1
box['cake'] = 3

jars['jam'] = 4

crates['box'] = box
crates['jars'] = jars

print(crates)

# Length of box dictionary inside crates
print(len(crates['box']))

print("--------------------------------------------------")

# ---------------------------------------------------------
# SORTING DICTIONARY KEYS
# ---------------------------------------------------------

dict1 = {'c': 97, 'a': 96, 'b': 98}

for i in sorted(dict1):
    print(i, "=", dict1[i])

print("--------------------------------------------------")

# ---------------------------------------------------------
# COPY DICTIONARY
# ---------------------------------------------------------

rec = {
    "Name": "Python",
    "Age": 20
}

r = rec.copy()

# Compare memory locations
print(id(r) == id(rec))

print("ID of copied dictionary =", id(r))
print("ID of original dictionary =", id(rec))

print("--------------------------------------------------")

# ---------------------------------------------------------
# DELETE DICTIONARY
# ---------------------------------------------------------

rec = {
    "Name": "Python",
    "Age": "20",
    "Addr": "NJ",
    "Country": "USA"
}

id1 = id(rec)

print("Old dictionary ID =", id1)

del rec

# Recreate dictionary
rec = {
    "Name": "Python",
    "Age": "20",
    "Addr": "NJ",
    "Country": "USA"
}

id2 = id(rec)

print("New dictionary ID =", id2)

print("Both IDs are same =", id1 == id2)

print("--------------------------------------------------")

# ---------------------------------------------------------
# ACCESSING DICTIONARY VALUES
# ---------------------------------------------------------

student = {
    "name": "Mohini",
    "marks": 90,
    "city": "Pune"
}

print(student["name"])
print(student["marks"])

print("--------------------------------------------------")

# ---------------------------------------------------------
# ADD NEW ELEMENT
# ---------------------------------------------------------

student["grade"] = "A"

print(student)

print("--------------------------------------------------")

# ---------------------------------------------------------
# UPDATE VALUE
# ---------------------------------------------------------

student["marks"] = 95

print(student)

print("--------------------------------------------------")

# ---------------------------------------------------------
# REMOVE ELEMENT
# ---------------------------------------------------------

student.pop("city")

print(student)

print("--------------------------------------------------")

# ---------------------------------------------------------
# LOOP THROUGH DICTIONARY
# ---------------------------------------------------------

for key, value in student.items():
    print(key, ":", value)