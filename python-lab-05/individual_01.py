from string import ascii_lowercase


def calculate(a, b, c, d):
    universe = set(ascii_lowercase)
    if not all(values <= universe for values in (a, b, c, d)):
        raise ValueError("Исходные множества должны входить в U")
    x = (a | b) & d
    y = ((universe - a) & d) | (c - b)
    return x, y


if __name__ == "__main__":
    x, y = calculate(set("bknoq"), set("abku"), set("op"), set("amnyz"))
    print("X: " + (", ".join(sorted(x)) or "∅"))
    print("Y: " + (", ".join(sorted(y)) or "∅"))
