#!/usr/bin/env python3
"""Quick check for the Floating Point Bit Fields assignment.

Runs `make run` in your folder and feeds it the sign, exponent and mantissa in
binary for the values in the assignment's self-check, then compares the last
line it prints with the expected decimal value.

Usage:
    python3 floatingpoint_check.py your_folder

`make run` must build and run your program, as the assignment asks. The check
never changes your files. Print the value as a decimal, with the digits after
the point (so 1.0 prints 1.0).
"""
import os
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


def last_line(output):
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    return lines[-1] if lines else None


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
            run = subprocess.run(
                ["make", "run"],
                input=f"{sign}\n{exponent}\n{mantissa}\n",
                capture_output=True,
                text=True,
                cwd=folder,
                timeout=30,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL  sign {sign} exponent {exponent}: make run did not finish within 30 seconds")
            failures += 1
            continue
        got = last_line(run.stdout)
        if run.returncode != 0:
            print(f"FAIL  sign {sign} exponent {exponent}: make run exited {run.returncode}")
            failures += 1
        elif got is not None and expected in got:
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
