# 13. Write a Python program to accept a student's name, roll number, and percentage. Display the details in a neat format using an f-string. Show the percentage up to two decimal places.

# Accept student details
name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
percentage = float(input("Enter percentage: "))

# Display student details using f-string
print("\n----- Student Details -----")
print(f"Name: {name}")
print(f"Roll Number: {roll_no}")
print(f"Percentage: {percentage:.2f}%")