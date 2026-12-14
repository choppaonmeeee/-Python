def is_integer(value):
    """Accept an integer but exclude bool."""
    return isinstance(value, int) and not isinstance(value, bool)


def numbered_above(values, limit):
    """Yield numbered integers strictly above limit; yield None for bad data."""
    if not is_integer(limit):
        yield None
        return
    try:
        source = iter(values)
    except TypeError:
        yield None
        return

    number = 0
    while True:
        try:
            value = next(source)
        except StopIteration:
            return
        if not is_integer(value):
            yield None
        elif value > limit:
            number += 1
            yield number, value


def main():
    result = list(numbered_above(iter([1, 5, 2, 7]), 2))
    assert result == [(1, 5), (2, 7)]
    print(result)


if __name__ == "__main__":
    main()
