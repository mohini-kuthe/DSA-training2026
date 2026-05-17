 # Input:
# 6
# 30 50
# 29 38 12 48 39 55

# Output:
# 38 39 48

n = int(input("Enter the number of elements: "))

print("Enter the elements:")
num = list(map(int, input().split()))

print("Enter the range:")
low, high = map(int, input().split())

for i in num:

    if i > low and i < high:
        print(i, end=" ")