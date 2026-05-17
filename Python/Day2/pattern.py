# ---------------------------------------------------------
# PATTERN PROGRAMS USING NESTED FOR LOOP
# ---------------------------------------------------------

# ---------------------------------------------------------
# PATTERN 1
# OUTPUT:
# 1 1 1
# 2 2 2
# 3 3 3
# ---------------------------------------------------------

for i in range(1, 4):

    for j in range(1, 4):
        print(i, end=" ")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 2
# OUTPUT:
# AAA
# BBB
# CCC
# ---------------------------------------------------------

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    for j in range(1, n + 1):
        print(chr(64 + i), end="")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 3
# OUTPUT:
# *
# **
# ***
# ****
# ---------------------------------------------------------

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    for j in range(1, i + 1):
        print("*", end="")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 4
# OUTPUT:
# ABCD
# ABC
# AB
# A
# ---------------------------------------------------------

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    for j in range(1, n + 2 - i):
        print(chr(64 + j), end="")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 5 : PYRAMID PATTERN
# ---------------------------------------------------------

import time

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    # Print spaces
    print(" " * (n - i), end=" ")

    # Print stars
    for j in range(1, i + 1):

        time.sleep(2)

        print("*", end=" ")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 6
# OUTPUT:
# 1
# 12
# 123
# 1234
# ---------------------------------------------------------

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    for j in range(1, i + 1):
        print(j, end="")

    print()

print("--------------------------------------------------")

# ---------------------------------------------------------
# PATTERN 7
# OUTPUT:
# A
# AB
# ABC
# ABCD
# ---------------------------------------------------------

n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):

    for j in range(1, i + 1):
        print(chr(64 + j), end="")

    print()