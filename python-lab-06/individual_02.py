def format_all(template, *args, **kwargs):
    """Format the template once per positional item, sharing keyword fields."""
    return [template.format(item, **kwargs) for item in args]


def main():
    result = format_all("User: {name}, ID: {}", 12, 34, name="Alice")
    assert result == ["User: Alice, ID: 12", "User: Alice, ID: 34"]
    print(result)


if __name__ == "__main__":
    main()
