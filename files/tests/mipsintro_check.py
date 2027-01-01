#!/usr/bin/env python3
"""Quick check for the Introduction to MIPS Programming lab.

Runs your MIPS program with the command-line SPIM simulator and checks the grade
level it prints for a few inputs. The lab's formula is:

    gradeLevel = wps + 5 * spw - 12

Usage:
    python3 mipsintro_check.py your_program.s

SPIM must be on your PATH (for example `sudo apt install spim`). The check
assumes your program reads wps and spw with syscall 5 and prints the answer with
syscall 1, as the lab asks. It never changes your file. The check never
crashes on your output: if it cannot read an answer, it prints FAIL with what
it expected.
"""
import re
import shutil
import subprocess
import sys

CASES = [
    # (words per sentence, syllables per word, expected grade level)
    (10, 2, 8),   # worked example from the lab
    (12, 3, 15),
    (8, 1, 1),
]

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
        print("usage: python3 mipsintro_check.py your_program.s", file=sys.stderr)
        return 2
    program = sys.argv[1]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your program in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for wps, spw, expected in CASES:
        try:
            run = subprocess.run(
                [spim, "-file", program],
                input=f"{wps}\n{spw}\n",
                capture_output=True,
                text=True,
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL  wps={wps} spw={spw}: the program did not finish within 10 seconds")
            failures += 1
            continue
        output = run.stdout + run.stderr
        got = last_number(output)
        if got == expected:
            print(f"ok    wps={wps} spw={spw}: printed {got}")
        else:
            print(f"FAIL  wps={wps} spw={spw}: expected {expected}, got {got!r}")
            if run.returncode != 0:
                print(f"      simulator exit status {run.returncode}")
            tail = output.strip().splitlines()[-3:]
            for line in tail:
                print(f"      | {line}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
