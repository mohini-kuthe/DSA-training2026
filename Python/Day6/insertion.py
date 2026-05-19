# Insertion Sort in Python

n = int(input("Enter number of elements: "))

num = []

print("Enter elements:")

for i in range(n):
    value = int(input())
    num.append(value)

# Insertion Sort
for i in range(1, n):

    key = num[i]      # current element
    j = i - 1         # previous index

    # shift bigger elements to right
    while j >= 0 and num[j] > key:
        num[j + 1] = num[j]
        j = j - 1

    # insert element in correct position
    num[j + 1] = key

print("Sorted Array:")

for i in range(n):
    print(num[i], end=" ")