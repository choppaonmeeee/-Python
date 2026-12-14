from functools import wraps


def valid_number(value):
    """Check that the value is in the numeric domain of the task."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) <= 10**6


def add(a, b):
    """Return the sum of two valid numbers, or None."""
    if not valid_number(a) or not valid_number(b):
        return None
    return a + b


def scale_result(factor):
    """Create a decorator that scales a successful result."""
    if not valid_number(factor):
        return None

    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if result is None:
                return None
            return result * factor

        return wrapper

    return decorate


def main():
    scaled_add = scale_result(3)(add)
    result = scaled_add(2, b=4)
    assert result == 18
    print(f"Исходная сумма: {add(2, 4)}; после масштабирования: {result}")


if __name__ == "__main__":
    main()
