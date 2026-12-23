# 18. Write a Python program to accept a list of integers and remove duplicate values by converting the list into a set. Display the original list and the unique values.

# Create an empty list
numbers = []

# Accept 5 numbers from the user
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

# Convert list into set
unique_numbers = set(numbers)

# Display original list and unique values
print("Original List:", numbers)
print("Unique Values:", unique_numbers)