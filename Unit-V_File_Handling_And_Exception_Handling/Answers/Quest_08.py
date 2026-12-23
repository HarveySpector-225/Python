# Q8. Explain tell() and seek() with a Python program.

# Using tell() and seek()

with open("sample.txt", "w+") as f:

    f.write("Python")

    # Checking current position
    print("Position:", f.tell())

    # Moving pointer to beginning
    f.seek(0)

    print("After seek:", f.tell())

    # Reading file
    print("Content:", f.read())