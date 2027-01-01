#!/usr/bin/env python3
"""Quick check for the MIPS Programming assignment.

Runs your MIPS program with the command-line SPIM simulator and checks x to the
power y for the pairs in the assignment's self-check.

Usage:
    python3 mipsprogramming_check.py your_program.asm

SPIM must be on your PATH (for example `sudo apt install spim`). The check
assumes your program reads x and y with syscall 5 and prints the result with
syscall 1. It never changes your file. The check never crashes on your
output: if it cannot read an answer, it prints FAIL with what it expected.
"""
import re
import shutil
import subprocess
import sys

CASES = [(2, 3, 8), (5, 1, 5), (7, 0, 1)]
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
        print("usage: python3 mipsprogramming_check.py your_program.asm", file=sys.stderr)
        return 2
    program = sys.argv[1]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your program in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for x, y, expected in CASES:
        try:
            run = subprocess.run(
                [spim, "-file", program],
                input=f"{x}\n{y}\n",
                capture_output=True,
                text=True,
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL  {x}^{y}: the program did not finish within 10 seconds")
            failures += 1
            continue
        got = last_number(run.stdout + run.stderr)
        if got == expected:
            print(f"ok    {x}^{y}: printed {got}")
        else:
            print(f"FAIL  {x}^{y}: expected {expected}, got {got!r}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
