# Q16. Write a program to handle multiple exceptions while accepting two numbers and dividing them.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Division:", a / b)

except ValueError:
    print("Enter numbers only")

except ZeroDivisionError:
    print("Second number cannot be zero")