# Python AI/ML Learning Exercises

This repository contains standalone Python scripts for practicing fundamentals
such as variables, conditionals, loops, and user input. Run one script at a
time; most examples prompt for input in the terminal.

## Requirements

- Python 3.10 or newer (`Match_Case.py` uses `match`/`case` syntax).
- No third-party packages are required.

## Running an example

From the repository root, run a script with Python, for example:

```shell
python Average.py
python Match_Case.py
```

On Windows, use `py -3.10 Average.py` if the `python` command is not
configured. Replace `3.10` with the version number of a newer installed
interpreter if needed.

`Nesting.py` is a conditional-logic exercise with hard-coded demo values. It is
for classroom practice only and is not an authentication example.

## Tests

The CLI smoke tests use only Python's standard library. Run them from the
repository root:

```shell
python -m unittest discover -s tests -v
```
