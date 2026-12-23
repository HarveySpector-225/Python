# 10. Write a Python program to accept a string and count the total number of vowels (a, e, i, o, u). The program should work for both uppercase and lowercase letters.

# Accept a string from the user
text = input("Enter a string: ")

# Initialize vowel count
count = 0

# Check each character
for ch in text:
    if ch.lower() in "aeiou":
        count = count + 1

# Display the total number of vowels
print("Total number of vowels:", count)