# Deadlock Prediction System

Predicts whether a system is in a **safe** or **unsafe** state using the **Banker's Algorithm**, based on the Available, Allocation, Max, and Need matrices.

## What it does

- Calculates the Need matrix (`Need = Max - Allocation`)
- Finds a safe sequence of process execution, or reports that the state is unsafe
- Shows the execution step by step, so it works as a learning aid for Operating Systems
- Comes with two interfaces: a Python command-line version and a visual web interface

## How to run

**Web UI:** open `index.html` in any browser. Sample data is preloaded, so you can run it immediately.

**Command line:**

```bash
python banker.py
```

## Example

With 5 processes, 3 resource types, and Available `3 3 2`, the safe sequence is:

```text
P1 -> P3 -> P4 -> P0 -> P2
```

## How it works

1. Compute `Need = Max - Allocation` for each process.
2. Start with `Work = Available`.
3. Find a process whose Need is less than or equal to Work, let it finish, and add its Allocation back to Work.
4. Repeat. If all processes finish, the state is safe; otherwise it is unsafe.

## Tech stack

- Python (command-line version)
- JavaScript, HTML, CSS (web interface)

## Status

Working learning project for the Operating Systems deadlock-avoidance topic. No live demo link yet — open `index.html` locally to try the web version.
