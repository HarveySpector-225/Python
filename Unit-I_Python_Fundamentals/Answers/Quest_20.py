# 20. Write a Python program to print all odd numbers between 1 and 50 using a for loop and continue statement.

for i in range(1, 51):
    if i % 2 == 0:
        continue
    print(i, end=" ")