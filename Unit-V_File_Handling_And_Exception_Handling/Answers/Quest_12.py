# Q12. Write a program to calculate the average marks of students stored in a CSV file.

import csv

total = 0
count = 0

# Reading student records

with open("students.csv", "r", newline="") as f:

    reader = csv.DictReader(f)

    for row in reader:

        marks = int(row["Marks"])

        total = total + marks

        count = count + 1

# Calculating average

if count > 0:

    average = total / count

    print("Total Marks:", total)
    print("Number of Students:", count)
    print("Average Marks:", average)

else:
    print("No student records found")