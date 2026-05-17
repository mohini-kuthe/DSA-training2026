# Input: "abababab"
# Output: 4

string = "abababab"
sub = "ab"

count = 0

for i in range(len(string) - len(sub) + 1):
    
    j = 0

    while j < len(sub) and string[i + j] == sub[j]:
        j += 1

    if j == len(sub):
        count += 1

print(count)