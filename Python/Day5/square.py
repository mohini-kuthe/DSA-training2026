nums = [79, 77, 54, 81, 48, 34, 25, 16]

count = 0

for i in nums:
    root = int(i ** 0.5)

    if root * root == i:
        count += 1

print(count)