# write a program to extract all mobile numbers
# from input.txt where numbers are mixed with normal text

import re

f1 = open("Input.txt","r")
f2 = open("output.txt", "w")

for line in f1:
    list = re.findall("[7-9]\d{9}", line)

    for n in list:
        f2.write(n + "\n")
        print(n)

f1.close()
f2.close()

print("Mobile numbers extracted successfully.")