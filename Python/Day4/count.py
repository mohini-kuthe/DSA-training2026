# Input : 572378233 3
# Output : 3

num = input("Enter number: ")
key = input("Enter digit to search: ")

count = 0

for i in num:

    if i == key:
        count += 1

print("Count =", count)