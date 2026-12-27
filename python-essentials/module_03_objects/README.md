# 03: Classes and objects

This lesson introduces a class as a way to group related state and behavior.
It is intentionally a small `Account`, not a realistic banking system: the
focus is object construction, instance state, method calls, and a simple
invariant.

## Run and inspect

From `python-essentials`:

```powershell
python -m module_03_objects.examples
python -m unittest module_03_objects.test_examples -v
```

The example prints:

```text
Ada: 125
```

Read [`examples.py`](examples.py) alongside the output. `Account("Ada", 100)`
calls `__init__`, which assigns `owner` and `balance` on that particular
instance. `balance=0` is a default argument, so `Account("Ada")` creates a
zero-balance account. The values live on the object, not in shared class
attributes.

`self` is the explicit first parameter for an instance method. When you write
`account.deposit(25)`, Python binds `account` to `self` automatically. The
method checks the amount before changing the balance, then uses `+=` to update
that instance. Checking first matters: invalid input must not partially change
state.

## Why these design choices?

- **A class instead of unrelated variables:** owner and balance belong
  together, and `deposit` operates on the same state. Compare this with a
  function that would need separate owner and balance arguments.
- **A method instead of a free function:** the operation is expressed as
  `account.deposit(...)`, and the account is the object being changed.
- **A default value:** the account can be created without spelling out its
  initial zero. This default is immutable (`int`), avoiding the shared mutable
  default-argument pitfall.
- **A guard clause:** reject zero and negative deposits before mutation. The
  method raises `ValueError`, leaving error handling to its caller.
- **Public attributes for now:** Python does not enforce Java-style `private`.
  A leading underscore signals an implementation detail by convention.
  Properties can add validation later without exposing callers to storage
  changes.

The integer balance keeps arithmetic exact for this exercise but is not a
production money model. Real financial code needs currency rules and usually
`decimal.Decimal`; it also needs a policy for withdrawals, persistence, and
concurrent updates.

## Tests as executable explanations

`test_deposit_changes_only_that_instance` creates two accounts with the same
starting balance, deposits into one, then checks both. It proves that instance
state is separate rather than shared through the class. The invalid-deposit
test checks both zero and a negative amount and verifies the balance remains
unchanged after each rejected call.

## Practice

1. Predict the balances after constructing two accounts and depositing into
   only one; then run the test.
2. Add a `withdraw` method. Decide whether withdrawing the entire balance is
   allowed, and test the boundary and rejected cases.
3. Try assigning to `account.balance` directly. What does that tell you about
   public attributes? Consider how a property could enforce an invariant.
4. Compare Python's explicit `self` and conventional underscore privacy with
   Java's `this` and access modifiers.

Properties, class attributes, dataclasses, and richer invariants are useful
next steps. Introduce them after the basic instance model is clear.
