# Deadlock Prediction System

Predicts whether a system is in a **safe** or **unsafe** state using the **Banker's Algorithm**, using the Available, Allocation, Max and Need matrices.

## Features
- Calculates the Need matrix (`Need = Max - Allocation`)
- Finds a safe sequence of process execution, or reports an unsafe state
- Shows step-by-step execution, so it works as a learning aid for Operating Systems
- Two interfaces: a command-line version (Python) and a visual web interface (HTML/JS)

## Run
**Web UI:** open `index.html` in any browser. Sample data is preloaded.

**Command line:**
```bash
python banker.py
```

## Example (5 processes, 3 resource types)
Available `3 3 2` gives the safe sequence `P1 -> P3 -> P4 -> P0 -> P2`.

## How it works
1. Compute `Need = Max - Allocation` for each process.
2. Start with `Work = Available`.
3. Find a process whose Need <= Work, let it finish, and add its Allocation to Work.
4. Repeat. If all processes finish the state is safe, otherwise it is unsafe.

## Tech
Python, JavaScript, HTML/CSS
