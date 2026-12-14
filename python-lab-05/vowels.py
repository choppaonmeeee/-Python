if __name__ == "__main__":
    vowels = set("аеёиоуыэюя")
    found = [char for char in input().casefold() if char in vowels]
    print(f"Количество: {len(found)}")
    print(f"Различные: {sorted(set(found))}")
