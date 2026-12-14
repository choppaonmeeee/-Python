def nonnegative(text):
    value = int(text)
    if value < 0:
        raise ValueError
    return value


if __name__ == "__main__":
    try:
        attempts = nonnegative(input())
    except ValueError:
        raise SystemExit("Ошибка: неверное количество смен")
    totals = {}
    for _ in range(attempts):
        brigade = input().strip()
        quantity = input()
        try:
            parts = nonnegative(quantity)
            if not brigade:
                raise ValueError
        except ValueError:
            print("Ошибка: запись смены отклонена")
            continue
        totals[brigade] = totals.get(brigade, 0) + parts

    try:
        threshold = nonnegative(input())
    except ValueError:
        raise SystemExit("Ошибка: неверный порог")

    selected = {name: count for name, count in totals.items() if count >= threshold}
    print(f"Всего по бригадам: {dict(sorted(totals.items()))}")
    print(f"Отбор: {dict(sorted(selected.items()))}")
    if not selected:
        print("Совпадений нет")
    print(f"Всего деталей: {sum(totals.values())}")
