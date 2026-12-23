# 8. Write a Python program to store the names and marks of three students in a nested list. Display each student's name, marks, and total marks.

# Create a nested list of student details
students = [
    ["Rahul", 75, 80, 85],
    ["Aman", 70, 90, 80],
    ["Priya", 85, 88, 92]
]

# Display student details
for student in students:
    print("Student Name:", student[0])
    print("Marks:", student[1], student[2], student[3])

    # Calculate total marks
    total = student[1] + student[2] + student[3]

    print("Total Marks:", total)
    print()