# Input:
# 5
# 1 3 5 2 4
# Output:
# 9

n = int(input())
arr = list(map(int, input().split()))

arr.sort()

a = arr[0] * arr[1]
b = arr[-1] * arr[-2]

if a > b:
    print(arr[0] + arr[1])
else:
    print(arr[-1] + arr[-2])