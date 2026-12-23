"""Demonstrate variables, iteration and conditionals."""


def describe_scores(scores: list[int]) -> list[str]:
    descriptions = []
    for score in scores:
        if score >= 60:
            descriptions.append(f"{score}: pass")
        else:
            descriptions.append(f"{score}: retry")
    return descriptions


def main() -> None:
    scores = [45, 60, 90]
    for description in describe_scores(scores):
        print(description)


if __name__ == "__main__":
    main()
