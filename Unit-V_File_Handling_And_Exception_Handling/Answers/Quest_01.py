# Q1. What is file handling in Python? Write a program to create a text file and write data into it.

# Creating and writing data into a file

f = open("student.txt", "w")

f.write("Name: Aman\n")
f.write("Course: B.Tech AI & ML\n")
f.write("Year: First Year\n")

f.close()

print("Data written successfully")