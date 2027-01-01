#!/usr/bin/env python3
"""Quick check for Part 2 of the Procedures and Recursion in MIPS lab.

Runs your MIPS program with the command-line SPIM simulator and checks the
greatest common divisor it prints for the pairs listed in the lab.

Usage:
    python3 mipsproceduresrecursion_check.py your_program.asm

SPIM must be on your PATH (for example `sudo apt install spim`). The check
assumes your program reads a and b with syscall 5 and prints the gcd with
syscall 1, as the lab asks. It never changes your file. The check never
crashes on your output: if it cannot read an answer, it prints FAIL with what
it expected.
"""
import re
import shutil
import subprocess
import sys

CASES = [(12, 18, 6), (17, 5, 1), (0, 7, 7), (7, 0, 7), (4, 4, 4)]
BANNER = ("SPIM Version", "Copyright", "All Rights Reserved", "See the file", "Loaded:")


def last_number(output):
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    lines = [line for line in lines if not line.startswith(BANNER)]
    if not lines:
        return None
    numbers = re.findall(r"-?\d+", lines[-1])
    return int(numbers[-1]) if numbers else None


def main():
    if len(sys.argv) != 2:
        print("usage: python3 mipsproceduresrecursion_check.py your_program.asm", file=sys.stderr)
        return 2
    program = sys.argv[1]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your program in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for a, b, expected in CASES:
        try:
            run = subprocess.run(
                [spim, "-file", program],
                input=f"{a}\n{b}\n",
                capture_output=True,
                text=True,
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL  gcd({a}, {b}): the program did not finish within 10 seconds")
            failures += 1
            continue
        got = last_number(run.stdout + run.stderr)
        if got == expected:
            print(f"ok    gcd({a}, {b}): printed {got}")
        else:
            print(f"FAIL  gcd({a}, {b}): expected {expected}, got {got!r}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
