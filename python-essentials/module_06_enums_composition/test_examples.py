import unittest

from module_06_enums_composition.examples import Order, OrderLine, OrderStatus


class OrderTests(unittest.TestCase):
    def test_total_uses_each_composed_line(self):
        order = Order(OrderStatus.DRAFT, [
            OrderLine("Book", 2, 15),
            OrderLine("Pen", 3, 2),
        ])
        # The total is derived from the objects held by the order.
        self.assertEqual(order.total(), 36)

    def test_empty_order_total(self):
        self.assertEqual(Order(OrderStatus.DRAFT, []).total(), 0)
