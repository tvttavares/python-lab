# 01: Fundamentals and environment

This lesson starts with a Python file and follows it from the command line to
the result. The [lab setup](../README.md#setup) explains installation,
permissions, and optional virtual environments.

## A first Python statement

In PowerShell, run `python` to start the interactive interpreter. At the `>>>`
prompt, type the line after the prompt and press Enter:

```pycon
>>> print("Hello, Python!")
Hello, Python!
```

`print` is a built-in function: `()` calls it, and the quoted text is the
argument to display. The `>>>` is the interpreter's prompt, not code to type.
Exit with `exit()` or, on Windows, Ctrl+Z followed by Enter. Alternatively,
save that line in a `.py` file and run `python filename.py`. Unlike Java, a
simple Python program does not need a class or a separately written `main`.

Python source is compiled to Python bytecode by CPython and executed by its
runtime. Usually you invoke just `python`: there is no separate `javac`-style
command in the normal workflow. Python may create a `__pycache__` directory
for imported modules; it is generated and should not be committed.

## What is in this folder?

- [`__init__.py`](__init__.py) makes this directory a regular package and
  contains a short package docstring. It does **not** call the example.
- [`examples.py`](examples.py) is a normal Python module containing the
  greeting and the code to run it. `examples.py` is a chosen name, not a
  reserved word.
- [`test_examples.py`](test_examples.py) contains automated checks.
- This `README.md` is the guide you are reading.

The [lab guide](../README.md#why-these-files-and-folders) explains why there
is an `__init__.py` in each numbered folder, including the namespace-package
alternative. A Python *module* is a file; our numbered learning "module" is
a package containing one or more such files.

## Run the example

In PowerShell, first change your working directory to `python-essentials`.
Then run:

```powershell
python -m module_01_fundamentals.examples
python -m module_01_fundamentals.examples Ada
```

The first prints `Hello, Python!`; the second prints `Hello, Ada!`. The `-m`
option takes the dotted import name, without `.py`. `Ada` is an argument to
the program, not part of the module name. For this simple file you can also
run `python .\module_01_fundamentals\examples.py Ada`; direct-file execution
and `-m` set up the import path differently, so use the documented `-m`
form for lab examples.

## Read `examples.py`

The file begins with:

```python
"""Run with: python -m module_01_fundamentals.examples"""

import sys
```

The first line is a **module docstring**: a string in a special position that
describes the module. `import sys` gives this file access to `sys`, a module
in Python's standard library. The [syntax guide](../module_02_syntax/README.md)
explains docstrings and `#` comments in more detail.

Next comes a function definition:

```python
def greeting(name: str) -> str:
    return f"Hello, {name}!"
```

- `def` is a Python keyword meaning **define a function**. `greeting` is its
  chosen name; parentheses contain its parameter, `name`. Defining a function
  makes it available but does not execute its body.
- `: str` and `-> str` are optional **type hints**: they describe the expected
  argument and result to a reader or type checker. Python generally does not
  enforce these hints at runtime. `-> str` is not the function body.
- The colon at the end begins an indented block. Four spaces are conventional.
  Everything indented beneath this header belongs to the function body.
- `f"Hello, {name}!"` is an f-string: it inserts the value of `name` in the
  string. `return` sends that string back to the caller; it does not print it.

The next function decides what name to use and prints the returned greeting:

```python
def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "Python"
    print(greeting(name))
```

`main` is an ordinary function name chosen by convention, not a Java-style
required method. `-> None` is a type hint indicating it returns no useful
value; a function without an explicit `return` returns `None`.

`sys.argv` is a list of command-line strings. The first item, index `0`,
identifies the invocation; `sys.argv[1]` is the first user argument if one
exists. `len(sys.argv) > 1` checks that it exists. The expression chooses
that argument when true and `"Python"` otherwise, avoiding an index error
when no name is supplied. Finally `greeting(name)` **calls** the function,
and `print(...)` displays the returned string.

### Why the `__main__` guard?

At the bottom:

```python
if __name__ == "__main__":
    main()
```

`__name__` is a special variable supplied by Python; `==` compares values.
When this file is executed as the entry point, its name is `"__main__"`, so
the condition is true and it calls `main()`. If another file imports it, the
name is `module_01_fundamentals.examples`, so the guard is false. Import still
executes the module's top-level statements, including the `def` statements
that create functions; it just does not call `main()` through this guard.

Try importing and calling the function yourself. From `python-essentials`,
start `python` and enter:

```pycon
>>> from module_01_fundamentals.examples import greeting
>>> greeting("Ada")
'Hello, Ada!'
>>> print(greeting("Ada"))
Hello, Ada!
```

The first call displays the returned value's representation because the
interpreter is interactive; it does not mean `greeting` printed it. In a
script, use `print` when you want to display the value.

## Reading a test

Run the tests from `python-essentials`:

```powershell
python -m unittest module_01_fundamentals.test_examples -v
```

`unittest` comes with Python and plays a role similar to JUnit. The test file
imports `greeting`, then defines a class derived from `unittest.TestCase`.
The runner calls methods beginning with `test_`. For example:

```python
def test_greeting(self):
    self.assertEqual(greeting("Ada"), "Hello, Ada!")
```

`self` is the test instance, and `assertEqual` compares the actual result with
the expected string. A mismatch fails the test. The other tests start separate
Python processes to check the command-line argument and confirm that import
does not print the greeting. See [Module 3](../module_03_objects/README.md)
for more about classes and `self`.

## Practice

1. Run both commands and change `Ada` to another name.
2. Predict the result of `greeting("Grace")`, then try it in the interpreter.
3. Read the guard again: why can the tests import `greeting` without printing?
4. Put a breakpoint in `greeting` and step through a run in your IDE.
