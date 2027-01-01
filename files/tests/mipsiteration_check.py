#!/usr/bin/env python3
"""Quick check for the Implementing loops in MIPS lab.

Runs your MIPS program with the command-line SPIM simulator and checks that it
says a prime number is prime and a composite number is not prime.

Usage:
    python3 mipsiteration_check.py your_program.asm

SPIM must be on your PATH (for example `sudo apt install spim`). The check
assumes your program reads one integer with syscall 5 and prints with syscall 4,
as the lab asks. It never changes your file. The check never crashes on your
output: if it cannot read an answer, it prints FAIL with what it expected.
"""
import shutil
import subprocess
import sys

CASES = [(2, True), (3, True), (13, True), (15, False), (9, False)]
BANNER = ("SPIM Version", "Copyright", "All Rights Reserved", "See the file", "Loaded:")


def text_of(output):
    lines = [line for line in output.splitlines() if line.strip() and not line.strip().startswith(BANNER)]
    return lines[-1].lower() if lines else ""


def main():
    if len(sys.argv) != 2:
        print("usage: python3 mipsiteration_check.py your_program.asm", file=sys.stderr)
        return 2
    program = sys.argv[1]
    spim = shutil.which("spim")
    if not spim:
        print("spim was not found on PATH. Install spim, or run your program in your own simulator.", file=sys.stderr)
        return 2
    failures = 0
    for value, prime in CASES:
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
        if not prime and "not prime" in text:
            print(f"ok    input {value}: said not prime")
        elif prime and "prime" in text and "not prime" not in text:
            print(f"ok    input {value}: said prime")
        else:
            print(f"FAIL  input {value}: expected {'prime' if prime else 'not prime'}, output was {text!r}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
