def valid_number(value):
    """Check that the value is in the numeric domain of the task."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) <= 10**6


def make_clamper(low, high):
    """Return a function that clamps valid numbers to [low, high]."""
    if not valid_number(low) or not valid_number(high) or low > high:
        return None

    def clamp(value):
        """Clamp a number or return None for invalid input."""
        if not valid_number(value):
            return None
        return min(max(value, low), high)

    return clamp


def main():
    clamp = make_clamper(0, 10)
    result = [clamp(value) for value in (-2, 5, 12)]
    assert result == [0, 5, 10]
    print(result)


if __name__ == "__main__":
    main()
