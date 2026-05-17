# -------------------- FOR LOOP EXAMPLES --------------------

# Print numbers from 0 to 4
for i in range(5):
    print(i)

print("----------------------------------")

# Print numbers from 2 to 9
for i in range(2, 10):
    print(i)

print("----------------------------------")

# Print numbers from 5 to 1
for i in range(5, 0, -1):
    print(i)

print("----------------------------------")

# Print table of 2
for i in range(1, 11):
    print("2 x", i, "=", i * 2)

print("----------------------------------")

# Print squares of numbers
for i in range(1, 6):
    print(i, "square =", i * i)

print("----------------------------------")

# -------------------- MULTIPLICATION TABLES 2 TO 10 --------------------

print("Tables from 2 to 10")
print("---------------------------------------------------------------")

for i in range(1, 11):

    print(i * 2,  end="\t")
    print(i * 3,  end="\t")
    print(i * 4,  end="\t")
    print(i * 5,  end="\t")
    print(i * 6,  end="\t")
    print(i * 7,  end="\t")
    print(i * 8,  end="\t")
    print(i * 9,  end="\t")
    print(i * 10)

print("---------------------------------------------------------------")

# -------------------- MULTIPLICATION TABLES 11 TO 20 --------------------

print("Tables from 11 to 20")
print("---------------------------------------------------------------")

for i in range(1, 11):

    print(i * 11, end="\t")
    print(i * 12, end="\t")
    print(i * 13, end="\t")
    print(i * 14, end="\t")
    print(i * 15, end="\t")
    print(i * 16, end="\t")
    print(i * 17, end="\t")
    print(i * 18, end="\t")
    print(i * 19, end="\t")
    print(i * 20)

print("---------------------------------------------------------------")

# -------------------- NESTED FOR LOOP EXAMPLE --------------------

for row in range(1, 4):

    for col in range(1, 4):
        print(row * col, end=" ")

    print()