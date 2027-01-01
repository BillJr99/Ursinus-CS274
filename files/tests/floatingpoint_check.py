#!/usr/bin/env python3
"""Quick check for the Floating Point Bit Fields assignment.

Runs `make run` in your folder and feeds it the sign, exponent and mantissa in
binary for the values in the assignment's self-check, then compares the last
line it prints with the expected decimal value.

Usage:
    python3 floatingpoint_check.py your_folder

`make run` must build and run your program, as the assignment asks. The check
never changes your files. Print the value as a decimal, with the digits after
the point (so 1.0 prints 1.0). The check never crashes on your output: if it
cannot read an answer, it prints FAIL with what it expected.
"""
import os
import re
import shutil
import subprocess
import sys

ZERO23 = "0" * 23
CASES = [
    ("0", "01111111", ZERO23, "1.0"),
    ("1", "10000000", ZERO23, "-2.0"),
    ("0", "10000000", ZERO23, "2.0"),
    ("0", "01111111", "1" + "0" * 22, "1.5"),
]


# --- Adapter: edit these two functions if your program differs --------------

def start(folder, stdin):
    """How to start your program. Return the keyword arguments for
    subprocess.run, with the sign, exponent and mantissa on standard input. The
    default runs `make run` in `folder`; change it if your Makefile has a
    different target or your program reads the input differently."""
    return {
        "args": ["make", "run"],
        "cwd": folder,
        "input": stdin,
        "capture_output": True,
        "text": True,
        "timeout": 30,
    }


def read(output):
    """How to read the answer from your program's output. Return the last signed
    decimal number it printed. Change it if your program prints the value
    differently."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    if not lines:
        return None
    numbers = re.findall(r"-?\d+(?:\.\d+)?", lines[-1])
    return float(numbers[-1]) if numbers else None


# ---------------------------------------------------------------------------


def main():
    if len(sys.argv) != 2:
        print("usage: python3 floatingpoint_check.py your_folder", file=sys.stderr)
        return 2
    folder = sys.argv[1]
    if not shutil.which("make"):
        print("make was not found on PATH.", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(folder, "Makefile")):
        print(f"no Makefile in {folder}", file=sys.stderr)
        return 2
    failures = 0
    for sign, exponent, mantissa, expected in CASES:
        try:
            run = subprocess.run(**start(folder, f"{sign}\n{exponent}\n{mantissa}\n"))
        except subprocess.TimeoutExpired:
            print(f"FAIL  sign {sign} exponent {exponent}: make run did not finish within 30 seconds")
            failures += 1
            continue
        got = read(run.stdout)
        if run.returncode != 0:
            print(f"FAIL  sign {sign} exponent {exponent}: make run exited {run.returncode}")
            failures += 1
        elif got is not None and abs(got - float(expected)) < 1e-6:
            print(f"ok    sign {sign} exponent {exponent}: printed {got}")
        else:
            print(f"FAIL  sign {sign} exponent {exponent}: expected {expected}, got {got!r}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
