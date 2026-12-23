# 7. Write a Python program to create a 3 × 3 matrix using a nested list. Display the matrix row by row and calculate the sum of all its elements.

# Create a 3x3 matrix using nested list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Display the matrix
print("The 3x3 Matrix is:")

for row in matrix:
    print(row)

# Calculate the sum of all elements
total = 0

for row in matrix:
    for num in row:
        total = total + num

# Display the sum
print("Sum of all elements:", total)