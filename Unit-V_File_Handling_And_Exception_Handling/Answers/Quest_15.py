# Q15. Write a program to demonstrate try, except, else and finally blocks.

# Demonstrating exception handling blocks

try:

    num = int(input("Enter a number: "))

    result = 100 / num

except ValueError:

    print("Invalid input! Enter a number.")

except ZeroDivisionError:

    print("Number cannot be zero.")

else:

    print("Result:", result)

finally:

    print("Program execution completed.")