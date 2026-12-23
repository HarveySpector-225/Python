# 11. Write a Python program to check whether an entered word is a palindrome using string slicing. Display an appropriate message.

# Accept a word from the user
word = input("Enter a word: ")

# Reverse the word using slicing
reverse = word[::-1]

# Check whether the word is palindrome
if word == reverse:
    print("The word is a Palindrome.")
else:
    print("The word is not a Palindrome.")