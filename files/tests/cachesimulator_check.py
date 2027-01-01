#!/usr/bin/env python3
"""Quick check for the Cache Simulator assignment.

Runs `make run` with a cache configuration and a trace, then checks the hit and
miss it reports for each access. The cache holds `size` bytes, `assoc` ways per
set and `block` words per block. The trace is one access per line, `read <addr>`
or `write <addr>`, as the assignment shows.

Usage:
    python3 cachesimulator_check.py your_folder

`make run` must take the configuration as SIZE, ASSOC and BLOCK (for example
`make run SIZE=16 ASSOC=1 BLOCK=1`) and read the trace from standard input, as
the assignment's Makefile asks. It must print one line per access with the
address and `hit` or `miss`. The check never changes your files, and it never
crashes on your output: if it cannot read an answer, it prints FAIL with what
it expected.
"""
import os
import shutil
import subprocess
import sys

CASES = [
    (16, 1, 1, "read 0\nread 4\nread 8\nread 12\nread 0\n",
     ["miss", "miss", "miss", "miss", "hit"]),
    (16, 1, 1, "read 0\nread 16\nread 0\nread 16\n",
     ["miss", "miss", "miss", "miss"]),
    (16, 2, 1, "read 0\nread 16\nread 0\nread 16\n",
     ["miss", "miss", "hit", "hit"]),
    (16, 1, 1, "write 0\nread 0\nread 16\nread 0\n",
     ["miss", "hit", "miss", "miss"]),
]


# --- Adapter: edit these two functions if your program differs --------------

def start(folder, stdin, size, assoc, block):
    """How to start your program. Return the keyword arguments for
    subprocess.run, with the trace on standard input. The default runs
    `make run` with SIZE, ASSOC and BLOCK in `folder`; change it if your
    Makefile takes the configuration differently."""
    return {
        "args": ["make", "run", f"SIZE={size}", f"ASSOC={assoc}", f"BLOCK={block}"],
        "cwd": folder,
        "input": stdin,
        "capture_output": True,
        "text": True,
        "timeout": 30,
    }


def read(output):
    """How to read the answer from your program's output. Return the hit and
    miss verdicts in order. Change it if your program prints them differently."""
    out = []
    for line in output.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[1] in ("hit", "miss"):
            out.append(parts[1])
    return out


# ---------------------------------------------------------------------------


def main():
    if len(sys.argv) != 2:
        print("usage: python3 cachesimulator_check.py your_folder", file=sys.stderr)
        return 2
    folder = sys.argv[1]
    if not shutil.which("make"):
        print("make was not found on PATH.", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(folder, "Makefile")):
        print(f"no Makefile in {folder}", file=sys.stderr)
        return 2
    failures = 0
    for size, assoc, block, trace, expected in CASES:
        try:
            run = subprocess.run(**start(folder, trace, size, assoc, block))
        except subprocess.TimeoutExpired:
            print(f"FAIL  size={size} assoc={assoc}: make run did not finish within 30 seconds")
            failures += 1
            continue
        got = read(run.stdout)
        if run.returncode != 0:
            print(f"FAIL  size={size} assoc={assoc}: make run exited {run.returncode}")
            failures += 1
        elif got == expected:
            print(f"ok    size={size} assoc={assoc} block={block}: {len(got)} accesses, {got.count('hit')} hit(s)")
        else:
            print(f"FAIL  size={size} assoc={assoc} block={block}: expected {expected}, got {got}")
            failures += 1
    if failures:
        print(f"{failures} of {len(CASES)} traces failed")
        return 1
    print(f"all {len(CASES)} traces passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
