# Q19. Write a program to safely read a file and handle FileNotFoundError and PermissionError.

try:
    with open("data.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("File does not exist")

except PermissionError:
    print("Permission denied")

except OSError as e:
    print("File error:", e)