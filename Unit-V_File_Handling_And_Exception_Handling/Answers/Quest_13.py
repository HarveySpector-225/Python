# Q13. Write a program to find the topper from student records in a CSV file.

import csv

topper = ""
highest = -1

# Reading student records

with open("students.csv", "r", newline="") as f:

    reader = csv.DictReader(f)

    for row in reader:

        marks = int(row["Marks"])

        if marks > highest:

            highest = marks
            topper = row["Name"]

# Displaying topper

print("Topper:", topper)
print("Highest Marks:", highest)