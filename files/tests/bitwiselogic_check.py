#!/usr/bin/env python3
"""Quick check for the Bitwise Logical Operators lab.

Compiles your C program and runs it on the two worked examples from the lab, then
checks the network and host addresses it prints.

Usage:
    python3 bitwiselogic_check.py your_program.c

The program reads two integers `a b` on the first line (for tasks 1 to 3), then an
address and a netmask on the second line as `o1.o2.o3.o4 n`, as the lab describes.
A C compiler (`cc` or `gcc`) must be on your PATH. The check never changes your
file.
"""
import os
import shutil
import subprocess
import sys
import tempfile

CASES = [
    ("5 6\n192.168.1.12 24\n", ["192.168.1.0", "12"]),
    ("5 6\n172.16.44.9 20\n", ["172.16.32.0", "3081"]),
]


def main():
    if len(sys.argv) != 2:
        print("usage: python3 bitwiselogic_check.py your_program.c", file=sys.stderr)
        return 2
    source = os.path.abspath(sys.argv[1])
    cc = shutil.which("cc") or shutil.which("gcc")
    if not cc:
        print("no C compiler (cc or gcc) was found on PATH.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as work:
        binary = os.path.join(work, "program")
        build = subprocess.run([cc, "-O2", source, "-o", binary], capture_output=True, text=True)
        if build.returncode != 0:
            print("your program did not compile:")
            print(build.stderr.strip())
            return 1
        failures = 0
        for stdin, expected in CASES:
            run = subprocess.run([binary], input=stdin, capture_output=True, text=True, timeout=10)
            out = run.stdout
            missing = [value for value in expected if value not in out]
            if run.returncode != 0 or missing:
                print(f"FAIL  {stdin.splitlines()[-1]}: expected {expected}, missing {missing}")
                print("      output was:")
                for line in out.strip().splitlines()[-6:]:
                    print(f"      | {line}")
                failures += 1
            else:
                print(f"ok    {stdin.splitlines()[-1]}: found {expected}")
    if failures:
        print(f"{failures} of {len(CASES)} examples failed")
        return 1
    print(f"all {len(CASES)} examples passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
