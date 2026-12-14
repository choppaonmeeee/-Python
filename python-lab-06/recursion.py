from functools import lru_cache


def factorial(number):
    """Return the factorial of a nonnegative integer."""
    if number < 0:
        raise ValueError("Ожидается неотрицательное число")
    if number == 0:
        return 1
    return number * factorial(number - 1)


def fib_plain(number):
    """Return Fibonacci number for an integer number >= 0."""
    if number < 2:
        return number
    return fib_plain(number - 1) + fib_plain(number - 2)


@lru_cache(maxsize=None)
def fib_cached(number):
    """Return the Fibonacci number and cache the result."""
    if number < 2:
        return number
    return fib_cached(number - 1) + fib_cached(number - 2)


def fib_iterative(number):
    """Return the Fibonacci number using an iterative update."""
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous


def main():
    try:
        number = int(input())
        if not 0 <= number <= 20:
            raise ValueError
    except ValueError:
        raise SystemExit("Ошибка: допустимо целое число от 0 до 20") from None
    fib_cached.cache_clear()
    print(f"Факториал: {factorial(number)}")
    print(f"Фибоначчи (рекурсия): {fib_plain(number)}")
    print(f"Фибоначчи (кеш): {fib_cached(number)}")
    print(f"Фибоначчи (цикл): {fib_iterative(number)}")


if __name__ == "__main__":
    main()
