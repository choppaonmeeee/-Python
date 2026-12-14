if __name__ == "__main__":
    try:
        attempts = int(input())
        if attempts < 0:
            raise ValueError
    except ValueError:
        raise SystemExit("Ошибка: неверное количество пар")

    original = {}
    used_values = set()
    for _ in range(attempts):
        key_text = input()
        value = input().strip()
        try:
            key = int(key_text)
            if not value or key in original or value in used_values:
                raise ValueError
        except ValueError:
            print("Ошибка: пара отклонена")
            continue
        original[key] = value
        used_values.add(value)

    inverted = {value: key for key, value in original.items()}
    print(f"Исходный: {original}")
    print(f"Обратный: {inverted}")
