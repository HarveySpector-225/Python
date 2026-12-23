# 9. Write a Python program to accept a sentence and display it in uppercase, lowercase, and title case. Remove extra spaces from the beginning and end of the sentence.

# Accept a sentence from the user
sentence = input("Enter a sentence: ")

# Remove extra spaces from beginning and end
sentence = sentence.strip()

# Display the sentence in different cases
print("Original Sentence:", sentence)
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title Case:", sentence.title())