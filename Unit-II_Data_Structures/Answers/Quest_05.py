# 5. Given a list of numbers from 10 to 100, write a program to display the first three elements, last three elements, alternate elements, and the reversed list using slicing.

# Create a list of numbers
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Display the original list
print("Original list:", numbers)

# Display first three elements
print("First three elements:", numbers[:3])

# Display last three elements
print("Last three elements:", numbers[-3:])

# Display alternate elements
print("Alternate elements:", numbers[::2])

# Display the reversed list
print("Reversed list:", numbers[::-1])