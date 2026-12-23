# 16. Write a Python program to accept a sentence and count the frequency of each word using a dictionary and split().

# Accept a sentence from the user
sentence = input("Enter a sentence: ")

# Split the sentence into words
words = sentence.split()

# Create an empty dictionary
frequency = {}

# Count the frequency of each word
for word in words:
    if word in frequency:
        frequency[word] = frequency[word] + 1
    else:
        frequency[word] = 1

# Display word frequency
print("Word Frequency:")

for word, count in frequency.items():
    print(word, ":", count)