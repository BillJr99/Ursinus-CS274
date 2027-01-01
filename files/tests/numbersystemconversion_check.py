#!/usr/bin/env python3
"""Quick check for the Number System Conversions assignment.

Runs `make run` in your folder and feeds it the source base, the target base and
the value, one conversion per run, then compares the last line it prints with the
answer the assignment's self-check gives.

Usage:
    python3 numbersystemconversion_check.py your_folder

`make run` must build and run your program, as the assignment asks. The check
never changes your files. Expected answers are in lowercase, so print lower or
upper case as you like. The check never crashes on your output: if it cannot
read an answer, it prints FAIL with what it expected.
"""
import os
import shutil
import subprocess
import sys

CASES = [
    ("2", "10", "101", "5"),
    ("10", "2", "13", "1101"),
    ("10", "16", "255", "ff"),
    ("16", "10", "ff", "255"),
    ("2", "16", "10110110", "b6"),
    ("16", "2", "b6", "10110110"),
    ("10", "2", "0", "0"),
    ("10", "16", "0", "0"),
]


# --- Adapter: edit these two functions if your program differs --------------

def start(folder, stdin):
    """How to start your program. Return the keyword arguments for
    subprocess.run, with the source base, target base and value on standard
    input. The default runs `make run` in `folder`; change it if your Makefile
    has a different target or your program reads the input differently."""
    return {
        "args": ["make", "run"],
        "cwd": folder,
        "input": stdin,
        "capture_output": True,
        "text": True,
        "timeout": 30,
    }


def read(output):
    """How to read the answer from your program's output. Return the last
    number on the last line, in lowercase. Change it if your program prints the
    result differently."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    if not lines:
        return None
    parts = lines[-1].split()
    return parts[-1].lower() if parts else None


# ---------------------------------------------------------------------------


def main():
    if len(sys.argv) != 2:
        print("usage: python3 numbersystemconversion_check.py your_folder", file=sys.stderr)
        return 2
    folder = sys.argv[1]
    if not shutil.which("make"):
        print("make was not found on PATH.", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(folder, "Makefile")):
        print(f"no Makefile in {folder}", file=sys.stderr)
        return 2
    failures = 0
    for src, dst, value, expected in CASES:
        try:
            run = subprocess.run(**start(folder, f"{src}\n{dst}\n{value}\n"))
        except subprocess.TimeoutExpired:
            print(f"FAIL  {value} base {src} to base {dst}: make run did not finish within 30 seconds")
            failures += 1
            continue
        got = read(run.stdout)
        if run.returncode != 0:
            print(f"FAIL  {value} base {src} to base {dst}: make run exited {run.returncode}")
            failures += 1
        elif got == expected:
            print(f"ok    {value} base {src} to base {dst}: printed {got}")
        else:
            print(f"FAIL  {value} base {src} to base {dst}: expected {expected}, got {got!r}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} cases failed")
        return 1
    print(f"all {len(CASES)} cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
