# 14. Write a Python program to create a dictionary containing a student's name, roll number, branch, and semester. Display all key-value pairs using a for loop and items().

# Create a dictionary of student details
student = {
    "Name": "Adamya",
    "Roll Number": 2181,
    "Branch": "CSE (AI & ML)",
    "Semester": 1
}

# Display student details
print("Student Details:")

for key, value in student.items():
    print(key, ":", value)