# Q14. What is exception handling? Write a program to handle division by zero using try-except.

# Handling division by zero

try:

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Result:", result)

except ZeroDivisionError:

    print("Cannot divide by zero")

except ValueError:

    print("Please enter valid numbers")