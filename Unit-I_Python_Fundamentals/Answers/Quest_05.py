# 5. Write a Python program to take a student's marks in three subjects and calculate the total and average marks.

subject1 = float(input("Enter marks of Subject 1: "))
subject2 = float(input("Enter marks of Subject 2: "))
subject3 = float(input("Enter marks of Subject 3: "))

total = subject1 + subject2 + subject3

average = total / 3

print("Total Marks:", total)
print("Average Marks:", average)