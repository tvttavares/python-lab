# 06: Enums and composition

This example models an order with a status and line items. The goal is to
practice named states and object collaboration, not to build a full commerce
domain.

## Run and inspect

From `python-essentials`:

```powershell
python -m module_06_enums_composition.examples
python -m unittest module_06_enums_composition.test_examples -v
```

The output is:

```text
draft: 30
```

`OrderStatus` restricts the intended states to named enum members. Code uses
`OrderStatus.DRAFT`, rather than passing an arbitrary status string everywhere;
`.value` is used at the output boundary to display `"draft"`.

`@dataclass` generates common methods such as `__init__`, `__repr__`, and
value-based equality from annotated fields. The annotations document the
expected shape, but Python does not enforce them at runtime. `Order` contains
a list of `OrderLine` objects and asks each line for its quantity and price to
calculate a total. That is a basic composition relationship: the order uses
other objects rather than inheriting their behavior.

`sum(line.quantity * line.unit_price for line in self.lines)` is a generator
expression. It computes one line total at a time and supplies those values to
`sum`, without first building a second list. An empty generator sums to zero,
which is why an empty order has a useful, well-defined total.

## Why the example stays small

- The dataclasses keep the focus on collaboration rather than repetitive
  initialization boilerplate.
- The order total is derived from its lines instead of stored separately.
  Storing both the lines and a mutable total would create a consistency bug
  whenever a line changes.
- The model does not claim that the order exclusively owns its list. Python
  references can be shared; composition in a diagram does not enforce object
  lifecycle or ownership.
- Prices are integers for a simple demonstration. Production currency
  arithmetic needs an explicit currency/rounding policy and usually
  `decimal.Decimal`, not binary floats.

## Tests as executable explanations

One test uses two lines to prove each quantity-price product contributes to
the total. Another checks the empty-order identity value. The tests focus on
observable behavior rather than asserting dataclass-generated implementation
details.

## Practice

1. Add a third line and calculate its contribution before running the test.
2. Add a `CANCELED` state and decide which layer should validate allowed
   status transitions.
3. Try changing a field to a value of the wrong type. Observe that a type hint
   is not runtime validation.
4. Mutate the line list after constructing an order. Decide whether the model
   should copy the list or document that it is shared.
5. Add validation for positive quantities and non-negative prices, then test
   both invalid boundaries.

Enum attributes/methods, factories, immutable line items, ownership policy,
and decimal prices are useful follow-ups.
