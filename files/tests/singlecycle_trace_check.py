#!/usr/bin/env python3
"""Trace comparison for the Single Cycle lab and assignment.

Your simulator prints the register and memory values after each step as a text
table, one line per step, and this script compares it with the expected table
for a small public example program. The example is not a graded part.

Usage:
    python3 singlecycle_trace_check.py your_trace.txt [add|add-lw]

The default example is one `add`. `add-lw` adds a load word, for the assignment.
Both start from the same state:

    pc=0x00400000  s0=0  s1=6  s2=7  s3=0  sp=0x7FFFEFFC
    memory word at 0x7FFFEFFC = 42

Print one line per step, after each instruction runs, as `name=value` pairs
separated by spaces. Use the names `pc`, `s0`, `s1`, `s2`, `s3`, `sp` and
`mem[0x7FFFEFFC]`. Values may be decimal or `0x` hex. The first line is the
state before the first instruction, then one line per instruction. The check
never changes your files, and it never crashes on your table: if a value is not
a number, it prints FAIL with what it expected.
"""
import sys

INITIAL = {
    "pc": 0x00400000,
    "s0": 0,
    "s1": 6,
    "s2": 7,
    "s3": 0,
    "sp": 0x7FFFEFFC,
    "mem[0x7FFFEFFC]": 42,
}

EXPECTED_KEYS = list(INITIAL)

EXAMPLES = {
    "add": {
        "program": ["add $s0, $s1, $s2"],
        "steps": [INITIAL, dict(INITIAL, pc=0x00400004, s0=13)],
    },
    "add-lw": {
        "program": ["add $s0, $s1, $s2", "lw $s3, 0($sp)"],
        "steps": [
            INITIAL,
            dict(INITIAL, pc=0x00400004, s0=13),
            dict(INITIAL, pc=0x00400008, s0=13, s3=42),
        ],
    },
}


def parse(line):
    values = {}
    for token in line.split():
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        try:
            values[key.strip()] = int(value.strip(), 0)
        except ValueError:
            return None
    return values


def main():
    if len(sys.argv) not in (2, 3):
        print("usage: python3 singlecycle_trace_check.py your_trace.txt [add|add-lw]", file=sys.stderr)
        return 2
    name = sys.argv[2] if len(sys.argv) == 3 else "add"
    if name not in EXAMPLES:
        print(f"unknown example {name!r}; choose one of {', '.join(EXAMPLES)}", file=sys.stderr)
        return 2
    example = EXAMPLES[name]
    try:
        with open(sys.argv[1]) as handle:
            lines = [line.strip() for line in handle if line.strip() and not line.startswith("#")]
    except OSError as exc:
        print(f"could not read {sys.argv[1]}: {exc}", file=sys.stderr)
        return 2
    got = [parse(line) for line in lines]
    if any(step is None for step in got):
        print(
            "FAIL  a step has a value that is not a number; expected "
            f"{', '.join(EXPECTED_KEYS)} with decimal or 0x hex values"
        )
        return 1
    expected = example["steps"]
    if len(got) != len(expected):
        print(
            f"FAIL  expected {len(expected)} steps (the start plus "
            f"{len(example['program'])} instruction(s)), got {len(got)} lines"
        )
        return 1
    failures = 0
    for index, (want, have) in enumerate(zip(expected, got)):
        wrong = {key: (want[key], have.get(key)) for key in want if have.get(key) != want[key]}
        if wrong:
            print(f"FAIL  step {index}: expected {want}, got {have}")
            failures += 1
        else:
            print(f"ok    step {index}: {want}")
    if failures:
        print(f"{failures} of {len(expected)} steps failed")
        return 1
    print(f"all {len(expected)} steps passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
