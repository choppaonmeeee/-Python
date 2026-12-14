from string import ascii_lowercase


def calculate(a, b, c, d):
    universe = set(ascii_lowercase)
    return (a & b) | c, (a - d) | ((universe - c) - (universe - b))


if __name__ == "__main__":
    x, y = calculate(set("bcho"), set("dfgovy"), set("dejk"), set("abfg"))
    print("X: " + ", ".join(sorted(x)))
    print("Y: " + ", ".join(sorted(y)))
