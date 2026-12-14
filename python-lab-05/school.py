def read_count(text):
    value = int(text)
    if value < 0:
        raise ValueError
    return value


def read_class():
    label = input().strip()
    count_text = input()
    if not label:
        raise ValueError
    return label, read_count(count_text)


def main():
    try:
        attempts = read_count(input())
    except ValueError:
        raise SystemExit("Ошибка: неверное количество классов")
    school = {}
    for _ in range(attempts):
        try:
            label, size = read_class()
            if label in school:
                raise ValueError
        except ValueError:
            print("Ошибка: запись класса отклонена")
            continue
        school[label] = size

    for must_exist in (True, False):
        try:
            label, size = read_class()
            if (label in school) != must_exist:
                raise ValueError
        except ValueError:
            print("Ошибка: изменение или добавление отклонено")
            continue
        school[label] = size

    label = input().strip()
    if label in school:
        del school[label]
    else:
        print("Ошибка: класс для удаления не найден")

    print(f"Классы: {dict(sorted(school.items()))}")
    print(f"Всего: {sum(school.values())}")


if __name__ == "__main__":
    main()
