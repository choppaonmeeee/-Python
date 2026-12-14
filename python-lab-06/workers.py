def get_worker(reference_year):
    """Read one worker, or return None for an invalid record."""
    name = input().strip()
    post = input().strip()
    try:
        year = int(input())
    except ValueError:
        return None
    if not name or not post or not 1 <= year <= reference_year:
        return None
    return {"name": name, "post": post, "year": year}


def sort_workers(staff):
    """Return new list ordered by name."""
    return sorted(staff, key=lambda worker: worker["name"].casefold())


def select_workers(staff, period, reference_year):
    """Return workers whose tenure strictly exceeds period."""
    return [worker for worker in staff if reference_year - worker["year"] > period]


def display_workers(staff):
    """Print all fields of the supplied records."""
    if not staff:
        print("Список пуст")
    for number, worker in enumerate(staff, 1):
        print(f"{number}. {worker['name']} | {worker['post']} | {worker['year']}")


def display_help():
    print("add, list, select N, help, exit")


def main():
    try:
        reference_year = int(input())
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        raise SystemExit("Ошибка: отчётный год должен быть целым от 1 до 9999") from None
    staff = []
    while True:
        match input().casefold().split():
            case []:
                continue
            case ["exit"]:
                return
            case ["add"]:
                worker = get_worker(reference_year)
                if worker is None:
                    print("Ошибка: запись не добавлена")
                else:
                    staff = sort_workers([*staff, worker])
                    print("Запись добавлена")
            case ["list"]:
                display_workers(staff)
            case ["select", text]:
                try:
                    period = int(text)
                    if period < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка: нужен неотрицательный целый стаж")
                    continue
                selected = select_workers(staff, period, reference_year)
                if not selected:
                    print("Работники с таким стажем не найдены")
                for worker in selected:
                    print(f"{worker['name']}: {reference_year - worker['year']}")
            case ["help"]:
                display_help()
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
