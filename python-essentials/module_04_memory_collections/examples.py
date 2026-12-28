"""Show aliasing and a shallow list copy."""


def alias_and_copy(values: list[str]) -> tuple[list[str], list[str]]:
    alias = values
    copy = values.copy()
    alias.append("Python")
    return alias, copy


def mutate_nested_shallow_copy(
    values: list[list[str]],
) -> tuple[list[list[str]], list[list[str]]]:
    copy = values.copy()
    if copy:
        copy[0].append("Python")
    return values, copy


def main() -> None:
    original = ["Java"]
    alias, copy = alias_and_copy(original)
    print(f"Original: {original}")
    print(f"Alias: {alias}")
    print(f"Copy before mutation: {copy}")

    nested = [["Java"]]
    original_nested, copied_nested = mutate_nested_shallow_copy(nested)
    print(f"Original nested list: {original_nested}")
    print(f"Shallow copy after inner mutation: {copied_nested}")


if __name__ == "__main__":
    main()
