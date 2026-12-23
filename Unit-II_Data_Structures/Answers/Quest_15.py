# 15. Write a Python program to create a dictionary of employee details. Add a new key-value pair, update an existing value, and remove one key using pop(). Display the final dictionary.

# Create a dictionary of employee details
employee = {
    "Name": "Adamya",
    "Age": 19,
    "Salary": 15000
}

# Add a new key-value pair
employee["Department"] = "IT"

# Update an existing value
employee["Salary"] = 15000

# Remove a key using pop()
employee.pop("Age")

# Display the final dictionary
print("Updated Employee Details:")
print(employee)