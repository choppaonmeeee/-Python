def make_counter(start=0, step=1):
    """Return a counter with independent state."""
    current = start

    def advance():
        nonlocal current
        current += step
        return current

    return advance


def main():
    first = make_counter(0, 2)
    second = make_counter(10, -1)
    results = [first(), second(), first(), second(), first()]
    assert results == [2, 9, 4, 8, 6]
    print(results)


if __name__ == "__main__":
    main()
