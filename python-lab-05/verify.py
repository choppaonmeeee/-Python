from collections import defaultdict
import json
from pathlib import Path
import subprocess
import sys

from individual_01 import calculate as variant_sets
from set_operations import calculate as sample_sets

LAB = Path(__file__).resolve().parent
ALL = defaultdict(list)


def run(script, inputs, expected, error=""):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", f"{script}.py"], cwd=LAB,
        input="\n".join(map(str, inputs)) + "\n", capture_output=True,
        encoding="utf-8", timeout=5,
    )
    actual = (result.stdout or result.stderr).removesuffix("\n")
    assert result.returncode == bool(error), (script, inputs, result)
    assert result.stdout == (expected + "\n" if expected else ""), (script, inputs, result.stdout)
    assert result.stderr == (error + "\n" if error else ""), (script, inputs, result.stderr)
    ALL[script].append({"input": inputs, "expected": error or expected, "output": actual})


def check_sets(script, calculate, inputs, expected):
    unchanged = [set(value) for value in inputs]
    actual = calculate(*unchanged)
    assert actual == tuple(map(set, expected)) and unchanged == list(map(set, inputs))
    show = lambda pair: "\n".join(f"{key}: {', '.join(sorted(values)) or '∅'}"
                                   for key, values in zip("XY", pair))
    ALL[script].append({
        "input": [f"{key} = {', '.join(sorted(value)) or '∅'}"
                  for key, value in zip("ABCD", inputs)],
        "expected": show(expected), "output": show(actual),
    })


def main():
    run("set_operations", [], "X: d, e, j, k, o\nY: c, f, g, h, o, v, y")
    for inputs, expected in [
        (("", "", "", ""), ("", "")), (("a", "a", "a", "a"), ("a", "")),
        (("a", "b", "c", "d"), ("c", "ab")), (("ab", "bc", "c", "a"), ("bc", "b")),
    ]:
        check_sets("set_operations", sample_sets, inputs, expected)

    run("individual_01", [], "X: a, n\nY: a, m, o, p, y, z")
    for inputs, expected in [
        (("", "", "", ""), ("", "")), (("a", "a", "a", "a"), ("a", "")),
        (("a", "b", "c", "d"), ("", "cd")), (("a", "ab", "b", "ac"), ("a", "c")),
    ]:
        check_sets("individual_01", variant_sets, inputs, expected)
    try:
        variant_sets({"А"}, set(), set(), set())
    except ValueError as exc:
        ALL["individual_01"].append({
            "input": ["A = кириллическая А"], "expected": "Исходные множества должны входить в U",
            "output": str(exc),
        })
    else:
        raise AssertionError("Invalid input accepted")

    run("workers", [2026, "add", "Белов Б. Б.", "инженер", 2016, "add",
                     "Андреева А. А.", "техник", 2015, "add", "Волков В. В.",
                     "лаборант", 2026, "list", "select 10", "select 0", "select 11", "exit"],
        "Запись добавлена\nЗапись добавлена\nЗапись добавлена\n"
        "1. Андреева А. А. | техник | 2015\n2. Белов Б. Б. | инженер | 2016\n"
        "3. Волков В. В. | лаборант | 2026\nАндреева А. А.: 11\n"
        "Андреева А. А.: 11\nБелов Б. Б.: 10\nРаботники с таким стажем не найдены")
    run("workers", [2026, "", "list", "select abc", "select -1", "select", "bad", "add",
                     "", "техник", 2010, "add", "А", "инженер", 2027, "list", "exit"],
        "Список пуст\nОшибка: нужен неотрицательный целый стаж\n"
        "Ошибка: нужен неотрицательный целый стаж\nОшибка: укажите стаж\n"
        "Неизвестная команда или неверное число аргументов\n"
        "Ошибка: заполните поля и проверьте год приёма\n"
        "Ошибка: заполните поля и проверьте год приёма\nСписок пуст")

    for line, count, letters in [("молоко", 3, ["о"]), ("Ёж и Ель", 3, ["е", "и", "ё"]), ("", 0, [])]:
        run("vowels", [line], f"Количество: {count}\nРазличные: {letters}")
    for left, right, expected in [("кот!", "ток?", "['к', 'о', 'т']"), ("А", "а", "[]"),
                                  (" a!!", "! a", "[' ', '!', 'a']")]:
        run("common_chars", [left, right], expected)
    run("school", [2, "1а", 20, "1б", 22, "1а", 21, "2а", 18, "1б"],
        "Классы: {'1а': 21, '2а': 18}\nВсего: 39")
    run("school", [0, "А", 2, "Б", 0, "Б"],
        "Ошибка: изменение или добавление отклонено\nКлассы: {}\nВсего: 0")
    run("school", [3, "А", 2, "А", 8, "Б", "x", "А", -1, "А", 9, "В"],
        "Ошибка: запись класса отклонена\nОшибка: запись класса отклонена\n"
        "Ошибка: изменение или добавление отклонено\nОшибка: изменение или добавление отклонено\n"
        "Ошибка: класс для удаления не найден\nКлассы: {'А': 2}\nВсего: 2")
    run("invert_dict", [2, 1, "один", 2, "два"],
        "Исходный: {1: 'один', 2: 'два'}\nОбратный: {'один': 1, 'два': 2}")
    run("invert_dict", [0], "Исходный: {}\nОбратный: {}")
    run("invert_dict", [4, 1, "а", 1, "б", 2, "а", "x", "в"],
        "Ошибка: пара отклонена\nОшибка: пара отклонена\nОшибка: пара отклонена\n"
        "Исходный: {1: 'а'}\nОбратный: {'а': 1}")

    def brigade(inputs, totals, selected, total, prefix=""):
        empty = "" if selected else "Совпадений нет\n"
        run("individual_02", inputs, f"{prefix}Всего по бригадам: {totals}\n"
            f"Отбор: {selected}\n{empty}Всего деталей: {total}")

    brigade([3, "Б", 4, "А", 7, "Б", 3, 7], {"А": 7, "Б": 7}, {"А": 7, "Б": 7}, 14)
    brigade([0, 0], {}, {}, 0)
    brigade([2, "А", 1, "Б", 3, 4], {"А": 1, "Б": 3}, {}, 4)
    brigade([2, "02", 0, "01", 2, 2], {"01": 2, "02": 0}, {"01": 2}, 2)
    brigade([3, "", 3, "А", -1, "Б", 2, 0], {"Б": 2}, {"Б": 2}, 2,
            "Ошибка: запись смены отклонена\nОшибка: запись смены отклонена\n")
    run("individual_02", [0, -1], "", "Ошибка: неверный порог")

    run("individual_03", ["list", "select 2", "exit"], "Список пуст\nСписок пуст")
    run("individual_03", ["add", "Белов Борис", "007", "29.02.2000", "add",
                           "андреев Антон", "001", "02.02.2001", "list", "select 2", "exit"],
        "Запись добавлена\nЗапись добавлена\n"
        "1. Имя: андреев Антон; телефон: 001; дата рождения: 02.02.2001\n"
        "2. Имя: Белов Борис; телефон: 007; дата рождения: 29.02.2000\n"
        "1. Имя: андреев Антон; телефон: 001; дата рождения: 02.02.2001\n"
        "2. Имя: Белов Борис; телефон: 007; дата рождения: 29.02.2000")
    run("individual_03", ["add", "А", "123", "31.12.1999", "add", "А", "124", "01.01.2000",
                           "list", "select 1", "select 12", "select 3", "exit"],
        "Запись добавлена\nЗапись добавлена\n"
        "1. Имя: А; телефон: 123; дата рождения: 31.12.1999\n"
        "2. Имя: А; телефон: 124; дата рождения: 01.01.2000\n"
        "1. Имя: А; телефон: 124; дата рождения: 01.01.2000\n"
        "1. Имя: А; телефон: 123; дата рождения: 31.12.1999\nСовпадений нет")
    run("individual_03", ["add", "А", "123", "29.02.1900", "add", "Б", "+12", "01.01.2000",
                          "add", "В", "001", "1.01.2000", "list", "exit"],
        "Ошибка: некорректная календарная дата\nОшибка: проверьте имя и телефон\n"
        "Ошибка: дата должна иметь формат ДД.ММ.ГГГГ\nСписок пуст")
    run("individual_03", ["", "SELECT", "select 0", "select 13", "select x", "help", "exit"],
        "Ошибка: укажите месяц\nОшибка: месяц должен быть целым от 1 до 12\n"
        "Ошибка: месяц должен быть целым от 1 до 12\nОшибка: месяц должен быть целым от 1 до 12\n"
        "add, list, select МЕСЯЦ, help, exit")

    (LAB / "results").mkdir(exist_ok=True)
    (LAB / "results/checks.json").write_text(json.dumps({
        "python": sys.version.split()[0], "cases": ALL,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{sum(map(len, ALL.values()))} checks passed")


if __name__ == "__main__":
    main()
