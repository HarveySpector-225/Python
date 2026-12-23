# 20. Write a Python program to store the names and marks of five students using a dictionary. Display all students and marks, calculate the class average, and display the topper's name and marks.

# Create a dictionary of student marks
students = {
    "Adamya": 85,
    "Sujal": 90,
    "Harsh": 95,
    "Kakashi": 78,
    "Krupa": 88
}

# Initialize variables
total = 0
highest = 0
topper = ""

# Display student details
print("Student Marks:")

for name, marks in students.items():
    print(name, ":", marks)

    # Calculate total marks
    total = total + marks

    # Find topper
    if marks > highest:
        highest = marks
        topper = name

# Calculate class average
average = total / len(students)

# Display results
print("\nTotal Marks:", total)
print("Class Average:", average)
print("Topper:", topper)
print("Highest Marks:", highest)