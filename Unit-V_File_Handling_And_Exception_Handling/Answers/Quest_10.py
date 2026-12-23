# Q10. Write a program to read and display records from a CSV file using csv.reader.

import csv

# Reading CSV file

with open("students.csv", "r", newline="") as f:

    reader = csv.reader(f)

    for row in reader:
        print(row)