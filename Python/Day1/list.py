# -------------------- BASIC LIST EXAMPLE --------------------

mylist = ["prashant", "Ashish", "komal", "ankush",
          "Ashish", 77, "sandip", 60.52, "prashant"]

print(mylist)
print(type(mylist))

# -------------------- ACCESSING ELEMENTS --------------------

print(mylist[0])
print(mylist[1])
print(mylist[2])
print(mylist[-1])

# -------------------- SLICING --------------------

print(mylist[2:5])
print(mylist[:5])
print(mylist[1:])
print(mylist[1:8:2])

# -------------------- MODIFY ELEMENT --------------------

mylist[2] = "Akshay"
print(mylist)

# -------------------- CHECK ELEMENT --------------------

if "ankush" in mylist:
    print("yes ankush is available")
else:
    print("not available")

# -------------------- APPEND ELEMENTS --------------------

mylist.append("harsh")
mylist.append("laxman")
print(mylist)

# -------------------- INSERT ELEMENT --------------------

mylist.insert(3, "sanket")
print(mylist)

# -------------------- REMOVE ELEMENT --------------------

mylist.remove("sandip")
print(mylist)

# -------------------- COPY LIST --------------------

newList = mylist.copy()
print(newList)

# -------------------- MULTIDIMENSIONAL LIST --------------------

mylist = [
    ['prashant', 'jha'],
    ['85.56'],
    [440022, "yyy"]
]

print("Example of multidimensional list:")
print(mylist)

# first [] = row
# second [] = column

print(mylist[0][0])
print(mylist[0][1])
print(mylist[1][0])
print(mylist[2][0])
print(mylist[2][1])

# -------------------- DELETE / CLEAR LIST --------------------

list2 = [50, 25, 50, 'prashant']

# del list2[2]
# del list2

print(list2)

list2.clear()
print(list2)

# -------------------- CONVERT STRING TO LIST --------------------

name = "prashant"

print(name)

myname = list(name)
print(myname)

# -------------------- SORTING EXAMPLE --------------------

mylist = [44, 22, 77, 0, 9, 88]

mylist.sort()

# mylist.sort(reverse=True)   # descending order

print(mylist)

# -------------------- ALIASING --------------------

mylist = [44, 22, 77, 0, 9, 88]

newlist = mylist

print(id(mylist))
print(id(newlist))

# -------------------- LOOP THROUGH LIST --------------------

mylist = [44, 22, 77, 0, 9, 88]

for i in mylist:
    print(i)