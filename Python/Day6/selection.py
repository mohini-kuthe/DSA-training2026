# Input:[5,3,8,6,2]
# Output:[2,3,5,6,8]

n = int(input("Enter the number of elements="))

num = []

print("Enter the elements=")

for i in range(n):
    value = int(input())
    num.append(value)

# Sorting
for i in range(len(num)):
    for j in range(i + 1, len(num)):
        if num[j] < num[i]:
            temp = num[i]
            num[i] = num[j]
            num[j] = temp

# Printing
print("Sorted Array=", end="")

for i in range(n):
    print(num[i], end="")

    if i < n - 1:
        print(",", end="")