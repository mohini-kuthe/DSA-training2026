# Input: [4, 5, 1, 2, 0, 4, 1, 2]
# Output: 5

# Code:
arr = [4, 5, 1, 2, 0, 4, 1, 2]

for i in arr:
    if arr.count(i) == 1:
        print(i)
        break