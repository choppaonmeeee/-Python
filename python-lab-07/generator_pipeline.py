def read_batches(batches):
    """Yield every reading from each batch."""
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    """Yield readings strictly above the threshold."""
    for value in values:
        if value > threshold:
            yield value


def main():
    stream = above_threshold(read_batches([[18, 22], [], [20, 25, 21]]), 20)
    first, rest = next(stream), list(stream)
    assert first == 22 and rest == [25, 21]
    print(f"Первое значение: {first}")
    print(f"Остаток: {rest}")
    print(f"Повторный обход: {list(stream)}")


if __name__ == "__main__":
    main()
