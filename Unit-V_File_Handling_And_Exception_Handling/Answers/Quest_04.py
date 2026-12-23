# Q4. Why is the with statement preferred in file handling? Demonstrate it with a program.

# Writing data using with statement

with open("message.txt", "w") as f:
    f.write("Welcome to Python Programming")
    f.write("\nB.Tech AI and ML")

print("Data written successfully")

# Checking whether file is closed
print("File closed:", f.closed)