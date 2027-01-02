---
layout: assignment
permalink: /Labs/MIPSIteration
title: "CS274: Computer Architecture - Implementing loops in MIPS Assembly"


info:
  purpose: "A loop in assembly is a label, a test and a branch back. In this lab you write one that checks whether a number is prime. Writing the test yourself shows you what a `for` loop and an early `break` become on the hardware."
  tilt:
    task: "Write a MIPS program that reads an integer n and checks every k from 2 to n-1 for a divisor. Print whether n is prime, and list the inputs you tested."
    criteria: "I look for a loop with correct bounds, a remainder test, an early exit when a divisor is found, a correct answer on the edge cases, and a readme of your tests. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To write a MIPS assembly program using iteration

  rubric:
    - weight: 12
      description: "Prompt for and read the integer n"
      preemerging: "No input is read; n is hard-coded"
      beginning: "n is read but the program uses a fixed value for part of its work"
      progressing: "n is read but the prompt is missing or n is overwritten later"
      proficient: "The program prints a prompt with syscall 4 and reads n with syscall 5, and saves n in its own register"
    - weight: 17
      description: "Loop over k from 2 to n-1"
      preemerging: "There is no loop; the checks are written out one by one"
      beginning: "The loop runs but does not always terminate, or skips values of k"
      progressing: "The loop runs but is off by one at an end (for example, includes n or starts at 1)"
      proficient: "A loop starts k at 2, increments it each pass, and stops when k reaches n, with the branch and jump labels used correctly"
    - weight: 14
      description: "Remainder test with rem"
      preemerging: "The remainder is never computed"
      beginning: "The remainder is computed but its result is never tested"
      progressing: "The remainder is computed but the zero test uses the wrong branch"
      proficient: "Each pass computes n rem k and tests it against zero with a branch"
    - weight: 12
      description: "Early exit on a divisor"
      preemerging: "The loop never exits early"
      beginning: "The program notes a divisor but keeps looping"
      progressing: "The loop stops but continues to print or run extra work"
      proficient: "When any remainder is 0 the loop stops at once and the program prints that n is not prime"
    - weight: 10
      description: "Prime result and exit"
      preemerging: "No prime message is printed"
      beginning: "The message prints for some primes but not for small inputs"
      progressing: "The prime message prints but with no clean exit"
      proficient: "If the loop finishes with no divisor, the program prints that n is prime, then exits with syscall 10"
    - weight: 8
      description: "Edge cases"
      preemerging: "Most test inputs give wrong answers"
      beginning: "It handles simple composites only"
      progressing: "It handles all but one of these cases correctly (for example, n = 2)"
      proficient: "The program gives the right answer for n = 2, 3, a larger prime, a composite, and a square such as 9"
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
      proficient: "Submitted once in Canvas, with an .asm file and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Comments mark the prompt, the loop setup, the remainder test, and the two outputs, and the readme says how to run the program and what inputs you tested; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The code runs top to bottom as prompt, loop, prime message, composite message, exit, with labels set apart from the instructions"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Activities/MIPSIteration
      rtitle: MIPS Iteration Activity

tags:
  - mips
  - programming
  - iteration

---

## What to Do

Review the [MIPS Iteration activity](../Activities/MIPSIteration) first. Plan on about an hour.

A number `n` is prime if no `k` from `2` to `n-1` divides it evenly. Here is the idea in C:

```c
int prime = 1;
for (int k = 2; k < n; k++) {
    if (n % k == 0) { prime = 0; break; }
}
```

1. Prompt for an integer `n` with `syscall` 4, and read it with `syscall` 5. Save it in its own register.
2. Set `k` to `2`.
3. At the top of the loop, branch to the "prime" code when `k` reaches `n`.
4. In the loop, compute the remainder with `rem` (a pseudoinstruction, because we learn how MIPS divides later). If it is `0`, jump out and print that `n` is not prime.
5. Otherwise add 1 to `k` and jump back to the top.
6. If the loop ends with no divisor, print that `n` is prime. Both messages go on to `syscall` 10.
7. Comment the prompt, the loop setup, the remainder test and the two outputs.
8. Test `2`, `3`, a larger prime such as `13`, a composite such as `15`, and a square such as `9`. Write the inputs and the outputs in your readme.

## Quick Check

A checker script runs your program with the command-line SPIM simulator and checks the inputs from step 8: the primes `2`, `3` and `13`, and the composites `15` and `9`. Save [mipsiteration_check.py]({{ site.baseurl }}/files/tests/mipsiteration_check.py) beside your `.asm` file, install SPIM, then run:

```
python3 mipsiteration_check.py your_program.asm
```

It prints `ok` for each case it passes and `FAIL` with what it expected and found for each case it does not. It looks for the words prime and not prime, so use those words in your two messages. It never changes your file. If you use MARS or another simulator from the readings, run the same inputs by hand and compare the answers.

## What to Turn In

Upload to Canvas one zip file, or the two files below in one submission:

- your `.asm` file
- a readme that says how to run the program and lists the inputs you tested

Name the files clearly and use one convention throughout. Leave out simulator output files, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- `2` and `3` are prime. Does your loop even run for them?
- `9` is not prime. A loop that stops one short of `3` misses it.
- The program ends cleanly after either message.
- The code reads top to bottom as prompt, loop, prime message, composite message, exit.
