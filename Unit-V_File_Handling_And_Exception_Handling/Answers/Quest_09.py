import csv

# Student records

students = [
    ["Adamya", 18, 85],
    ["Krupa", 19, 92],
    ["Modi", 18, 78]
]

# Creating CSV file

with open("students.csv", "w", newline="") as f:

    writer = csv.writer(f)

    # Writing headings
    writer.writerow(["Name", "Age", "Marks"])

    # Writing student records
    writer.writerows(students)

print("CSV file created successfully")