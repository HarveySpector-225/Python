# 17. Write a Python program to store the marks of five students in a dictionary. Find and display the name of the student who scored the highest marks and the highest score.

# Create a dictionary of student marks
students = {
    "Adamya": 85,
    "Harsh": 90,
    "Priya": 95,
    "Sujal": 78,
    "Krupa": 88
}

# Initialize highest marks
highest = 0
topper = ""

# Find the student with highest marks
for name, marks in students.items():
    if marks > highest:
        highest = marks
        topper = name

# Display the result
print("Student with highest marks:", topper)
print("Highest marks:", highest)