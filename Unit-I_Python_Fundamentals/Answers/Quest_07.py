# 7. Write a Python program to check whether a number is positive, negative, or zero.

num = int(input("Enter a number: "))

if num > 0:
    print(num, "is a Positive number")
elif num < 0:
    print(num, "is a Negative number")
else:
    print("The number is Zero")