# Left Rotation of Array
#[1, 2, 3, 4, 5] rotated left by 2 → [3, 4, 5, 1, 2]

n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter rotation value: "))

k = k % n  # handle large k

rotated = arr[k:] + arr[:k]

print("Rotated array:", *rotated)