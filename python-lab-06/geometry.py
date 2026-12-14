from math import isfinite, pi


def rectangle_area(width, height):
    """Return area for two positive sides."""
    return width * height


def triangle_area(base, height):
    """Return area for positive base and height."""
    return base * height / 2


def circle_area(radius):
    """Return area for a positive radius."""
    return pi * radius ** 2


def cylinder_areas(radius, height):
    """Return the lateral and total surface areas."""
    side = 2 * pi * radius * height
    return side, side + 2 * circle_area(radius)


def main():
    figures = {"rectangle": rectangle_area, "triangle": triangle_area,
               "circle": circle_area, "cylinder": cylinder_areas}
    figure = input().strip()
    if figure not in figures:
        raise SystemExit("Неизвестная фигура")
    try:
        dimensions = [float(input()) for _ in range(1 if figure == "circle" else 2)]
    except ValueError:
        raise SystemExit("Ошибка: введите числа") from None
    if any(not isfinite(size) or size <= 0 for size in dimensions):
        raise SystemExit("Ошибка: размеры должны быть конечными и положительными")
    area = figures[figure](*dimensions)
    if figure == "cylinder":
        side, full = area
        print(f"Боковая: {side:.2f}; полная: {full:.2f}")
    else:
        print(f"Площадь: {area:.2f}")


if __name__ == "__main__":
    main()
