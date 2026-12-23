# Q20. Write a program to safely read integers from a file and skip invalid lines.

total = 0
bad_lines = 0

try:
    with open("numbers.txt", "r") as f:

        for line_no, line in enumerate(f, start=1):
            try:
                total += int(line.strip())

            except ValueError:
                print("Skipping invalid line:", line_no)
                bad_lines += 1

    print("Total:", total)
    print("Invalid lines:", bad_lines)

except FileNotFoundError:
    print("numbers.txt not found")