# Contributing

Python Lab contains independent learning projects. Start with the target lab's
README and follow its existing examples and test conventions.

1. Keep changes focused, with English names and explanations. Teach Python
   idioms rather than translating Java structure mechanically.
2. For a lesson, state the learning objective and explain why the example uses
   its design. Describe expected behavior, important tradeoffs/limitations,
   and safe exercises in the module README.
3. Keep examples deterministic and safe to run. Avoid work at import time;
   use a `main()` guard for runnable modules. Isolate file exercises in
   temporary directories and clearly identify destructive or persistent
   side effects.
4. Add focused `unittest` cases for normal behavior and meaningful edge
   conditions. Prefer tests that make the concept observable over assertions
   coupled to internal implementation details.
5. Document run/test commands, prerequisites, dependencies, and side effects.
   Keep the root and lab READMEs consistent with what actually exists; label
   roadmap ideas as planned, not implemented.
6. Run the smallest relevant tests, then review the diff for unrelated changes,
   secrets, local environments, and generated files.

For Python Essentials, from `python-essentials` run:

```powershell
python -m unittest discover -v
```

See its [setup guide](python-essentials/README.md#setup) for supported/tested
Python versions, optional virtual environments, and commands for an individual
module. The current essentials examples use only the standard library; add a
third-party dependency only when it serves a clear learning objective, and
document how to install and use it. Use temporary, isolated files for file
exercises. Never commit credentials or real user data.
