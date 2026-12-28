# 04: References and collections

This lesson is about names, object identity, mutability, and copying. These
ideas explain many collection bugs: assigning a list to another name does not
make an independent list.

## Run and inspect

From `python-essentials`:

```powershell
python -m module_04_memory_collections.examples
python -m unittest module_04_memory_collections.test_examples -v
```

The first example starts with one list. `alias = values` creates another name
for the **same object**. Appending through `alias` therefore changes what
`values` refers to. `values.copy()` creates a new outer list, so its contents
do not gain the appended string.

The second example copies a list that itself contains a list. A shallow copy
duplicates only the outer container; both outer lists still point to the same
inner list. Appending to that inner list appears through both paths. This is
why the test checks both `copy is not original` and `copy[0] is original[0]`.

| Expression | Question it answers |
| --- | --- |
| `left is right` | Are these names bound to the exact same object? |
| `left == right` | Do these objects compare as equal values? |
| `values.copy()` | Is the outer list new? Yes; nested objects are not recursively copied. |

## Why this matters for function arguments

Python evaluates arguments and binds the resulting objects to local parameter
names. A function that mutates a list changes that shared object, so the caller
can observe the mutation. Rebinding the local parameter to a different list
does not rebind the caller's variable. This is often described as
call-by-sharing or object-reference passing; it is not pass-by-reference in
the sense that a function can replace the caller's name.

This resembles Java's pass-by-value rule: a reference value is copied into the
parameter, and both references can point to the same mutable object. Python
does not declare names as primitive or reference variables, and its object
model applies to integers and strings too; their immutability makes mutation
less visible.

`copy.deepcopy` can recursively copy nested objects, but deep copying is not a
universal fix. Objects may intentionally share resources, contain cycles, or
hold external handles. Prefer a clear ownership/copying contract; copy only
when the caller needs independent state.

## Tests as executable explanations

The tests assert object identity and list values separately. That distinction
is deliberate: equal values do not prove that two references point to
different objects, and a changed value alone does not reveal which references
share the mutated collection. The nested-copy test makes shallow-copy
behavior observable instead of leaving it as a definition to memorize.

## Practice

1. Predict each printed list before running the example.
2. Replace a string item with a nested list and compare the outer and inner
   identities before and after `.copy()`.
3. Write a function that rebinds its parameter to a new list. Check whether
   the caller's variable changes.
4. Extend the examples with a tuple, dictionary, and set. Which are mutable,
   and what does that imply for aliases?

Tuples, dictionaries, sets, slicing, iteration, nested mutation, and garbage
collection are planned extensions. Garbage-collector timing is an
implementation detail; do not make a learning exercise depend on it.
