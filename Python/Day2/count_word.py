# Count number of words in a sentence

sentence = input("Enter a sentence: ")

# Split sentence into words
words = sentence.split()

# Count words
count = len(words)

print("Number of words =", count)