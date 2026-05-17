# -------------------- STRING ITERATION --------------------

name = "mohini"

for i in name:
    print(i)

# ---------------------------------------------------------
# INPUT  : "prashant"
# OUTPUT : "prashnt"
# PROGRAM TO REMOVE DUPLICATE CHARACTERS
# ---------------------------------------------------------

name = "prashant"

newname = ""

for i in name:

    if i not in newname:
        newname += i

print("String after removing duplicates =", newname)

# ---------------------------------------------------------
# REVERSE A STRING
# ---------------------------------------------------------

name = "mohini"

newname = ""

N = len(name)

for i in range(N - 1, -1, -1):
    newname += name[i]

print("Reversed string =", newname)

# ---------------------------------------------------------
# ANOTHER METHOD TO REVERSE STRING
# ---------------------------------------------------------

name = "mohini"

print("Reversed string =", name[::-1])