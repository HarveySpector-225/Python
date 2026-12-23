# Q6. Write a Python program to search for a word in a file and display its line number.

# Creating a file

with open("notes.txt", "w") as f:
    f.write("Python is easy\n")
    f.write("AI and ML are interesting\n")
    f.write("Python is powerful\n")

# Taking word from user

word = input("Enter word to search: ")

found = False

# Searching the word

with open("notes.txt", "r") as f:

    for number, line in enumerate(f, start=1):

        if word.lower() in line.lower():

            print("Word found on line:", number)

            found = True

if found == False:
    print("Word not found")