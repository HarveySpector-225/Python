# 12. Write a Python program to calculate the sum of the first N natural numbers using a for loop.

n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum of first", n, "natural numbers is:", total)