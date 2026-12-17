---
layout: assignment
permalink: /Labs/MIPSConditionals
title: "CS274: Computer Architecture - Implementing if Statements in MIPS Assembly"


info:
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
    - weight: 30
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
      proficient: "Comments mark the prompt, the comparison chain, each month case, and the exit, and the readme lists the inputs you tested (including 1, 12, 0, and 13); a reader can build and run (or reproduce) your work from this documentation alone"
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
      proficient: "The data section holds the strings in month order, and the code tests cases in a consistent order (1 through 12) with one exit label"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

### What to Do

In this lab, you will use conditionals to lookup a value based on a numeric input.  

Prompt the user for a number from 1 to 12, and print the corresponding month.  For example, print "January" to the screen if the user enters the number 1, and print "December" to the screen if they enter the number 12.

## What to Turn In

- **Files:** your `.asm` source file and a readme that lists the inputs you tested, including 1, 12, 0, and 13.
- **Where and format:** Upload one submission in Canvas, as a single zip file. You may instead upload the two files separately in the same submission.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
