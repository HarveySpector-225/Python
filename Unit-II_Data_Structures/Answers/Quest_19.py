# 19. Create two sets of student roll numbers. Write a Python program to display their union, intersection, difference (A - B), and symmetric difference.

# Create two sets
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# Display both sets
print("Set A:", A)
print("Set B:", B)

# Perform set operations
print("Union:", A.union(B))
print("Intersection:", A.intersection(B))
print("Difference (A-B):", A.difference(B))
print("Symmetric Difference:", A.symmetric_difference(B))