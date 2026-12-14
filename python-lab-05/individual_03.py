from datetime import date
import re


def read_person():
    name = input().strip()
    phone = input().strip()
    birth_text = input().strip()
    if not name or not re.fullmatch(r"[0-9]{3,}", phone):
        raise ValueError("проверьте имя и телефон")
    if not re.fullmatch(r"[0-9]{2}\.[0-9]{2}\.[0-9]{4}", birth_text):
        raise ValueError("дата должна иметь формат ДД.ММ.ГГГГ")
    day, month, year = map(int, birth_text.split("."))
    try:
        date(year, month, day)
    except ValueError:
        raise ValueError("некорректная календарная дата") from None
    return {"name": name, "phone": phone, "birth": [day, month, year]}


def show_people(people, empty_message):
    if not people:
        print(empty_message)
    for index, person in enumerate(people, 1):
        day, month, year = person["birth"]
        print(f"{index}. Имя: {person['name']}; телефон: {person['phone']}; "
              f"дата рождения: {day:02d}.{month:02d}.{year:04d}")


def main():
    people = []
    while True:
        parts = input().strip().split(maxsplit=1)
        if not parts:
            continue
        parts[0] = parts[0].casefold()
        match parts:
            case ["exit"]:
                return
            case ["add"]:
                try:
                    person = read_person()
                except ValueError as error:
                    print(f"Ошибка: {error}")
                    continue
                people.append(person)
                people.sort(key=lambda record: record["name"].casefold())
                print("Запись добавлена")
            case ["list"]:
                show_people(people, "Список пуст")
            case ["select", argument]:
                try:
                    month = int(argument)
                    if not 1 <= month <= 12:
                        raise ValueError
                except ValueError:
                    print("Ошибка: месяц должен быть целым от 1 до 12")
                    continue
                matching = [person for person in people if person["birth"][1] == month]
                show_people(matching, "Совпадений нет" if people else "Список пуст")
            case ["select"]:
                print("Ошибка: укажите месяц")
            case ["help"]:
                print("add, list, select МЕСЯЦ, help, exit")
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
