#!/usr/bin/env python3
"""Quick check for the Bitwise Logical Operators lab.

Compiles your C program and runs it on the two worked examples from the lab, then
checks the network and host addresses it prints.

Usage:
    python3 bitwiselogic_check.py your_program.c

The program reads two integers `a b` on the first line (for tasks 1 to 3), then an
address and a netmask on the second line as `o1.o2.o3.o4 n`, as the lab describes.
A C compiler (`cc` or `gcc`) must be on your PATH. The check never changes your
file, and it never crashes on your output: if it cannot read an answer, it
prints FAIL with what it expected.
"""
import os
import shutil
import subprocess
import sys
import tempfile

CC = "cc"  # or "gcc", or a full path

CASES = [
    ("5 6\n192.168.1.12 24\n", ["192.168.1.0", "12"]),
    ("5 6\n172.16.44.9 20\n", ["172.16.32.0", "3081"]),
]


class BuildError(Exception):
    pass


# --- Adapter: edit these two functions if your program differs --------------

def start(source, binary, stdin):
    """How to start your program. Build it with `cc` and return the keyword
    arguments for subprocess.run, with `stdin` as standard input. Change the
    compiler or flags here if you need to."""
    build = subprocess.run([CC, "-O2", source, "-o", binary], capture_output=True, text=True)
    if build.returncode != 0:
        raise BuildError(build.stderr.strip())
    return {"args": [binary], "input": stdin, "capture_output": True, "text": True, "timeout": 10}


def read(output):
    """How to read the answer from your program's output. Return the tokens it
    printed. The default splits on whitespace; change it if your program prints
    the addresses differently."""
    return output.split()


# ---------------------------------------------------------------------------


def main():
    if len(sys.argv) != 2:
        print("usage: python3 bitwiselogic_check.py your_program.c", file=sys.stderr)
        return 2
    source = os.path.abspath(sys.argv[1])
    if not shutil.which(CC):
        print(f"no C compiler ({CC}) was found on PATH.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as work:
        binary = os.path.join(work, "program")
        failures = 0
        for stdin, expected in CASES:
            try:
                run = subprocess.run(**start(source, binary, stdin))
            except BuildError as exc:
                print("your program did not compile:")
                print(exc)
                return 1
            except subprocess.TimeoutExpired:
                print(f"FAIL  {stdin.splitlines()[-1]}: the program did not finish within 10 seconds")
                failures += 1
                continue
            got = read(run.stdout)
            missing = [value for value in expected if value not in got]
            if run.returncode != 0 or missing:
                print(f"FAIL  {stdin.splitlines()[-1]}: expected {expected}, missing {missing}")
                print("      output was:")
                for line in run.stdout.strip().splitlines()[-6:]:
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
