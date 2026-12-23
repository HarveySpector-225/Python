# Q11. Write a program to read student details from a CSV file using DictReader.

import csv

# Reading student details

with open("students.csv", "r", newline="") as f:

    reader = csv.DictReader(f)

    for row in reader:

        print("Name:", row["Name"])
        print("Age:", row["Age"])
        print("Marks:", row["Marks"])
        print("----------------")