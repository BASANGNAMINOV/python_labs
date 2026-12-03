
from datetime import date

# Список всех полей студента
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


# Создание студента
def make_student(fio, birthdate, group, gpa):

    # Проверяем ФИО
    if not isinstance(fio, str) or fio.strip() == "":
        raise ValueError("Неправильное ФИО")

    # Проверяем группу
    if not isinstance(group, str) or group.strip() == "":
        raise ValueError("Неправильная группа")

    # Проверяем дату рождения
    if not isinstance(birthdate, str):
        raise ValueError("Дата должна быть строкой")

    try:
        b = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("Неправильный формат даты")

    # Проверяем, чтобы дата не была в будущем
    if b > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    # Проверяем средний балл
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("GPA должен быть числом")

    if gpa < 0 or gpa > 5:
        raise ValueError("GPA должен быть от 0 до 5")

    # Создаем словарь студента
    student = {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa)
    }

    return student


# Проверка готового студента
def validate_student(rec):

    # Проверяем, что это словарь
    if not isinstance(rec, dict):
        raise ValueError("Студент должен быть словарем")

    # Проверяем наличие всех нужных ключей
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неправильный набор полей")

    # Проверяем сами значения
    make_student(
        rec["fio"],
        rec["birthdate"],
        rec["group"],
        rec["gpa"]
    )


# Вычисление возраста студента
def student_age(rec, today=None):

    validate_student(rec)

    b = date.fromisoformat(rec["birthdate"])

    # Если дата не указана, берем сегодняшнюю
    if today is None:
        today = date.today()

    age = today.year - b.year

    # Проверяем, был ли уже день рождения
    if (today.month, today.day) < (b.month, b.day):
        age -= 1

    return age


# Красивый вывод информации о студенте
def format_student(rec):

    validate_student(rec)

    fio = rec["fio"].split()

    # Получаем инициалы
    short_fio = fio[0]

    for name in fio[1:]:
        short_fio += " " + name[0] + "."

    age = student_age(rec)

    return f"{short_fio} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"


# Преобразование студента в словарь
def student_to_dict(rec):

    validate_student(rec)

    # Создаем копию словаря
    return dict(rec)


# Создание студента из готового словаря
def student_from_dict(d):

    if not isinstance(d, dict):
        raise ValueError("Данные должны быть словарем")

    try:
        student = make_student(
            d["fio"],
            d["birthdate"],
            d["group"],
            float(d["gpa"])
        )
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"Ошибка в данных студента: {error}")

    return student
