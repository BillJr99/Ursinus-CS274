#!/usr/bin/env python3
"""Quick check for the Implementing if Statements in MIPS lab.

Runs your MIPS program with the command-line SPIM simulator and checks that it
prints the month name for each number from 1 to 12, and prints no month name for
an out-of-range number.

Usage:
    python3 mipsconditionals_check.py your_program.asm

SPIM must be on your PATH (for example `sudo apt install spim`). The check
assumes your program reads one integer with syscall 5 and prints with syscall 4,
as the lab asks. It never changes your file. The check never crashes on your
output: if it cannot read an answer, it prints FAIL with what it expected.
"""
import shutil
import subprocess
import sys

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
CASES = [("valid", n, MONTHS[n - 1]) for n in range(1, 13)] + [("out of range", 0, None), ("out of range", 13, None)]

BANNER = ("SPIM Version", "Copyright", "All Rights Reserved", "See the file", "Loaded:")


def text_of(output):
    lines = [line for line in output.splitlines() if line.strip() and not line.strip().startswith(BANNER)]
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print("usage: python3 mipsconditionals_check.py your_program.asm", file=sys.stderr)
        return 2
    program = sys.argv[1]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your program in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for kind, value, month in CASES:
        try:
            run = subprocess.run(
                [spim, "-file", program],
                input=f"{value}\n",
                capture_output=True,
                text=True,
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL  input {value}: the program did not finish within 10 seconds")
            failures += 1
            continue
        text = text_of(run.stdout + run.stderr)
        found = [name for name in MONTHS if name in text]
        if month is not None:
            if found == [month]:
                print(f"ok    input {value}: printed {month}")
            else:
                print(f"FAIL  input {value}: expected only {month}, found {found}")
                failures += 1
        elif not found:
            print(f"ok    input {value}: printed no month name")
        else:
            print(f"FAIL  input {value}: out of range, but printed {found}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
