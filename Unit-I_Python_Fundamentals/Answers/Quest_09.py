# 9. Write a Python program to check whether a student has passed or failed based on marks. Consider 40 as the minimum passing marks.

marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Congratulations! You have Passed.")
else:
    print("Sorry! You have Failed.")