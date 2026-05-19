# Input:[4,3,2,7,8,2,7]
# Output:[2,7]

n = int(input("Enter the number of elements="))

num = []

print("Enter the elements=")

for i in range(n):
    value = int(input())
    num.append(value)

hm = {}

print("Duplicates:", end=" ")

for i in range(len(num)):

    if num[i] in hm:
        print(num[i], end=" ")

    else:
        hm[num[i]] = 1