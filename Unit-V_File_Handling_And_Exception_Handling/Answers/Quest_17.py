# Q17. Write a program to raise an exception if the entered age is negative.

try:
    age = int(input("Enter age: "))

    if age < 0:
        raise ValueError("Age cannot be negative")

    print("Age:", age)

except ValueError as e:
    print("Error:", e)