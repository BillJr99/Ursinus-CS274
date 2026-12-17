---
layout: assignment
permalink: /Labs/MIPSIteration
title: "CS274: Computer Architecture - Implementing loops in MIPS Assembly"


info:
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
    - weight: 18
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
      proficient: "Submitted as a single submission in Canvas, using an .asm file and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Comments mark the prompt, the loop setup, the remainder test, and the two outputs, and the readme says how to run the program and what inputs you tested; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The code runs top to bottom as prompt, loop, prime message, composite message, exit, with labels set apart from the instructions"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

### What to Do

In this lab, you will test a value `n` for primality by iteratively checking the remainder after dividing `n` by each value from `2` to `n-1`.  You can use the `rem` R-type pseudoinstruction to check the remainder (we will learn how MIPS divides numbers soon!) after dividing one number by another.

Begin by prompting the user for an integer value `n`.  Then, start a loop for value `k` of `2` to `n-1`, and calculate the remainder after dividing `n` by `k`.

If the remainder of any of these divisions is 0, stop the loop and print that the number is not prime.  If you get to the end of the loop and no value divided evenly into `n`, print that the number is prime.

## What to Turn In

- **Files:** your `.asm` source file and a readme that says how to run the program and lists the inputs you tested.
- **Where and format:** Upload one submission in Canvas, as a single zip file. You may instead upload the two files separately in the same submission.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
