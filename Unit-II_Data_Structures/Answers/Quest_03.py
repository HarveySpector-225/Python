# 3. Write a Python program to accept a list of integers and a number to search. Display the index of its first occurrence and count how many times it appears. Handle the case when the number is not present.

# Create an empty list
numbers = []

# Accept 5 numbers from the user
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

# Accept the number to search
search = int(input("Enter number to search: "))

# Check whether the number is present
if search in numbers:
    print("First occurrence index:", numbers.index(search))
    print("Number of occurrences:", numbers.count(search))
else:
    print("Number not found in the list.")