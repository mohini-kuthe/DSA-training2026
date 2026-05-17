#Input:Learning Python is very easy
#Output:ysae yrev si nohtyP gninraeL

string = "Learning python is very easy"

n = len(string)
i = 0

print("Forward direction:")
while i < n:
    print(string[i], end='')
    i += 1

print()

i = -1
print("Backward direction:")

while i >= -len(string):
    print(string[i], end='')
    i -= 1