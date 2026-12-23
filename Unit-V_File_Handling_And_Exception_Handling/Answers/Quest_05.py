# Q5. Write a program to count the number of lines, words and characters in a text file.

# Creating a file

with open("story.txt", "w") as f:
    f.write("Python is easy\n")
    f.write("I love coding")

# Initializing counters

lines = 0
words = 0
characters = 0

# Reading the file

with open("story.txt", "r") as f:
    for line in f:

        lines = lines + 1

        words = words + len(line.split())

        characters = characters + len(line)

# Displaying result

print("Total Lines:", lines)
print("Total Words:", words)
print("Total Characters:", characters)