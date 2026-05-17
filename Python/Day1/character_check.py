ch = input("Enter any one character: ")
chr = ord(ch)

if chr >= 65 and chr <= 90:
    print("Upper case.")
elif chr >= 97 and chr <= 122:
    print("Lower case.")
elif chr >= 48 and chr <= 57:
    print("Digit.")
else:
    print("Special symbol.")