def even_numbers(data):
    """Return the even values, preserving their order and repetitions."""
    return list(filter(lambda number: number % 2 == 0, data))


def even_numbers_loop(data):
    """Check the filter with an explicit loop."""
    selected = []
    for number in data:
        if number % 2 == 0:
            selected.append(number)
    return selected


def main():
    for data in ([-3, -2, 0, 5, 6], [], [4], [2, 2, 3, 2], [-10**6, -1, 10**6]):
        original = data.copy()
        result = even_numbers(data)
        matches = result == even_numbers_loop(data) and data == original
        assert matches
        print(f"Исходные данные: {data}; результат: {result}; совпало: {matches}")


if __name__ == "__main__":
    main()
