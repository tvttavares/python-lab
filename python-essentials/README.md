# Python Essentials

Learn Python with small runnable examples and tests. Like Java Essentials,
this lab is divided into numbered topics; unlike a Gradle multi-project build,
the numbered directories are Python packages, not separate installations.
They use only the standard library and share the interpreter you choose.
Modules 1–9 are implemented as introductions, with the later guides explaining
the examples' design choices, limitations, and practice extensions. They are
not complete coverage of their topics.

If you are new to Python, start with the
[fundamentals guide](module_01_fundamentals/README.md), then the
[syntax guide](module_02_syntax/README.md). They explain the files and code
from the beginning. You do not need to understand all nine packages at once.

## Setup

Install Python 3.10 or later from [python.org](https://www.python.org/downloads/)
or use an existing installation. These examples have been validated with
Python 3.15.3; other versions have not yet been tested in this repository.
On Windows, verify the interpreter in PowerShell:

```powershell
python --version
py --version
```

If `python` is unavailable but `py` works, use `py` in its place. A project
may eventually need a particular version for compatibility with its packages.
Select the same interpreter in your IDE when debugging.

From `python-essentials`, optionally create an isolated environment:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m unittest discover -v
```

An environment has its own interpreter entry point and installed packages.
The examples need no third-party packages, so creating one is optional. Using
its interpreter directly avoids activation and PowerShell execution-policy
changes. On macOS/Linux use `.venv/bin/python` instead. Do not commit `.venv`.

Running a script needs permission to execute the interpreter and read the
source; file and network operations also need the operating-system permissions
for those resources. Administrator access is normally unnecessary. Python
does not grant a script extra privileges. Only run code you trust.

## Why these files and folders?

Here "Module 1" means a **learning topic**. In Python terminology, however, a
**module** usually means one `.py` file, and a **package** groups modules
under an importable name. We use both meanings below:

```text
python-essentials/                 # one independent lab
    README.md                      # lab setup, module index and roadmap
    module_01_fundamentals/        # topic 1, also a Python package
        __init__.py                # package initialization and description
        README.md                  # lesson and commands
        examples.py                # Python module with runnable example
        test_examples.py           # automated tests of that example
    module_02_syntax/              # topic 2, another Python package
        __init__.py
        README.md
        examples.py
        language_basics.py         # another Python module for this topic
        test_examples.py
    ...                            # topics 3-9 follow the same basic pattern
```

`examples.py` is an ordinary filename, **not** a Python keyword or required
name. It groups a topic's runnable sample; it can be split into descriptively
named files as a topic grows. `def` inside a file defines a function; it is
unrelated to the filename. A `README.md` is a Markdown document for people,
not Python code. Tests live next to their examples for easy learning and use
the standard library's `unittest`, similar in purpose to JUnit.

### Why `__init__.py`?

Each numbered directory contains this specially named file to make it a
**regular Python package**. It may be empty; ours contain only a short package
docstring. When the package is first imported, Python executes its
`__init__.py`. Keep it lightweight: package initialization should not
unexpectedly run demos or modify data.

Python also has *namespace packages* that can work without `__init__.py`, so
the file is not universally required for imports. We deliberately use regular
packages here for explicit package boundaries and reliable `unittest` discovery
across the Python versions we intend to use. Removing the files changes package
and test-discovery behavior; it is not just deleting comments.

### How a command finds and runs an example

From `python-essentials`:

```powershell
python -m module_01_fundamentals.examples Ada
```

1. `python` starts the interpreter; `-m` asks it to find a module by name.
2. `module_01_fundamentals` names the package; `examples` names the
   `examples.py` file inside it. The dot separates import names, not folders
   in a shell path. `Ada` is an argument passed to the program.
3. Python loads the package, executing `__init__.py`, then executes the
   example module. Its `__main__` guard calls `main()`, which prints
   `Hello, Ada!`. The [Module 1 guide](module_01_fundamentals/README.md)
   follows the code line by line.

These commands assume your current working directory is `python-essentials`,
so Python can find the packages. If you see `No module named ...`, check the
directory and spelling. There are other layouts and ways to configure imports;
this is a simple choice for this lab, not a requirement for every project.

## Modules

Run these commands **from `python-essentials`**, using `python` or the virtual
environment interpreter shown above. Each guide introduces the concept,
explains the current example and its tradeoffs, and suggests practice or
follow-up topics.

| Module | Topic | Run example |
| --- | --- | --- |
| [01](module_01_fundamentals/README.md) | Interpreter, files, imports and entry points | `python -m module_01_fundamentals.examples` |
| [02](module_02_syntax/README.md) | Types, syntax and control flow | `python -m module_02_syntax.examples` |
| [03](module_03_objects/README.md) | Classes and objects | `python -m module_03_objects.examples` |
| [04](module_04_memory_collections/README.md) | References and collections | `python -m module_04_memory_collections.examples` |
| [05](module_05_date_time/README.md) | Dates, times and time zones | `python -m module_05_date_time.examples` |
| [06](module_06_enums_composition/README.md) | Enums and composition | `python -m module_06_enums_composition.examples` |
| [07](module_07_inheritance_polymorphism/README.md) | Inheritance and polymorphism | `python -m module_07_inheritance_polymorphism.examples` |
| [08](module_08_exceptions/README.md) | Exceptions | `python -m module_08_exceptions.examples` |
| [09](module_09_files/README.md) | Files and text I/O | `python -m module_09_files.examples` |

The `-m` option executes a module by its importable name. Underscores in
package names are intentional: unlike Java Lab's Gradle project names, Python
identifiers cannot contain hyphens. Module 2 also has a
[language basics example](module_02_syntax/README.md#run-the-examples).

Run all tests or one module's tests:

```powershell
python -m unittest discover -v
python -m unittest module_01_fundamentals.test_examples -v
```

By default, `unittest` discovers files named `test*.py` and methods beginning
with `test` (we use `test_...`); `-v` shows each test. A test invokes code
and checks the result; it is not the same as running the example for its
console output. See the
[test walkthrough](module_01_fundamentals/README.md#reading-a-test) to
understand an actual test.

## How Python runs

In the common CPython implementation, source is compiled to Python bytecode
and then executed by the runtime. Unlike the usual `javac`/`java` workflow,
the interpreter handles compilation when loading source; cached bytecode may
appear in `__pycache__`. A `.py` file is a module; an import runs its
top-level statements on first import in a process. An
`if __name__ == "__main__":` guard keeps an entry point from running on import.

Python is dynamically typed. Type hints support tooling and documentation but
are generally not enforced by the runtime. Python supports objects and
inheritance, but functions and modules are also natural ways to organize code.

## Learning roadmap and coverage

The table below distinguishes what exists now from useful **planned** additions.
Each existing example covers only a small part of its topic. "Coverage" here
means breadth of learning topics, not a measured test-coverage percentage.

| Topic | What is present | Useful next steps |
| --- | --- | --- |
| 01: Fundamentals | REPL, module imports, `sys.argv`, a function and an entry-point guard; tests exercise direct calls and subprocess behavior | Debugger practice, argument parsing, import search paths and virtual environments |
| 02: Syntax | Values, comments/docstrings, strings, operators, formatting, a loop and a threshold condition | Input and conversions, `while`, `range`, nested conditions and string methods |
| 03: Objects | Instance state, initialization, a method and validation before mutation | Properties, class versus instance attributes, dataclasses and special methods |
| 04: References and collections | Aliasing, identity, equality, outer-list copying and nested shallow-copy behavior | Tuples, dictionaries, sets, slicing, iteration and mutation contracts |
| 05: Date and time | Aware datetimes, fixed-offset conversion and naive-value rejection | Parsing, formatting, durations, `zoneinfo`, DST gaps/overlaps and zone data |
| 06: Enums and composition | Enum states, dataclasses, composed order lines and a derived total | Validation, defaults, shared versus owned objects, equality and lifecycle |
| 07: Inheritance and polymorphism | Abstract base class, overrides, dynamic dispatch and a typed collection | Duck typing, protocols, composition versus inheritance, `super()` and MRO |
| 08: Exceptions | Domain validation, custom `ValueError`, exception translation and chaining | `finally`, recovery boundaries, logging and exception groups |
| 09: Files | `pathlib`, UTF-8 text, overwrite behavior, `with`, temporary directories and propagated I/O errors | Line-oriented processing, append/create modes, CSV/JSON, binary data and atomic output |

### Suggested next learning path

These are roadmap topics, not implemented modules. The order builds skills
needed by later application projects:

1. **Functions and Python idioms:** parameters, return values, defaults,
   keyword-only arguments, scope, `*args`/`**kwargs`, comprehensions and
   iterable unpacking. Strengthen this foundation before growing the existing
   object examples.
2. **Collections and iteration:** dictionaries, sets, tuples, collection
   operations, iterators, generators, lazy evaluation and basic time/space
   complexity.
3. **Richer object models and typing:** properties, dataclasses, enums with
   behavior, protocols, generic type hints, composition, and when inheritance
   helps or hurts. Static type checkers can be introduced as optional tooling.
4. **Robust programs:** testing strategies, fixtures, mocks where appropriate,
   logging, configuration, command-line interfaces, and deliberate error
   boundaries.
5. **Packaging and dependencies:** importable application layouts,
   `pyproject.toml`, virtual environments, dependency pinning, build/install
   basics, and publishing considerations.
6. **Advanced language features:** decorators, context managers, generators,
   descriptors, and introspection, introduced only when a clear use case
   explains their complexity.
7. **Independent application labs:** SQLite/database access, web APIs,
   concurrency and `asyncio`, performance profiling, security, and deployment.
   Give projects their own dependencies and runtime setup rather than coupling
   them to this standard-library essentials lab.

For each addition, state the learning objective, explain why the example uses
its chosen design, show expected behavior, discuss meaningful alternatives or
limitations, and add tests for normal and boundary cases. Keep examples small
and deterministic; isolate filesystem/network/database effects and document
any dependencies or side effects.

## References

- [Python tutorial: modules and packages](https://docs.python.org/3/tutorial/modules.html)
- [Python tutorial: numbers, text and lists](https://docs.python.org/3/tutorial/introduction.html)
- [Python documentation: unittest discovery](https://docs.python.org/3/library/unittest.html#test-discovery)
- [PEP 257: docstring conventions](https://peps.python.org/pep-0257/)
