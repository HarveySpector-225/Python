# 4. Write a Python program to store marks of five students in a list. Display the marks in ascending order and descending order using list methods.

# Create an empty list
marks = []

# Accept marks of five students
for i in range(5):
    m = int(input("Enter student marks: "))
    marks.append(m)

# Display original marks
print("Original marks:", marks)

# Sort marks in ascending order
marks.sort()
print("Ascending order:", marks)

# Sort marks in descending order
marks.sort(reverse=True)
print("Descending order:", marks)