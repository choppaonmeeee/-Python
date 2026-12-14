def to_tuple(data):
    """Convert nested lists to tuples without changing their source."""
    if isinstance(data, (list, tuple)):
        return tuple(to_tuple(item) for item in data)
    if isinstance(data, dict):
        return {key: to_tuple(value) for key, value in data.items()}
    return data


def main():
    source = [1, [2, [3, 4]]]
    result = to_tuple(source)
    assert result == (1, (2, (3, 4))) and source == [1, [2, [3, 4]]]
    print(result)


if __name__ == "__main__":
    main()
