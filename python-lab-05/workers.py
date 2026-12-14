def show_workers(records):
    if not records:
        print("Список пуст")
    for number, worker in enumerate(records, 1):
        print(f"{number}. {worker['name']} | {worker['post']} | {worker['year']}")


def select_workers(records, reference_year, period):
    selected = []
    for worker in records:
        experience = reference_year - worker["year"]
        matches = experience > period
        if matches:
            selected.append((worker["name"], experience))
    return selected


def main():
    try:
        reference_year = int(input())
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        raise SystemExit("Ошибка: отчётный год должен быть целым от 1 до 9999")
    workers = []
    while True:
        parts = input().casefold().split()
        match parts:
            case []:
                continue
            case ["exit"]:
                return
            case ["add"]:
                name = input().strip()
                post = input().strip()
                try:
                    year = int(input())
                    if not name or not post or not 1 <= year <= reference_year:
                        raise ValueError
                except ValueError:
                    print("Ошибка: заполните поля и проверьте год приёма")
                    continue
                workers.append({"name": name, "post": post, "year": year})
                workers.sort(key=lambda worker: worker["name"].casefold())
                print("Запись добавлена")
            case ["list"]:
                show_workers(workers)
            case ["select", argument]:
                try:
                    period = int(argument)
                    if period < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка: нужен неотрицательный целый стаж")
                    continue
                selected = select_workers(workers, reference_year, period)
                if not selected:
                    print("Работники с таким стажем не найдены")
                for name, experience in selected:
                    print(f"{name}: {experience}")
            case ["help"]:
                print("add, list, select N, help, exit")
            case ["select"]:
                print("Ошибка: укажите стаж")
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
