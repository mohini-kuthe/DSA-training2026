# someRecursive Solution

def someRecursive(arr, cb):

    if len(arr) == 0:
        return False

    if cb(arr[0]):
        return True

    return someRecursive(arr[1:], cb)


def isOdd(num):

    if num % 2 == 0:
        return False
    else:
        return True


print(someRecursive([1,2,3,4], isOdd))
print(someRecursive([4,6,8,9], isOdd))
print(someRecursive([4,6,8], isOdd))