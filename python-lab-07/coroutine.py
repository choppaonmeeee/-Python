class ResetStats(Exception):
    """Signal a reset without ending the session."""


def running_stats(events):
    """Yield (count, total) and return the final state on send(None)."""
    count, total = 0, 0
    try:
        while True:
            try:
                value = yield count, total
            except ResetStats:
                count, total = 0, 0
                continue
            if value is None:
                return count, total
            count += 1
            total += value
    finally:
        events.append("сеанс завершён")


def main():
    events = []
    stream = running_stats(events)
    print(next(stream))
    print(stream.send(5))
    print(stream.send(-2))
    print(stream.throw(ResetStats()))
    print(stream.send(7))
    try:
        stream.send(None)
    except StopIteration as result:
        print(f"Итог: {result.value}")
        assert result.value == (1, 7)
    else:
        raise AssertionError("Сеанс должен завершиться")

    second = running_stats(events)
    next(second)
    second.send(100)
    second.close()
    assert next(second, None) is None
    assert events == ["сеанс завершён", "сеанс завершён"]
    print(events)


if __name__ == "__main__":
    main()
