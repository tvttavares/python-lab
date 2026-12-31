"""Model an order with an enum and composed line items."""

from dataclasses import dataclass
from enum import Enum


class OrderStatus(Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"


@dataclass
class OrderLine:
    description: str
    quantity: int
    unit_price: int


@dataclass
class Order:
    status: OrderStatus
    lines: list[OrderLine]

    def total(self) -> int:
        return sum(line.quantity * line.unit_price for line in self.lines)


def main() -> None:
    order = Order(OrderStatus.DRAFT, [OrderLine("Book", 2, 15)])
    print(f"{order.status.value}: {order.total()}")


if __name__ == "__main__":
    main()
