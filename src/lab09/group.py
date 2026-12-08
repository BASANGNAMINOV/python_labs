import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    student_to_dict,
    validate_student,
)


def ensure_storage(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(STUDENT_FIELDS)


def load_students(path):
    ensure_storage(path)

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Неправильный заголовок CSV-файла")

        students = []
        for number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"Лишние колонки в строке {number}")

            try:
                student = student_from_dict(row)
            except (ValueError, KeyError, TypeError) as error:
                raise ValueError(f"Ошибка в строке {number}: {error}")

            students.append(student)

    return students


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()

        for student in students:
            writer.writerow(student_to_dict(student))


def add_student(path, student):
    validate_student(student)

    students = load_students(path)

    # Не добавляем студента с таким же ФИО.
    for old_student in students:
        if old_student["fio"] == student["fio"]:
            raise ValueError("Студент с таким ФИО уже существует")

    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    students = load_students(path)

    if sort_by is None:
        return students

    if sort_by == "fio":
        return sorted(students, key=lambda student: student["fio"].lower())

    if sort_by == "gpa":
        return sorted(students, key=lambda student: student["gpa"])

    raise ValueError("Сортировка должна быть fio или gpa")


def find_students(path, substr):
    students = load_students(path)
    query = substr.lower()

    return [
        student for student in students
        if query in student["fio"].lower()
    ]


def remove_student(path, fio):
    students = load_students(path)
    new_students = [
        student for student in students
        if student["fio"] != fio
    ]

    deleted = len(students) - len(new_students)
    save_students(path, new_students)

    return deleted


def update_student(path, fio, **fields):
    students = load_students(path)

    for field in fields:
        if field not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {field}")

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated_student = student.copy()
            updated_student.update(fields)

            # CSV и аргументы командной строки передают GPA строкой.
            if "gpa" in updated_student:
                updated_student["gpa"] = float(updated_student["gpa"])

            validate_student(updated_student)
            students[i] = updated_student
            save_students(path, students)
            return True

    return False
