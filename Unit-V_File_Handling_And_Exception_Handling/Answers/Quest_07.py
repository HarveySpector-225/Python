# Q7. Write a program to copy the contents of one text file into another file.

# Creating original file

with open("original.txt", "w") as f:
    f.write("Welcome to Python\n")
    f.write("B.Tech AI and ML\n")
    f.write("File Handling")

# Copying contents

with open("original.txt", "r") as source:
    with open("copy.txt", "w") as destination:

        for line in source:
            destination.write(line)

print("File copied successfully")