import argparse
import sys

from src.lab08.models import make_student, format_student
from src.lab09 import group


DEFAULT_DB = "data/lab09/students.csv"


def main():
    parser = argparse.ArgumentParser(description="База данных студентов")
    parser.add_argument("--db", default=DEFAULT_DB, help="Путь к CSV-файлу")

    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Добавить студента")
    add_parser.add_argument("--fio", required=True)
    add_parser.add_argument("--birthdate", required=True)
    add_parser.add_argument("--group", required=True)
    add_parser.add_argument("--gpa", required=True, type=float)

    list_parser = commands.add_parser("list", help="Показать студентов")
    list_parser.add_argument("--sort", choices=["fio", "gpa"])

    find_parser = commands.add_parser("find", help="Найти студента")
    find_parser.add_argument("--q", required=True)

    remove_parser = commands.add_parser("remove", help="Удалить студента")
    remove_parser.add_argument("--fio", required=True)

    update_parser = commands.add_parser("update", help="Изменить студента")
    update_parser.add_argument("--fio", required=True)
    update_parser.add_argument("--gpa", type=float)
    update_parser.add_argument("--group")
    update_parser.add_argument("--birthdate")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(
                args.fio, args.birthdate, args.group, args.gpa
            )
            group.add_student(args.db, student)
            print("Студент добавлен")

        elif args.command == "list":
            students = group.list_students(args.db, args.sort)
            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = group.find_students(args.db, args.q)
            for student in students:
                print(format_student(student))
            if not students:
                print("Ничего не найдено")

        elif args.command == "remove":
            count = group.remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                raise ValueError("Укажите хотя бы одно поле для изменения")

            changed = group.update_student(args.db, args.fio, **fields)
            if changed:
                print("Данные студента обновлены")
            else:
                print("Студент не найден")

    except (ValueError, KeyError, TypeError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
