from collections import defaultdict
from copy import deepcopy
import json
from math import isclose, nan
from pathlib import Path
import subprocess
import sys

import geometry
import individual_01 as students
from individual_02 import format_all
from individual_03 import to_tuple
from individual_04 import even_numbers, even_numbers_loop
from median import median
import recursion
import workers

LAB = Path(__file__).resolve().parent


def main():
    report = defaultdict(list)

    def case(script, scenario, actual, expected):
        assert actual == expected, (script, scenario, actual, expected)
        report[script].append({"input": [scenario], "expected": str(expected), "output": str(actual)})

    def direct(script, function, args, expected, **kwargs):
        case(script, f"{function.__name__}{args!r} {kwargs or ''}".rstrip(), function(*args, **kwargs), expected)

    def fails(script, function, args, error):
        try:
            function(*args)
        except error as exc:
            case(script, f"{function.__name__}{args!r}", type(exc).__name__, error.__name__)
        else:
            raise AssertionError(f"Expected {error.__name__}")

    def command(script, inputs, expected, error=False):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", f"{script}.py"], cwd=LAB,
            input="\n".join(map(str, inputs)) + "\n", capture_output=True,
            encoding="utf-8", timeout=5,
        )
        assert result.returncode == int(error), (script, inputs, result)
        assert not (result.stdout if error else result.stderr), result
        actual = (result.stderr if error else result.stdout).rstrip("\n")
        assert actual == expected, (script, inputs, actual, expected)
        report[script].append({"input": inputs, "expected": expected, "output": actual})

    direct("geometry", geometry.rectangle_area, (3, 5), 15)
    direct("geometry", geometry.triangle_area, (4, 5), 10)
    circle = geometry.circle_area(2)
    assert isclose(circle, 12.5663706144, rel_tol=1e-9)
    case("geometry", "circle_area(2)", round(circle, 8), 12.56637061)
    cylinder = geometry.cylinder_areas(3, 7)
    assert all(isclose(a, b, rel_tol=1e-9) for a, b in zip(cylinder, (131.946891451, 188.495559215)))
    case("geometry", "cylinder_areas(3, 7)", tuple(round(x, 6) for x in cylinder), (131.946891, 188.495559))
    command("geometry", ["cylinder", 3, 7], "Боковая: 131.95; полная: 188.50")
    for value in (0, "nan"):
        command("geometry", ["circle", value], "Ошибка: размеры должны быть конечными и положительными", True)
    command("geometry", ["circle", "abc"], "Ошибка: введите числа", True)

    for values, expected in (((), None), ((3, 7, 1, 6, 9), 6), ((1, 5, 8, 4, 3, 9), 4.5), ((-2, -2, 10), -2)):
        direct("median", median, values, expected)
    fails("median", median, (True,), TypeError)
    fails("median", median, (nan,), ValueError)
    case("median", "Тип медианы нечётного набора", type(median(3, 6, 9)).__name__, "int")

    command("workers", [2026, "add", "Белов Б. Б.", "инженер", 2016, "add",
                     "Андреева А. А.", "техник", 2015, "add", "Волков В. В.",
                     "лаборант", 2026, "list", "select 10", "select 0", "select 11", "exit"],
        "Запись добавлена\nЗапись добавлена\nЗапись добавлена\n"
        "1. Андреева А. А. | техник | 2015\n2. Белов Б. Б. | инженер | 2016\n"
        "3. Волков В. В. | лаборант | 2026\nАндреева А. А.: 11\n"
        "Андреева А. А.: 11\nБелов Б. Б.: 10\nРаботники с таким стажем не найдены")
    command("workers", [2026, "list", "select -1", "select", "add", "", "мастер", 2027, "list", "exit"],
            "Список пуст\nОшибка: нужен неотрицательный целый стаж\n"
            "Неизвестная команда или неверное число аргументов\nОшибка: запись не добавлена\nСписок пуст")
    staff = [{"name": "Белов", "post": "инженер", "year": 2016},
             {"name": "Андреева", "post": "техник", "year": 2015}]
    snapshot = deepcopy(staff)
    direct("workers", workers.sort_workers, (staff,), staff[::-1])
    direct("workers", workers.select_workers, (staff, 10, 2026), [staff[1]])
    assert staff == snapshot

    for number, fact, fib in ((0, 1, 0), (1, 1, 1), (5, 120, 5), (10, 3628800, 55),
                              (20, 2432902008176640000, 6765)):
        results = (recursion.factorial(number), recursion.fib_plain(number),
                   recursion.fib_cached(number), recursion.fib_iterative(number))
        case("recursion", f"n = {number}; факториал и три Фибоначчи", results, (fact, fib, fib, fib))
    for value in (-1, 21, "abc"):
        command("recursion", [value], "Ошибка: допустимо целое число от 0 до 20", True)
    recursion.fib_cached.cache_clear()
    assert recursion.fib_cached(10) == 55
    cold = recursion.fib_cached.cache_info()
    assert recursion.fib_cached(10) == 55
    warm = recursion.fib_cached.cache_info()
    case("recursion", "Первый вызов F(10): попадания, промахи, размер", (cold.hits, cold.misses, cold.currsize), (8, 11, 11))
    case("recursion", "Повторный вызов F(10): попадания, промахи, размер", (warm.hits, warm.misses, warm.currsize), (9, 11, 11))

    command("individual_01", ["list", "select", "exit"], "Список пуст\nСовпадений нет")
    command("individual_01", ["add", "Белов Б.", "2", "4 4 4 4 4", "select", "exit"],
            "Запись добавлена\nСовпадений нет")
    command("individual_01", ["add", "Белов Б.", "2", "5 4 4 4 4",
               "add", "Андреева А.", "10", "5 5 5 5 5", "list", "select", "exit"],
            "Запись добавлена\nЗапись добавлена\n"
            "1. Студент: Андреева А.; группа: 10; оценки: 5 5 5 5 5\n"
            "2. Студент: Белов Б.; группа: 2; оценки: 5 4 4 4 4\n"
            "1. Студент: Андреева А.; группа: 10\n2. Студент: Белов Б.; группа: 2")
    command("individual_01", ["add", "А", "Г1", "5 5 6 5 5",
               "add", "Б", "Г1", "5 5 5 5", "list", "exit"],
            "Ошибка: укажите имя, группу и пять оценок от 2 до 5\n"
            "Ошибка: укажите имя, группу и пять оценок от 2 до 5\nСписок пуст")
    command("individual_01", ["add", "А", "g1", "5 5 4 4 4", "add", "Б", "G1", "5 5 5 5 5",
               "select 4", "select", "help", "exit"],
            "Запись добавлена\nЗапись добавлена\nНеизвестная команда или неверное число аргументов\n"
            "1. Студент: А; группа: g1\n2. Студент: Б; группа: G1\nadd, list, select (без аргумента), help, exit")
    records = [{"name": "A", "group": "2", "marks": [4]*5},
               {"name": "B", "group": "10", "marks": [5]*5}]
    snapshot = deepcopy(records)
    direct("individual_01", students.sort_records, (records,), records[::-1])
    direct("individual_01", students.select_records, (records,), [records[1]])
    assert records == snapshot

    direct("individual_02", format_all, ("User: {name}, ID: {}", 12, 34),
           ["User: Alice, ID: 12", "User: Alice, ID: 34"], name="Alice")
    direct("individual_02", format_all, ("{missing} {}",), [])
    direct("individual_02", format_all, ("{:03d}", 3, 9), ["003", "009"])
    direct("individual_02", format_all, ("{} {x}", "а", "а"), ["а None", "а None"], x=None)
    fails("individual_02", format_all, ("{missing} {}", 1), KeyError)
    fails("individual_02", format_all, ("{", 1), ValueError)

    for source, answer in (([1, [2, [3, 4]]], (1, (2, (3, 4)))), ([], ()),
                            ({"x": ([1], {"y": []})}, {"x": ((1,), {"y": ()})}),
                            (([1], [1]), ((1,), (1,))), (None, None), ({}, {})):
        snapshot = deepcopy(source)
        direct("individual_03", to_tuple, (source,), answer)
        assert source == snapshot

    for values, answer in (([-3, -2, 0, 5, 6], [-2, 0, 6]), ([], []), ([4], [4]),
                            ([2, 2, 3, 2], [2, 2, 2]), ([-10**6, -1, 10**6], [-10**6, 10**6]),
                            ([-3, 5], [])):
        snapshot = values.copy()
        direct("individual_04", even_numbers, (values,), answer)
        assert values == snapshot and even_numbers_loop(values) == answer

    (LAB / "results").mkdir(exist_ok=True)
    (LAB / "results/checks.json").write_text(json.dumps({
        "python": sys.version.split()[0], "cases": report,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{sum(map(len, report.values()))} checks passed")


if __name__ == "__main__":
    main()
