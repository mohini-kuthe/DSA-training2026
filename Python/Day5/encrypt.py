# Input:
# abcdfjgerj abcdfjger

# Output:
# j

input_str = input("Enter two strings: ")

arr = input_str.split()

sent = arr[0]
rec = arr[1]

for i in range(len(rec)):

    if sent[i] != rec[i]:
        print(sent[i])
        break

else:
    print(sent[-1])