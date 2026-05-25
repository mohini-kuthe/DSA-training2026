# Input:[0,0,1,2,0,3,0,0,4]
# Output:[1,2,0,3,0,0,4]

arr = [0,0,1,2,0,3,0,0,4]

while arr[0] == 0:
    arr.pop(0)

print(arr)