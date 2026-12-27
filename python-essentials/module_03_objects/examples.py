"""A small class with instance state and a method."""


class Account:
    def __init__(self, owner: str, balance: int = 0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount


def main() -> None:
    account = Account("Ada", 100)
    account.deposit(25)
    print(f"{account.owner}: {account.balance}")


if __name__ == "__main__":
    main()
