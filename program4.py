# Student Record Management with List, Tuple, Dictionary and CSV
import csv
from pathlib import Path


STUDENTS = [
    {"RollNo": "101", "Name": "Anitha", "Department": "CSE", "Mark": 86},
    {"RollNo": "102", "Name": "Bala", "Department": "CSE", "Mark": 91},
    {"RollNo": "103", "Name": "Chitra", "Department": "ECE", "Mark": 78},
]

FIELDS = ["RollNo", "Name", "Department", "Mark"]
BASE_DIR = Path(__file__).resolve().parent


def main():
    # Tuple example: fixed course details
    course = ("Python", 4)
    print("Course Tuple:", course)

    # Write text file
    text_file = BASE_DIR / "students.txt"
    with text_file.open("w", encoding="utf-8") as file:
        for student in STUDENTS:
            file.write(str(student) + "\n")

    # Write CSV file
    csv_file = BASE_DIR / "students.csv"
    with csv_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(STUDENTS)

    # Read CSV file
    print("\n--- Records from CSV ---")
    with csv_file.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["RollNo"], row["Name"], row["Department"], row["Mark"])


if __name__ == "__main__":
    main()
