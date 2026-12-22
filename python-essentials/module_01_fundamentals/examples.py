"""Run with: python -m module_01_fundamentals.examples"""

import sys


def greeting(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "Python"
    print(greeting(name))


if __name__ == "__main__":
    main()
