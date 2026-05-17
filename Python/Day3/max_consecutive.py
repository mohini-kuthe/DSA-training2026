# Find maximum consecutive non-zero elements

n = int(input("Enter the number of elements="))

print("Enter the elements=")
num = []

for i in range(n):
    num.append(int(input()))

count = 0
maxcount = 0

for i in range(len(num)):

    if num[i] != 0:
        count += 1
    else:
        count = 0

    if count > maxcount:
        maxcount = count

print(maxcount)