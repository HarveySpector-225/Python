# Q2. Explain different file modes in Python with a program demonstrating write and append modes

# Write mode

f = open("demo.txt", "w")
f.write("First Line\n")
f.close()

# Append mode

f = open("demo.txt", "a")
f.write("Second Line\n")
f.close()

# Reading the file

f = open("demo.txt", "r")
print(f.read())
f.close()