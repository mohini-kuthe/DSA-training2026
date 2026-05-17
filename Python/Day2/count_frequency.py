#input:[1,2,2,3,4,3,5]
#output:["1":1,"2":2,"3":2,"4":1,"5":1]

# Count frequency of elements in list

num = [1, 2, 2, 3, 4, 3, 5]

count_dict = {}

for i in num:

    if i in count_dict:
        count_dict[i] += 1

    else:
        count_dict[i] = 1

print(count_dict)