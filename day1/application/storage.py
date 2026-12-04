import json


def save_students(students, filename):
    """Save students to a JSON file."""
    data = []

    for student in students:
        data.append({
            "name": student.name,
            "age": student.age,
            "python": student.python,
            "mathematics": student.mathematics,
            "communication": student.communication,
        })

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_students(filename, student_class):
    """Load students from a JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    students = []
    if not isinstance(data, list):
        return students

    for item in data:
        try:
            students.append(student_class(
                item["name"],
                item["age"],
                item["python"],
                item["mathematics"],
                item["communication"],
            ))
        except (KeyError, TypeError):
            continue

    return students
