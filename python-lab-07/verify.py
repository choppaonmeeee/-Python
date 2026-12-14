from collections import defaultdict
from contextlib import redirect_stdout
from inspect import getgeneratorstate
from io import StringIO
import json
from pathlib import Path
import re
import subprocess
import sys

from closures import make_counter
from coroutine import ResetStats, running_stats
from decorators import ratio
from generator_pipeline import above_threshold, read_batches
from individual_01 import make_clamper
from individual_02 import add, scale_result
from individual_03 import numbered_above

LAB = Path(__file__).resolve().parent


def main():
    report = defaultdict(list)

    def check(script, scenario, actual, expected):
        assert actual == expected, (script, scenario, actual, expected)
        report[script].append({"input": [scenario], "expected": str(expected), "output": str(actual)})

    states = [0, 10]
    counters = [make_counter(0, 2), make_counter(10, -1)]
    counter_trace = []
    for index, expected in ((0, 2), (1, 9), (0, 4), (1, 8), (0, 6)):
        states[index] = counters[index]()
        check("closures", f"Счётчик {index + 1}", states[index], expected)
        counter_trace.append([index + 1, *states])

    output = StringIO()
    with redirect_stdout(output):
        quotient = ratio(9, denominator=3)
        try:
            ratio(9, denominator=0)
        except ZeroDivisionError:
            raised = True
        else:
            raised = False
    check("decorators", "ratio(9, denominator=3)", quotient, 3.0)
    check("decorators", "ratio(9, denominator=0) вызвал исключение", raised, True)
    check("decorators", "Оба вызова напечатали измерение",
          len(re.findall(r"^Вычисление отношения: \d+\.\d{6} с$", output.getvalue(), re.M)), 2)
    check("decorators", "Имя и документация совпадают с исходными",
          (ratio.__name__, ratio.__doc__), (ratio.__wrapped__.__name__, ratio.__wrapped__.__doc__))

    stream = above_threshold(read_batches([[18, 22], [], [20, 25, 21]]), 20)
    check("generator_pipeline", "next(stream)", next(stream), 22)
    check("generator_pipeline", "Остаток", list(stream), [25, 21])
    check("generator_pipeline", "Повторный обход", list(stream), [])
    check("generator_pipeline", "Нет значений выше порога", next(above_threshold([20, 19], 20), None), None)

    events = []
    stream = running_stats(events)
    exchange = []

    def step(action, accepted, actual, expected, state):
        result = (actual, getgeneratorstate(stream))
        check("coroutine", action, result, (expected, state))
        exchange.append([action, accepted, str(actual), result[1], len(events)])

    step("Создание", "—", None, None, "GEN_CREATED")
    step("next()", "—", next(stream), (0, 0), "GEN_SUSPENDED")
    step("send(5)", "5", stream.send(5), (1, 5), "GEN_SUSPENDED")
    step("send(-2)", "−2", stream.send(-2), (2, 3), "GEN_SUSPENDED")
    step("throw(ResetStats)", "сигнал", stream.throw(ResetStats()), (0, 0), "GEN_SUSPENDED")
    step("send(7)", "7", stream.send(7), (1, 7), "GEN_SUSPENDED")
    try:
        stream.send(None)
    except StopIteration as exc:
        step("send(None), итог StopIteration.value", "None", exc.value, (1, 7), "GEN_CLOSED")
    else:
        raise AssertionError("Session did not finish")
    check("coroutine", "Очистка при штатном завершении", events.copy(), ["сеанс завершён"])
    stream = running_stats(events)
    step("next() во втором сеансе", "—", next(stream), (0, 0), "GEN_SUSPENDED")
    step("send(100) во втором сеансе", "100", stream.send(100), (1, 100), "GEN_SUSPENDED")
    step("close()", "GeneratorExit", stream.close(), None, "GEN_CLOSED")
    check("coroutine", "Очистка после close()", events, ["сеанс завершён", "сеанс завершён"])

    first, second = make_clamper(0, 10), make_clamper(-5, 5)
    for label, func, value, expected in (
        ("[0, 10]", first, -2, 0), ("[−5, 5]", second, -2, -2),
        ("[0, 10]", first, 5, 5), ("[−5, 5]", second, 12, 5),
        ("[0, 10]", first, 12, 10), ("[0, 10]", first, 10, 10),
        ("[0, 10]", first, True, None), ("[0, 10]", first, float("nan"), None),
        ("[3, 3]", make_clamper(3, 3), -1, 3), ("[0, 10]", first, 0, 0),
    ):
        check("individual_01", f"{label}, число {value!r}", func(value), expected)
    for low, high in ((10, 0), (False, 1), (0, 10**6 + 1)):
        check("individual_01", f"Фабрика ({low}, {high})", make_clamper(low, high), None)

    triple, negative = scale_result(3)(add), scale_result(-2)(add)
    check("individual_02", "Исходная add(2, 4)", add(2, 4), 6)
    check("individual_02", "Множитель 3, (2, b=4)", triple(2, b=4), 18)
    check("individual_02", "Множитель −2, (a=2, b=4)", negative(a=2, b=4), -12)
    check("individual_02", "Множитель 0", scale_result(0)(add)(2, 4), 0)
    check("individual_02", "Ошибка исходной функции", triple(True, 4), None)
    check("individual_02", "Неверная настройка", scale_result(float("inf")), None)
    check("individual_02", "Метаданные", (triple.__name__, triple.__doc__), (add.__name__, add.__doc__))
    check("individual_02", "Тип целочисленного результата", type(triple(2, 4)).__name__, "int")
    calls = []

    @scale_result(3)
    def observed(value):
        calls.append(value)
        return value

    check("individual_02", "Результат обёртки с журналом", observed(2), 6)
    check("individual_02", "Исходный вызов ровно один раз", calls, [2])

    source = iter([1, 5, 2, "ошибка", True, 7])
    numbered = numbered_above(source, 2)
    check("individual_03", "После создания", getgeneratorstate(numbered), "GEN_CREATED")
    check("individual_03", "Первый следующий результат", next(numbered), (1, 5))
    check("individual_03", "Состояние после yield", getgeneratorstate(numbered), "GEN_SUSPENDED")
    check("individual_03", "Остаток одноразового входа", list(numbered), [None, None, (2, 7)])
    check("individual_03", "Повторный обход", list(numbered), [])
    check("individual_03", "После исчерпания", getgeneratorstate(numbered), "GEN_CLOSED")
    check("individual_03", "Пустой вход", list(numbered_above([], 2)), [])
    check("individual_03", "Граница и повторы", list(numbered_above([-1, 0, 1, 1], 0)), [(1, 1), (2, 1)])
    check("individual_03", "Неверный порог", list(numbered_above([5], True)), [None])
    check("individual_03", "Неверный источник", list(numbered_above(None, 0)), [None])

    output_dir = LAB / "results"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "checks.json").write_text(json.dumps({
        "python": sys.version.split()[0], "cases": report,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "trace.json").write_text(json.dumps({
        "counters": counter_trace, "coroutine": exchange,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{sum(map(len, report.values()))} checks passed")


if __name__ == "__main__":
    main()
