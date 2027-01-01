#!/usr/bin/env python3
"""Quick check for part 3 of the C Programming and Pointers assignment.

Compiles your file together with a small test main that calls your `sort(int*, int)`
on a known array, then checks the printed result.

Usage:
    python3 cprogrammingpointers_sort_check.py your_file.c

The page lets you write six functions or six programs, so if your file has its own
`main`, the check renames it to `student_main` while it compiles. A C compiler
(`cc` or `gcc`) must be on your PATH. The check never changes your file, and it
never crashes on your program: if it does not finish, it prints FAIL with what
it expected.
"""
import os
import shutil
import subprocess
import sys
import tempfile

TEST_MAIN = """#include <stdio.h>
void sort(int*, int);
int main(void) {
    int a[7] = {5, 2, 9, 1, 7, 3, 5};
    sort(a, 7);
    for (int i = 0; i < 7; i++) printf("%d ", a[i]);
    printf("\\n");
    return 0;
}
"""
EXPECTED = "1 2 3 5 5 7 9"


def main():
    if len(sys.argv) != 2:
        print("usage: python3 cprogrammingpointers_sort_check.py your_file.c", file=sys.stderr)
        return 2
    source = os.path.abspath(sys.argv[1])
    cc = shutil.which("cc") or shutil.which("gcc")
    if not cc:
        print("no C compiler (cc or gcc) was found on PATH.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as work:
        obj = os.path.join(work, "student.o")
        test_obj = os.path.join(work, "test.o")
        binary = os.path.join(work, "test")
        compile_student = subprocess.run(
            [cc, "-Dmain=student_main", "-c", source, "-o", obj],
            capture_output=True, text=True,
        )
        if compile_student.returncode != 0:
            print("your file did not compile:")
            print(compile_student.stderr.strip())
            return 1
        test_c = os.path.join(work, "test_main.c")
        with open(test_c, "w") as fh:
            fh.write(TEST_MAIN)
        compile_test = subprocess.run([cc, "-c", test_c, "-o", test_obj], capture_output=True, text=True)
        if compile_test.returncode != 0:
            print("the check's test main did not compile:")
            print(compile_test.stderr.strip())
            return 1
        link = subprocess.run([cc, obj, test_obj, "-o", binary], capture_output=True, text=True)
        if link.returncode != 0:
            print("the check could not link your sort function:")
            print(link.stderr.strip())
            return 1
        try:
            run = subprocess.run([binary], capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            print("FAIL  sort: the program did not finish within 10 seconds")
            return 1
        got = run.stdout.strip()
        if got == EXPECTED:
            print(f"ok    sort printed {got}")
            return 0
        print(f"FAIL  sort: expected {EXPECTED}, got {got!r}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
