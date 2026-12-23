"""Print small examples of Python's basic values, operators, and strings."""


def main() -> None:
    # A hash begins a comment; a hash inside a string is ordinary text.
    name = "Ada"
    language = 'Python'
    print("Hello,", name)
    print("Hash inside text: #")

    age = 30
    score = 7.5
    is_learning = True
    nickname = None
    print(f"Values: {age}, {score}, {is_learning}, {nickname}")
    print(f"Types: {type(age).__name__}, {type(score).__name__}, "
          f"{type(is_learning).__name__}, {type(nickname).__name__}")

    print(f"Arithmetic: {7 + 3}, {7 - 3}, {7 * 3}, {7 / 3:.2f}")
    print(f"Floor division and remainder: {-7 // 3}, {-7 % 3}")
    print(f"Power: {2 ** 3}")

    has_time = True
    has_coffee = False
    print(f"Logic: {has_time and has_coffee}, {has_time or has_coffee}, "
          f"{not has_coffee}")
    print(f"Comparison: {age >= 18}")

    print("Quote: \"Hello\"")
    print("Two lines:\nfirst\nsecond")
    print(f"{name} is learning {language}.")
    print("Formatted score: {:.1f}".format(score))


if __name__ == "__main__":
    main()
