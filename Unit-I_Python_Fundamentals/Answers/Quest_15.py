# 15. Write a Python program to reverse a number using a while loop. Example: Input: 1234; Output: 4321.

num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number is:", reverse)