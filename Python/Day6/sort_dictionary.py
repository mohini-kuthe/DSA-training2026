# Input:{"C":3,"B":2,"A":1}
# Output:{"A":1,"B":2,"C":3}(Ascending)
# {"C":3,"B":2,"A":1}(Descending)


data = {"C":3, "B":2, "A":1}

# Ascending Order
ascending = dict(sorted(data.items()))

print("Ascending Order:")
print(ascending)

# Descending Order
descending = dict(sorted(data.items(), reverse=True))

print("Descending Order:")
print(descending)