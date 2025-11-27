import csv
import os

CSV_FILE = "students.csv"

def load_students():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)

def save_students(data):
    with open(CSV_FILE, mode="w", newline="") as file:
        fieldnames = ["id", "name", "email", "password"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

def add_student(student):
    data = load_students()
    data.append(student)
    save_students(data)
