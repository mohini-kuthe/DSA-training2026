def linear_search(array,target):
    for i in range(0,len(array)):
        if array[i] == target:
            return i
        
array=[1,2,3,4,5,6,7,9]
target=7
result=linear_search(array,target)
if result==-1:
    print("Target value not found")
else:
    print("Element found at index",result)