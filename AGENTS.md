# Agent guidance

## Repository map

- `python-essentials/` contains numbered Python learning packages. Its README
  lists the modules, commands, prerequisites, and planned topics.
- The root README describes independent labs. A roadmap topic is not necessarily
  implemented; inspect the source and module README before making claims.
- Keep other future labs independent, including their dependencies and data.

## Conventions

- Keep documentation, examples, and identifiers in English.
- Teach Python idioms and explain meaningful differences from Java; do not
  impose Java structure where Python offers a simpler approach.
- Keep examples small, deterministic, import-safe, and runnable. Put executable
  behavior behind a `main()` guard when the module is also imported by tests.
- Explain the learning objective, why the example uses its chosen design,
  expected behavior, relevant alternatives/limitations, and safe practice
  extensions in the module README. Keep README commands aligned with code.
- Add focused tests for normal behavior and meaningful boundaries. Tests should
  make the concept observable, not just repeat implementation details. Use
  `unittest` and the standard library unless a dependency is justified by the
  learning goal.
- Keep filesystem examples isolated with temporary paths; avoid network,
  database, or user-data side effects unless the lab documents and isolates
  them.
- Validate changes using the narrowest applicable documented command. Report
  checks not run and update documentation when behavior or setup changes.
- Do not commit credentials, local environments, generated files, or secrets.
  Do not alter user data.
