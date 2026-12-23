# 12. Write a Python program to accept a sentence, split it into individual words, and then join the words using a hyphen (-). Display both results.

# Accept a sentence from the user
sentence = input("Enter a sentence: ")

# Split the sentence into words
words = sentence.split()

# Join the words using hyphen
result = "-".join(words)

# Display the results
print("Words after splitting:", words)
print("Sentence after joining:", result)