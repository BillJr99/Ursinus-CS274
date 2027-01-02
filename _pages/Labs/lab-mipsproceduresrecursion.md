---
layout: assignment
permalink: /Labs/MIPSProceduresRecursion
title: "CS274: Computer Architecture - Procedures and Recursion in MIPS"


info:
  purpose: "Procedures let you reuse code, and recursion lets a procedure call itself. Both depend on the stack and on conventions about which registers to save. In this lab you write a procedure and then a recursive one, so you see exactly where each call keeps its return address and its values."
  tilt:
    task: "Part 1: move code from an earlier MIPS program into a procedure that main calls. Part 2: write a recursive `gcd` procedure using the Euclidean algorithm. Describe your tests in a readme."
    criteria: "I look for arguments in the `a` registers, results in the `v` registers, saved registers and return addresses on the stack, a correct recursive `gcd`, and tests with edge cases. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To write a leaf procedure in MIPS assembly
    - To implement a recursive algorithm in MIPS assembly
    - To follow proper calling conventions with regard to register and stack use 
    - To save the return address register in non-leaf procedure implementations

  rubric:
    - weight: 10
      description: "Part 1: main passes arguments in the a registers"
      preemerging: "The procedure is never called with jal"
      beginning: "The call works only for fixed values"
      progressing: "The call works but an argument goes in a non-argument register"
      proficient: "main accepts user input, loads the argument values into $a0 through $a3 as needed, and uses jal to call the procedure"
    - weight: 10
      description: "Part 1: procedure returns results in the v registers"
      preemerging: "The procedure does not return a value"
      beginning: "The procedure prints instead of returning"
      progressing: "The result comes back but main reads it from the wrong register"
      proficient: "The procedure returns its result in $v0 (and $v1 if needed) and uses jr $ra, and main prints the value"
    - weight: 10
      description: "Part 1: register and stack conventions"
      preemerging: "No saving or restoring is done"
      beginning: "Registers are saved but the stack pointer is not adjusted back"
      progressing: "One saved register is not restored"
      proficient: "The procedure saves and restores any $s registers it uses, and saves and restores $ra as the lab asks"
    - weight: 10
      description: "Part 2: main reads a and b and prints the gcd"
      preemerging: "gcd is not called from main"
      beginning: "The program prints, but with fixed inputs"
      progressing: "The call and print work, but one prompt or input is missing"
      proficient: "main reads a and b with syscalls, calls gcd with them, and prints the returned value"
    - weight: 13
      description: "Part 2: recursive gcd with the Euclidean algorithm"
      preemerging: "The procedure does not compute gcd"
      beginning: "The procedure loops instead of recursing, or recurses with the wrong arguments"
      progressing: "The recursion works for most inputs but fails on one (for example, when a < b)"
      proficient: "gcd calls itself with (b, a mod b) and stops with a when b is 0, giving correct results for several pairs including one with gcd 1"
    - weight: 10
      description: "Part 2: stack frame and return address"
      preemerging: "No stack frame is used, so the recursion breaks"
      beginning: "The stack is adjusted but values are not restored in the right order"
      progressing: "$ra is saved but an argument is lost across the call"
      proficient: "Each recursive call saves $ra and the arguments it needs on the stack, restores them, and returns the stack pointer to where it started"
    - weight: 10
      description: "Testing and edge cases"
      preemerging: "No testing is shown"
      beginning: "Tests are mentioned but not recorded"
      progressing: "Tests are listed but cover only simple cases"
      proficient: "The readme shows tested inputs for both parts, including a gcd with a zero or equal values"
    - weight: 5
      description: "Submitted on time"
      preemerging: "Not submitted before it closes, 10 days after the due date."
      beginning: "Submitted two or more days late, before it closes. The 10% per day late penalty also applies."
      progressing: "Submitted up to one day late. The 10% late penalty also applies."
      proficient: "Submitted on or before the due date and time."
    - weight: 3
      description: "Submission logistics"
      preemerging: "You did not submit where the assignment says (for example, you emailed it or shared a link nobody can open), or the submission cannot be opened"
      beginning: "You submitted in the right place, but several details are off, or the grader had to ask you to fix a file or a link"
      progressing: "You submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a duplicate submission, or a missing team member name"
      proficient: "Submitted once in Canvas, with the .asm file(s) and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the procedure headers and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the procedure headers and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each procedure has a header comment naming its arguments, return value, and registers it saves, and the readme explains both parts and how you tested them; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file(s) for Part 1 and Part 2 and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of either part, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Part 1 and Part 2 are clearly separated (separate files or clearly marked sections), and each procedure sits below main in a consistent order"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: https://en.wikipedia.org/wiki/Euclidean_algorithm
      rtitle: Euclidean GCD Algorithm

tags:
  - mips
  - programming
  - procedures
  - recursion

---

## What to Do

Review the [MIPS Procedures](../Activities/MIPSProcedures) and [MIPS Recursion](../Activities/MIPSRecursion) activities first. Keep the two parts in separate files or in clearly marked sections.

### Part 1: Procedures

Take any earlier MIPS program of yours and turn part of it into a procedure. For example, move your primality test out of `main` and into a procedure.

1. `main` reads the user's input, puts the arguments in the `a` registers, and calls the procedure with `jal`.
2. The procedure returns its result in the `v` registers, with `jr $ra`.
3. `main` prints the result.
4. If your procedure uses any `s` registers, save them on the stack at the start and restore them at the end.
5. If your procedure calls another procedure, save `$ra` too. If it does not, save and restore `$ra` anyway, for practice.

You may write a new program instead of reusing an old one.

### Part 2: Recursion

Write a program that reads two values `a` and `b`, calls a recursive procedure `gcd`, and prints the greatest common divisor that comes back. The Euclidean algorithm is:

```c
int gcd(int a, int b) {
    if(b == 0) {
        return a;
    } else {
        return gcd(b, a % b);
    }
}
```

1. Start with the base case: if `b` is `0`, put `a` in `$v0` and return.
2. For the recursive case, save `$ra` and the arguments you need on the stack, set up `b` and `a % b` as the new arguments, and call `gcd`.
3. After the call returns, restore what you saved and move the stack pointer back to where it started.
4. Test pairs whose answer you know: `12 18` gives `6`, `17 5` gives `1`, `0 7` gives `7`, `7 0` gives `7`, and `4 4` gives `4`.

## Quick Check

A checker script runs the Part 2 program with the command-line SPIM simulator and checks the five pairs from step 4: `12 18` gives `6`, `17 5` gives `1`, `0 7` gives `7`, `7 0` gives `7`, and `4 4` gives `4`. Save [mipsproceduresrecursion_check.py]({{ site.baseurl }}/files/tests/mipsproceduresrecursion_check.py) beside your `.asm` file, install SPIM, then run:

```
python3 mipsproceduresrecursion_check.py your_program.asm
```

It prints `ok` for each pair it passes and `FAIL` with the expected and actual values for each pair it does not. It reads the last number your program prints, so print the gcd with syscall 1. It never changes your file. If you use MARS or another simulator from the readings, run the same pairs by hand and compare the answers.

## What to Turn In

Upload to Canvas one zip file, or the files below in one submission:

- the `.asm` file(s) for Part 1 and Part 2
- a readme that explains both parts and lists the inputs you tested for each

Name the files clearly and use one convention throughout. Leave out simulator output files, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- After each call, `$sp` is back where it was before.
- The result comes back in `$v0`, and `main` prints it from there.
- `gcd` works when `a < b`: `5 17` gives `1`.
- Every procedure sits below `main`, and each has a comment saying which registers it saves.
