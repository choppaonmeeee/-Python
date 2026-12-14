def read_record():
    """Read a student or return None if any field is invalid."""
    name = input().strip()
    group = input().strip()
    marks_text = input()
    try:
        marks = list(map(int, marks_text.split()))
    except ValueError:
        return None
    if not name or not group or len(marks) != 5 or any(not 2 <= mark <= 5 for mark in marks):
        return None
    return {"name": name, "group": group, "marks": marks}


def sort_records(records):
    """Return a new list sorted lexicographically by group, ignoring case."""
    return sorted(records, key=lambda record: record["group"].casefold())


def select_records(records):
    """Return records whose mean grade is strictly greater than 4."""
    return [record for record in records if sum(record["marks"]) > 4 * len(record["marks"])]


def display_records(records, *, include_marks=True):
    """Print the records, or a message appropriate for an empty list."""
    if not records:
        print("Список пуст" if include_marks else "Совпадений нет")
    for index, record in enumerate(records, 1):
        line = f"{index}. Студент: {record['name']}; группа: {record['group']}"
        if include_marks:
            line += "; оценки: " + " ".join(map(str, record["marks"]))
        print(line)


def display_help():
    print("add, list, select (без аргумента), help, exit")


def main():
    records = []
    while True:
        match input().casefold().split(maxsplit=1):
            case []:
                continue
            case ["exit"]:
                return
            case ["add"]:
                record = read_record()
                if record is None:
                    print("Ошибка: укажите имя, группу и пять оценок от 2 до 5")
                else:
                    records = sort_records([*records, record])
                    print("Запись добавлена")
            case ["list"]:
                display_records(records)
            case ["select"]:
                display_records(select_records(records), include_marks=False)
            case ["help"]:
                display_help()
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
