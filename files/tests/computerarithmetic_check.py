#!/usr/bin/env python3
"""Quick check for the Computer Arithmetic lab.

Runs your multiplier and divider with the command-line SPIM simulator and checks
the products and the quotient/remainder pairs from the lab's self-check.

Usage:
    python3 computerarithmetic_check.py multiplier.asm divider.asm

The multiplier reads two integers and prints the product as its last number. The
divider reads two integers and prints the quotient and the remainder as its last
two numbers, quotient first, separated by a space. SPIM must be on your PATH (for
example `sudo apt install spim`). The check never changes your files. The check
never crashes on your output: if it cannot read an answer, it prints FAIL with
what it expected.
"""
import re
import shutil
import subprocess
import sys

PRODUCTS = [(6, 7, 42), (0, 9, 0), (1, 1, 1), (15, 15, 225)]
DIVIDES = [(17, 5, 3, 2), (5, 17, 0, 5), (0, 9, 0, 0), (1, 1, 1, 0)]
BANNER = ("SPIM Version", "Copyright", "All Rights Reserved", "See the file", "Loaded:")


# --- Adapter: edit these two functions if your program differs --------------

def start(program, a, b):
    """How to start your program. Return the keyword arguments for
    subprocess.run, with the two input integers on standard input. The default
    runs SPIM on `program`; change it if you use MARS or another simulator."""
    return {
        "args": ["spim", "-file", program],
        "input": f"{a}\n{b}\n",
        "capture_output": True,
        "text": True,
        "timeout": 20,
    }


def read(output):
    """How to read the answer from your program's output. Return the numbers it
    printed. The default reads the last line and skips the SPIM banner; change
    it if your program prints the answer differently."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    lines = [line for line in lines if not line.startswith(BANNER)]
    if not lines:
        return []
    return [int(x) for x in re.findall(r"-?\d+", lines[-1])]


# ---------------------------------------------------------------------------


def run(program, a, b):
    done = subprocess.run(**start(program, a, b))
    return read(done.stdout + done.stderr), done.returncode


def main():
    if len(sys.argv) != 3:
        print("usage: python3 computerarithmetic_check.py multiplier.asm divider.asm", file=sys.stderr)
        return 2
    multiplier, divider = sys.argv[1], sys.argv[2]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your programs in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for a, b, expected in PRODUCTS:
        try:
            got, rc = run(multiplier, a, b)
        except subprocess.TimeoutExpired:
            print(f"FAIL  {a} x {b}: the program did not finish within 20 seconds")
            failures += 1
            continue
        if got and got[-1] == expected:
            print(f"ok    {a} x {b}: printed {got[-1]}")
        else:
            print(f"FAIL  {a} x {b}: expected {expected}, got {got!r}")
            failures += 1
    for a, b, quotient, remainder in DIVIDES:
        try:
            got, rc = run(divider, a, b)
        except subprocess.TimeoutExpired:
            print(f"FAIL  {a} / {b}: the program did not finish within 20 seconds")
            failures += 1
            continue
        if len(got) >= 2 and got[-2] == quotient and got[-1] == remainder:
            print(f"ok    {a} / {b}: printed quotient {got[-2]}, remainder {got[-1]}")
        else:
            print(f"FAIL  {a} / {b}: expected quotient {quotient} remainder {remainder}, got {got!r}")
            failures += 1
    total = len(PRODUCTS) + len(DIVIDES)
    if failures:
        print(f"{failures} of {total} cases failed")
        return 1
    print(f"all {total} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
