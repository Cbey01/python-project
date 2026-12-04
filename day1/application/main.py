from student import Student
from student_manager import StudentManager
from storage import load_students, save_students
from pathlib import Path


STUDENT_FILE = Path(__file__).with_name("students.json")


def read_marks(prompt):
    while True:
        try:
            marks = float(input(prompt))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def read_age():
    while True:
        try:
            age = int(input("Enter age: "))
            if age > 0:
                return age
            print("Age must be greater than 0.")
        except ValueError:
            print("Please enter a valid whole number.")


def main():
    manager = StudentManager()

    for student in load_students(STUDENT_FILE, Student):
        manager.add_student(student)

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Find Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if not name:
                print("Student name cannot be empty.")
                continue

            age = read_age()
            python_marks = read_marks("Enter Python marks: ")
            mathematics_marks = read_marks("Enter Mathematics marks: ")
            communication_marks = read_marks("Enter Communication marks: ")

            manager.add_student(Student(
                name,
                age,
                python_marks,
                mathematics_marks,
                communication_marks,
            ))
            save_students(manager.students, STUDENT_FILE)
            print("Student added successfully.")

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            name = input("Enter student name: ").strip()
            student = manager.find_student(name)
            if student is None:
                print("Student not found.")
            else:
                student.display()

        elif choice == "4":
            name = input("Enter student name: ").strip()
            python_marks = read_marks("Enter new Python marks: ")
            mathematics_marks = read_marks("Enter new Mathematics marks: ")
            communication_marks = read_marks("Enter new Communication marks: ")

            if manager.update_student(
                name,
                python_marks,
                mathematics_marks,
                communication_marks,
            ):
                save_students(manager.students, STUDENT_FILE)
                print("Student updated successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            name = input("Enter student name: ").strip()
            if manager.delete_student(name):
                save_students(manager.students, STUDENT_FILE)
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "6":
            print("Exiting application.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
