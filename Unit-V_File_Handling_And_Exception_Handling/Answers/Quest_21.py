import csv
import os

FILE = "contacts.csv"

class DuplicateContactError(Exception):
    pass


def add_contact(name, phone):
    contacts = []

    if os.path.exists(FILE):
        with open(FILE, "r", newline="") as f:
            contacts = list(csv.DictReader(f))

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            raise DuplicateContactError("Contact already exists")

    contacts.append({"name": name, "phone": phone})

    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["name", "phone"]
        )

        writer.writeheader()
        writer.writerows(contacts)

    print("Contact saved")


try:
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    add_contact(name, phone)

except DuplicateContactError as e:
    print("Error:", e)