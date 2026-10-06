"""Deadlock Prediction System - Banker's Algorithm (command line version).

Need = Max - Allocation
A state is SAFE if all processes can finish in some order using
Available resources plus whatever finished processes release.
"""


def calculate_need(max_m, alloc):
    return [[m - a for m, a in zip(mr, ar)] for mr, ar in zip(max_m, alloc)]


def is_safe(available, alloc, need):
    """Return (safe, sequence, steps)."""
    n = len(alloc)
    work = available[:]
    finished = [False] * n
    sequence, steps = [], []

    while len(sequence) < n:
        found = False
        for i in range(n):
            if not finished[i] and all(need[i][j] <= work[j] for j in range(len(work))):
                steps.append(f"P{i}: need {need[i]} <= work {work}; runs, then releases {alloc[i]}")
                work = [w + a for w, a in zip(work, alloc[i])]
                finished[i] = True
                sequence.append(i)
                found = True
        if not found:
            break  # nobody can proceed -> unsafe

    return len(sequence) == n, sequence, steps


def read_matrix(name, rows, cols):
    print(f"Enter {name} ({rows} rows, {cols} numbers each):")
    return [list(map(int, input(f"  P{i}: ").split()))[:cols] for i in range(rows)]


def main():
    n = int(input("Number of processes: "))
    m = int(input("Number of resource types: "))
    alloc = read_matrix("Allocation", n, m)
    max_m = read_matrix("Max", n, m)
    available = list(map(int, input(f"Available ({m} numbers): ").split()))

    need = calculate_need(max_m, alloc)
    print("\nNeed matrix:")
    for i, row in enumerate(need):
        print(f"  P{i}: {row}")

    safe, seq, steps = is_safe(available, alloc, need)
    print()
    for s in steps:
        print(" -", s)
    if safe:
        print("\nSAFE state. Safe sequence:", " -> ".join(f"P{i}" for i in seq))
    else:
        print("\nUNSAFE state. Deadlock is possible.")


if __name__ == "__main__":
    main()
