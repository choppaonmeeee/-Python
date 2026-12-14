from math import isfinite


def median(*values):
    """Return the median of finite int or float values, or None for no values."""
    if not values:
        return None
    for value in values:
        if type(value) not in (int, float):
            raise TypeError("Ожидаются int или float, кроме bool")
        if isinstance(value, float) and not isfinite(value):
            raise ValueError("Ожидаются конечные числа")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return ordered[middle - 1] / 2 + ordered[middle] / 2


def main():
    try:
        values = list(map(float, input().split()))
        result = median(*values)
    except (ValueError, OverflowError) as error:
        raise SystemExit(f"Ошибка: {error}") from None
    print("Нет данных" if result is None else f"Медиана: {result}")


if __name__ == "__main__":
    main()
