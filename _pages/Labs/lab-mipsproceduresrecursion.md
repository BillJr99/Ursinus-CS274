---
layout: assignment
permalink: /Labs/MIPSProceduresRecursion
title: "CS274: Computer Architecture - Procedures and Recursion in MIPS"


info:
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
    - weight: 14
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
    - weight: 4
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, or not submitted at all (the deliverable closes 10 days after its due date, and nothing is accepted in finals week)"
      beginning: "Submitted 3 to 5 days late (a 30% to 50% late penalty)"
      progressing: "Submitted 1 or 2 days late (a 10% to 20% late penalty at 10% per day)"
      proficient: "Submitted on or before the due date and time, with no late penalty"
    - weight: 3
      description: "Submission logistics"
      preemerging: "Not submitted where the assignment says (for example, emailed or shared through a link nobody can open), or the submission cannot be opened"
      beginning: "Submitted in the right place, but several details are off, or the grader had to ask for a file or a link to be fixed"
      progressing: "Submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a second duplicate submission, or a missing team member name"
      proficient: "Submitted as a single submission in Canvas, using the .asm file(s) and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the procedure headers and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the procedure headers and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each procedure has a header comment naming its arguments, return value, and registers it saves, and the readme explains both parts and how you tested them; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file(s) for Part 1 and Part 2 and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of either part, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Part 1 and Part 2 are clearly separated (separate files or clearly marked sections), and each procedure sits below main in a consistent order"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

### What to Do

#### Part 1: Procedures

For this part of the lab, you may select any prior MIPS program you've written in this class, and modify it to call a procedure.  For example, if you wrote a program to accept user input, compute a primality test, and output the result, you can move the primality test code into a procedure, and call it from `main`.

Any MIPS program that a) accepts user input from `main`, b) sets the `a` registers and calls a procedure with arguments from `main`, c) returns values via the `v` registers from within your procedure, and d) prints those values from `main` is acceptable.  You can write a new program if you wish.

Don't forget to save any `s` registers to the stack if your procedure uses them.  If your procedure calls any other procedures, you'll also need to save the `$ra` register.  If you do not save any `a` registers, please save the `$ra` register to the stack and restore it for practice.

#### Part 2: Recursion

Write a MIPS program that accepts two values `a` and `b` as user input, and that calls a recursive procedure `gcd` to compute their greatest common divisor using the Euclidean Algorithm.  This algorithm is reproduced below for your reference.  From `main`, print the return value from the `gcd` function.  

```c
int gcd(int a, int b) {
    if(b == 0) {
        return a;
    } else {
        return gcd(b, a % b);
    }
}
```

Don't forget to save and restore registers, including the return address register, from your procedure calls!

## What to Turn In

- **Files:** the `.asm` source file(s) for Part 1 and Part 2 (separate files or clearly marked sections) and a readme that explains both parts and how you tested them.
- **Where and format:** Upload one submission in Canvas, as a single zip file. You may instead upload the files separately in the same submission.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
