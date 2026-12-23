# 18. Write a Python program to print the following right-angled triangle pattern using nested loops.
# *
# * *
# * * *
# * * * *
# * * * * *

for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()