
import json
from src.lab08.models import student_to_dict
from src.lab08.models import student_from_dict


def students_to_json(students: list[dict], path: str) -> None:
    """Сохраняет список валидных записей студентов в JSON файл."""
    valid_students = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(valid_students, f, ensure_ascii=False, indent=2)


def students_from_json(path: str) -> list[dict]:
    """Читает JSON-массив и проверяет все записи студентов."""

    with open(path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Ошибка при чтении JSON: {e}")

    if not isinstance(data, list):
        raise ValueError("JSON-файл должен содержать список студентов.")

    valid_students = []
    errors = []

    for id, student in enumerate(data, start=1):
        try:
            valid_students.append(student_from_dict(student))
        except (ValueError, TypeError) as e:
            errors.append(f"Запись №{id}: {e}")

    if errors:
        print("\nНайдены ошибки:")
        for error in errors:
            print(error)

        print(f"\nВсего найдено ошибок: {len(errors)}")

    return valid_students



if __name__ == "__main__":
    input_path = "data/lab08/students_input.json"
    bad_path = "data/lab08/students_bad.json"
    output_path = "data/lab08/students_output.json"

    students = students_from_json(input_path)

    print("\nСписок студентов:")

    for student in students:
        print("ФИО:", student["fio"])
        print("Дата рождения:", student["birthdate"])
        print("Группа:", student["group"])
        print("Средний балл:", student["gpa"])
        print()

    students_to_json(students, output_path)
    print("Данные успешно сохранены!")

    print("\nПроверка файла с ошибками:")
    bad_students = students_from_json(bad_path)
    