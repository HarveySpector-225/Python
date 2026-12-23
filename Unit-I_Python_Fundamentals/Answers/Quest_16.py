# 16. Write a Python program to calculate the sum of digits of a number using a while loop. Example: Input: 1234; Output: 10.

num = int(input("Enter a number: "))

total = 0

while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum of digits is:", total)