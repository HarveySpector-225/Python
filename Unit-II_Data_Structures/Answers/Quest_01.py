# 1. Write a Python program to create a list of 10 numbers entered by the user. Display the list, its length, the first element, and the last element.

# Create an empty list
numbers = []

# Accept 10 numbers from the user
for i in range(10):
    num = int(input("Enter a number: "))
    numbers.append(num)

# Display the list
print("The list is:", numbers)

# Display the length of the list
print("Length of the list:", len(numbers))

# Display the first element
print("First element:", numbers[0])

# Display the last element
print("Last element:", numbers[-1])