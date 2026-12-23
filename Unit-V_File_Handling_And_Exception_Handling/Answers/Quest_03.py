# Q3. Write a Python program to read a text file using read(), readline() and readlines().

# Creating a file

f = open("student.txt", "w")

f.write("Adamya\n")
f.write("Krupa\n")
f.write("Gandhi\n")

f.close()


# Using read()

f = open("student.txt", "r")
print("Using read():")
print(f.read())
f.close()


# Using readline()

f = open("student.txt", "r")
print("Using readline():")
print(f.readline())
f.close()


# Using readlines()

f = open("student.txt", "r")
print("Using readlines():")
print(f.readlines())
f.close()