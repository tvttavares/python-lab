# 02: Syntax and control flow

This lesson introduces Python's basic writing rules, values, and operators.
Start with [Module 1](../module_01_fundamentals/README.md) if you have not
yet used the interpreter or seen a function. The examples below can be typed
at the `>>>` prompt unless otherwise noted.

## Run the examples

From `python-essentials` in PowerShell:

```powershell
python -m module_02_syntax.language_basics
python -m module_02_syntax.examples
python -m unittest module_02_syntax.test_examples -v
```

[`language_basics.py`](language_basics.py) prints values and operators. The
separate [`examples.py`](examples.py) uses a loop and a condition to label
scores. The third command runs the tests, not the interactive interpreter.
`language_basics` is just the filename without `.py`, not a special word.

The first command prints:

```text
Hello, Ada
Hash inside text: #
Values: 30, 7.5, True, None
Types: int, float, bool, NoneType
Arithmetic: 10, 4, 21, 2.33
Floor division and remainder: -3, 2
Power: 8
Logic: False, True, True
Comparison: True
Quote: "Hello"
Two lines:
first
second
Ada is learning Python.
Formatted score: 7.5
```

## Comments and docstrings

`#` is the hash character. Outside a string, it starts a comment that
continues to the end of the line:

```python
# This explains the following calculation.
total = 2 + 3  # A comment can follow code.
text = "# is part of this string, not a comment"
```

Comments help people read code; Python ignores them as program instructions.
Use them to explain intent or non-obvious behavior, not to repeat every line.

Triple quotes (`"""` or `'''`) create a string that may span multiple lines.
They are **not a separate comment syntax**. A string literal as the first
statement in a module, function, class, or method is a **docstring**, used to
document that object. By convention, docstrings use triple double quotes:

```python
def greet(name):
    """Return a greeting for the supplied name."""
    return f"Hello, {name}!"

print(greet.__doc__)  # Return a greeting for the supplied name.
```

Tools and `help(greet)` can display the docstring. A triple-quoted string
elsewhere is just a string expression or value, not automatically a
docstring. The first line in each package's `__init__.py` is a package
docstring. See [PEP 257](https://peps.python.org/pep-0257/) for conventions.

## Values, names and types

`=` binds a name to a value; it does not mean comparison. Python is
dynamically typed: the value has a type, and the same name can later refer to
a value of another type. This is different from a Java local variable with a
fixed declared type. Being dynamically typed does **not** mean that every
operation is valid: `"2" + 2` raises `TypeError`.

| Value | Type | Meaning |
| --- | --- | --- |
| `42` | `int` | Integer; Python integers can grow beyond Java `int` limits |
| `3.5` | `float` | Floating-point number; subject to rounding |
| `"hello"` | `str` | Text (a string) |
| `True`, `False` | `bool` | Boolean values; capitalization matters |
| `None` | `NoneType` | Absence of a value, roughly analogous to Java `null` |
| `[1, 2]` | `list` | Ordered, mutable collection |

Use `type(value)` to inspect a value's type and `is None` to check for
`None`. Python also provides `tuple`, `dict` and `set`; they will be explored
further in [Module 4](../module_04_memory_collections/README.md).

```pycon
>>> age = 30
>>> type(age)
<class 'int'>
>>> age = "thirty"
>>> type(age)
<class 'str'>
```

Optional type hints such as `age: int = 30` document intent and support
external checking; they do not normally enforce the type at runtime.

## Strings, quotes and escapes

Single and double quotes both create `str` values: `'Python'` and `"Python"`
are equivalent. Pick whichever makes the text easier to read:

```python
message = "It's Python"
quoted = 'She said "hello"'
escaped = "She said \"hello\""
two_lines = "first\nsecond"
backslash = "C:\\temp\\notes.txt"
```

Backslash starts an escape sequence: `\"` represents a double quote, `\\` a
backslash, `\n` a newline and `\t` a tab. For many literal Windows paths a
raw string, such as `r"C:\temp\notes.txt"`, avoids interpreting these escapes;
a raw string cannot end with an odd number of backslashes. For filesystem
operations, prefer `pathlib.Path`, introduced in Module 9. Strings are
immutable: creating changed text produces a new string.

## Printing and formatting

`print` displays values on standard output and returns `None`; it does not
return the displayed text. It normally separates arguments with spaces and
ends with a newline:

```python
print("Hello,", "Ada")           # Hello, Ada
print("A", "B", sep="-", end="!\n")  # A-B!
```

To **build** a string for use elsewhere rather than immediately display it:

```python
name = "Ada"
score = 7.5
message = f"{name} scored {score:.1f}"  # Ada scored 7.5
other = "{} scored {:.1f}".format(name, score)
```

The `f` before the quotes enables an **f-string**. Braces evaluate the
expression inside them; `:.1f` formats a number with one digit after the
decimal point. `.format(...)` is another supported formatting method. These
format the output, not the underlying numeric value. Use `{{` and `}}` for
literal braces in an f-string.

## Arithmetic operators

| Operator | Example | Result | Meaning |
| --- | --- | --- | --- |
| `+`, `-`, `*` | `7 + 3`, `7 - 3`, `7 * 3` | `10`, `4`, `21` | Addition, subtraction, multiplication |
| `/` | `7 / 2` | `3.5` | True division; integer operands produce a float |
| `//` | `7 // 2` | `3` | Floor division |
| `%` | `7 % 2` | `1` | Remainder |
| `**` | `2 ** 3` | `8` | Exponentiation |

`//` rounds toward negative infinity, not toward zero: `-7 // 3` is `-3`,
and `-7 % 3` is `2`. This differs from Java integer division for negative
operands. Division or remainder by zero raises `ZeroDivisionError`. Floating
point is approximate; for exact decimal calculations, investigate
`decimal.Decimal`. Use parentheses when they help make precedence clear.

## Comparisons and logic

`==` and `!=` test equality and inequality; `<`, `<=`, `>` and `>=` compare
order. `=` assigns a name, while `==` compares values. `is` checks object
identity, not general value equality; use `is None` for `None`.

Python writes logical operators as `and`, `or`, and `not` rather than Java's
`&&`, `||`, and `!`:

```python
has_time = True
has_coffee = False
print(has_time and has_coffee)  # False
print(has_time or has_coffee)   # True
print(not has_coffee)           # True
```

`and` and `or` short-circuit: the second expression is evaluated only if
needed. They return one of their operands, not necessarily a `bool`:
`0 or 5` evaluates to `5`. Empty strings and collections, zero, and `None`
are false in a condition; nonempty strings and collections are generally true.
`&` and `|` are different operators, not replacements for `and` and `or`.

## Indentation, conditions and loops

A colon introduces an indented block; Python uses indentation rather than
Java's braces to determine which statements belong together. Use four spaces
consistently. In [`examples.py`](examples.py):

```python
for score in scores:
    if score >= 60:
        descriptions.append(f"{score}: pass")
    else:
        descriptions.append(f"{score}: retry")
```

`for score in scores` visits each item of the list in order. `if` chooses a
branch based on the comparison; `else` handles the remaining case.
`append` adds a string to the output list. The function returns that list and
`main()` prints each item. With `[45, 60, 90]` the output is:

```text
45: retry
60: pass
90: pass
```

The tests include 59, 60 and 61 to show the threshold boundary, plus an empty
list. See [Module 1's test walkthrough](../module_01_fundamentals/README.md#reading-a-test)
if `unittest` is new to you.

## Practice and what comes next

1. Change the name and score in `language_basics.py`; predict the output.
2. Compare `7 / 3`, `7 // 3` and `-7 // 3` in the interpreter.
3. Use a string containing a quote, a backslash and a newline; print it.
4. Add scores around 60 and predict their descriptions before running.
5. Next explore `input`, conversions, `elif`, `while`, `range`, string methods
   and operator precedence. They are roadmap topics, not yet covered here.

Reference: [Python tutorial: numbers, text and lists](https://docs.python.org/3/tutorial/introduction.html).
