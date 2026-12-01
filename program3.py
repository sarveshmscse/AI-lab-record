students={}
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    department = input("Enter student department: ")
    roll_number = input("Enter student roll number: ")
    students[roll_number] = {"name": name, "age": age, "department": department}
def display_students():
    if not students:
        print("No students found.")
    else:
        for roll_number, details in students.items():
            print("Roll Number: ", roll_number)
            print("Name: ", details["name"])
            print("Age: ", details["age"])
            print("Department: ", details["department"])
            print("-------------------------")
def search_student():
    roll_number = input("Enter roll number to search: ")
    if roll_number in students:
        details = students[roll_number]
        print("Roll Number: ", roll_number)
        print("Name: ", details["name"])
        print("Age: ", details["age"])
        print("Department: ", details["department"])
    else:
        print("Student not found.")
def delete_student():
    roll_number = input("Enter roll number to delete: ")
    if roll_number in students:
        del students[roll_number]
        print("Student deleted successfully.")
    else:
        print("Student not found.")
while True:
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        print("thank you for using the student management system.")
        break
    else:
        print("Invalid choice. Please try again.")                           