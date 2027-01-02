---
layout: assignment
permalink: /Labs/MIPSConditionals
title: "CS274: Computer Architecture - Implementing if Statements in MIPS Assembly"


info:
  purpose: "A conditional is a branch, and a branch is how every `if` in every language you know actually runs. In this lab you use a chain of branches to look up a value: you turn the numbers 1 to 12 into month names."
  tilt:
    task: "Write a MIPS program that reads a number from 1 to 12 and prints the matching month name. Reject anything outside that range, and list the inputs you tested."
    criteria: "I look for a correct prompt and read, all twelve months in `.data`, a branch for each case with a clean exit, a clear message for bad input, and a readme of your tests. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To implement conditionals using MIPS assembly language

  rubric:
    - weight: 12
      description: "Prompt for and read a number from 1 to 12"
      preemerging: "No input is read; the month is hard-coded"
      beginning: "The number is read but never used in the tests"
      progressing: "The number is read but the prompt is unclear or missing"
      proficient: "The program prompts with syscall 4 and reads the integer with syscall 5, saving it in its own register"
    - weight: 29
      description: "Conditional lookup of all twelve months"
      preemerging: "Five or fewer months are correct, or there are no conditionals"
      beginning: "Six to nine months are correct, or the cases run into each other"
      progressing: "Ten or eleven months are correct"
      proficient: "Branches compare the input to each value from 1 to 12, and each case prints its own month name (January through December) with correct spelling"
    - weight: 12
      description: "Month strings in the data section"
      preemerging: "No month names are in .data"
      beginning: "Strings are repeated inline or share one buffer incorrectly"
      progressing: "Most strings are in .data but a few are printed another way"
      proficient: "All twelve month names are stored as .asciiz labels in .data and printed with la and syscall 4"
    - weight: 10
      description: "Out-of-range input"
      preemerging: "Bad input crashes or falls through into a month"
      beginning: "Bad input prints a wrong month"
      progressing: "The program does not crash on bad input but prints nothing helpful"
      proficient: "Input below 1 or above 12 prints a clear message and the program ends cleanly"
    - weight: 10
      description: "Control flow and exit"
      preemerging: "The program has no exit syscall and runs off the end"
      beginning: "Several cases fall through"
      progressing: "One case falls through and prints a second month"
      proficient: "Each case jumps to a common exit after printing, so only one month prints, and syscall 10 ends the program"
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
      proficient: "Comments mark the prompt, the comparison chain, each month case, and the exit, and the readme lists the inputs you tested (including 1, 12, 0, and 13); a reader can reproduce your work from the documentation alone"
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
      proficient: "The data section holds the strings in month order, and the code tests cases in a consistent order (1 through 12) with one exit label"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Activities/MIPSConditionals
      rtitle: MIPS Conditionals Activity

tags:
  - mips
  - programming
  - conditionals

---

## What to Do

Review the [MIPS Conditionals activity](../Activities/MIPSConditionals) first. Plan on about an hour.

1. Put the twelve month names in `.data` as `.asciiz` strings, each with its own label, in order.
2. Prompt for a number (`syscall` 4) and read it (`syscall` 5). Save it in its own register.
3. Compare the number to 1, then to 2, and so on up to 12. When it matches, jump to a block that prints that month with `la` and `syscall` 4.
4. End each block with a jump to one shared exit label, so a match never falls into the next month. The exit ends the program with `syscall` 10.
5. If the number is below 1 or above 12, print a short message and go to the exit.
6. Comment the prompt, the chain of comparisons, each month block and the exit.
7. Test with `1` (January), `12` (December), `0` and `13`, and at least one value in the middle. Write the inputs and the outputs in your readme.

## Quick Check

A checker script runs your program with the command-line SPIM simulator and checks every month from 1 to 12, plus the out-of-range inputs 0 and 13. Save [mipsconditionals_check.py]({{ site.baseurl }}/files/tests/mipsconditionals_check.py) beside your `.asm` file, install SPIM, then run:

```
python3 mipsconditionals_check.py your_program.asm
```

It prints `ok` for each case it passes and `FAIL` with what it expected and found for each case it does not. It never changes your file. If you use MARS or another simulator from the readings, run the same inputs by hand and compare the answers.

## What to Turn In

Upload to Canvas one zip file, or the two files below in one submission:

- your `.asm` file
- a readme listing the inputs you tested, including 1, 12, 0 and 13

Name the files clearly and use one convention throughout. Leave out simulator output files, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- `1` prints January and `12` prints December. Each input prints exactly one month.
- `0` and `13` print your message and end cleanly.
- The strings are in month order in `.data`, and the code tests them in the same order.
