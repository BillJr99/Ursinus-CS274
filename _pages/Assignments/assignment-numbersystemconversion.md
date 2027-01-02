---
layout: assignment
permalink: /Assignments/Programming/NumberSystemConversion
title: "CS274: Computer Architecture - Number System Conversions"


info:
  purpose: "Computers store numbers in binary, and we read addresses and instructions in hexadecimal. In this assignment you write the digit-by-digit conversions yourself, so place value and the link between bits and hex digits become second nature. You also start two habits we use all term: a Makefile for building, and unit tests for every function."
  tilt:
    task: "Write a program that converts a number between base 2, base 10 and base 16 without a conversion library. Include a Makefile and unit tests for each function."
    criteria: "I look for correct conversions in all six directions, your own algorithm, tests that include the edge cases, a Makefile that builds, runs and tests, and a readme. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To programmatically convert between numbers represented in base-2, base-10, and base-16
    - To develop appropriate unit tests for functions
    - To write and use a Makefile

  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan lists some steps for the conversions but not how you will test them."
        three: "A plan lists the steps for all six base pairs, the data you need, and how you will test each function."
      - description: "Working start"
        one: "Little or no code runs."
        two: "Part of the program runs, for example one base pair or only simple values."
        three: "The core conversion runs for at least one base pair and you can show it working on a simple case."
      - description: "Tests and Makefile started"
        one: "No tests and no Makefile."
        two: "Either a test or a Makefile exists, but it does not run."
        three: "At least one unit test passes, and a Makefile compiles and runs the program."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or blocker is described, but not what you tried."
        three: "Specific questions about what is hard, with what you already tried."
      - description: "Submitted on time"
        one: "Submitted two or more days late, or not at all."
        two: "Submitted up to one day late."
        three: "Submitted on or before the due date and time."
      - description: "Documentation"
        one: "No notes on the code."
        two: "Some comments or a short readme that is incomplete."
        three: "Comments and a short readme on how to build and run."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or hard to tell apart by name."
        two: "The files are present, but the names or the layout are unclear."
        three: "The needed files are present, named as the assignment says (or by a clear convention you use consistently), and in a clean folder with no extras."
  rubric:
    - weight: 4
      description: "Prompts for the source base, target base, and value string"
      preemerging: "The program does not prompt; values are hard-coded"
      beginning: "The program reads some inputs but fixes one (for example, the target base)"
      progressing: "The prompts work but invalid input is not rejected"
      proficient: "The program asks for the source base (2, 10, or 16), the target base, and the value as a string, and rejects an invalid base or digit"
    - weight: 10
      description: "Conversion between decimal and binary, both directions"
      preemerging: "Neither direction works"
      beginning: "Both directions work only for simple values"
      progressing: "One direction is correct and the other fails for some values"
      proficient: "Decimal to binary and binary to decimal are computed digit by digit and are correct for small, large, and multi-digit values"
    - weight: 10
      description: "Conversion between decimal and hexadecimal, both directions"
      preemerging: "Neither direction works"
      beginning: "Both directions work only for values without letter digits"
      progressing: "One direction is correct and the other fails for some values"
      proficient: "Decimal to hex and hex to decimal are computed digit by digit and handle letter digits A to F"
    - weight: 10
      description: "Conversion between binary and hexadecimal, both directions"
      preemerging: "Neither direction works"
      beginning: "Both directions work only for lengths that are a multiple of four"
      progressing: "One direction is correct and the other fails for some values"
      proficient: "Binary to hex and hex to binary are correct, including grouping bits in fours and padding leading zeros"
    - weight: 6
      description: "Own algorithm, no base-conversion library call"
      preemerging: "The program is built on library conversion"
      beginning: "Most conversions call a library function"
      progressing: "One conversion calls a library function"
      proficient: "Every conversion iterates over the digits with place values or remainders and uses no library such as int(s, base) or parseInt with a radix"
    - weight: 6
      description: "Edge cases"
      preemerging: "It fails on all of these cases"
      beginning: "It handles one or two"
      progressing: "It handles three of these cases"
      proficient: "The program handles 0, single-digit values, uppercase and lowercase hex digits, and long values"
    - weight: 8
      description: "Unit tests for each conversion function"
      preemerging: "There are no unit tests"
      beginning: "Tests exist for only one or two functions"
      progressing: "Tests cover five of the six pairs, or some functions have no tests"
      proficient: "Each conversion function has tests for all six base pairs with typical values, and all tests pass"
    - weight: 4
      description: "Boundary cases in the tests"
      preemerging: "The tests include none of these"
      beginning: "Tests include one or two"
      progressing: "Tests include three of these"
      proficient: "Tests include 0, single-digit values, letter-digit hex values, and a long value"
    - weight: 6
      description: "Makefile builds, runs, and tests"
      preemerging: "There is no Makefile"
      beginning: "The Makefile is incomplete or needs manual edits to run"
      progressing: "The Makefile builds and runs but has no test target"
      proficient: "The Makefile compiles (if needed), runs the program, and has a target that runs the tests, and make works on a clean copy"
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
      proficient: "Submitted once in Canvas, with source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the function comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the function comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each conversion function has a comment on its algorithm (how place values or remainders produce digits), and the readme describes the approach for each base pair, how to build, run, and test with make, and answers the page's questions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s), the unit test file(s), the Makefile, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, the build directory, IDE or OS files (such as .DS_Store or .vscode), virtual environments, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Conversion functions, the main program, and the tests are in separate, logically ordered files or sections, with consistent formatting"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"
    - weight: 9
      description: "Revision from the first draft"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
  readings:
    - rlink: ../../Activities/NumberSystems
      rtitle: Number Systems Activity
    - rlink: https://www.cs.colby.edu/maxwell/courses/tutorials/maketutor/
      rtitle: Makefile Tutorial by Bruce A. Maxwell      
    - rlink: https://antonz.org/makefile-automation/
      rtitle: Automate your Python project with Makefile by Anton Zhiyanov
    - rlink: https://libcheck.github.io/check/doc/check_html/check_3.html
      rtitle: "Check: Unit Testing in C"
    - rlink: https://java-programming.mooc.fi/part-6/3-introduction-to-testing
      rtitle: Introduction to Unit Testing in Java
    - rlink: https://machinelearningmastery.com/a-gentle-introduction-to-unit-testing-in-python/
      rtitle: A Gentle Introduction to Unit Testing in Python
    - rlink: https://docs.python.org/3/library/unittest.html
      rtitle: "<code>unittest</code>: Unit Testing Framework in Python"

tags:
  - numbers

---

## What to Do

Plan on a first draft by its due date, then the full program by the final due date. You may use C, C++, Java, Python, or another language if I approve it first.

1. Start with decimal to binary. Divide by 2 again and again, and write down the remainders. Read them backward. Work `13` by hand first: you should get `1101`.
2. Write a function for it, and comment how place values or remainders produce the digits. The input is a string of digits, because that lets you loop over each digit. You may turn the string into an integer, but you may not call a library function that converts bases for you (no `int(s, base)`, no `parseInt` with a radix).
3. Write the other five directions the same way:
   - binary to decimal: multiply each digit by its place value (a power of 2) and add
   - decimal to hex and hex to decimal: the same ideas with 16, where the letters `A` to `F` stand for 10 to 15
   - binary to hex and hex to binary: do not go through decimal. Group the bits in fours, and pad the left end with zeros
4. Write a `main` that asks for the source base (2, 10 or 16), the target base and the value, and then prints the result. Reject a base that is not 2, 10 or 16, and a digit that does not belong to the source base.
5. Write a unit test for each function. Each of the six pairs needs typical values, and your tests should include `0`, a single digit, hex values with letters in upper and lower case, and a long value.
6. Write a `Makefile` that builds and runs the program, with a second target that runs the tests. Try it on a clean copy of your folder.
7. Write a short readme that describes your approach for each pair of bases and how to build, run and test with `make`.

Optional: handle negative values in two's complement. This earns nothing extra, but it gets you ready for the MIPS labs.

## Quick Check

Optional. A checker script runs `make run` in your folder and feeds it the source base, the target base and the value, then compares the last line your program prints with the answers in the self-check below. Save [numbersystemconversion_check.py]({{ site.baseurl }}/files/tests/numbersystemconversion_check.py) in your folder and run:

```
python3 numbersystemconversion_check.py .
```

It prints `ok` for each conversion it passes and `FAIL` with the expected and actual values for each one it does not. It reads the last number on the last line, so print just the result on its own line. If your program reads its input or prints its answer differently, edit the two adapter functions at the top of the checker (`start` and `read`); the defaults are the convention used here. It never changes your files.

## What to Turn In

Upload one zip file to Canvas with:

- your source file(s), and a file of unit tests
- a file named `Makefile`
- a readme (text, Markdown or PDF) with the items from step 7

Name the other files clearly and use one naming convention throughout. Leave out compiled programs, object files, build folders, IDE or operating system files such as `.DS_Store` or `.vscode`, virtual environments, old copies, and anything secret or personal.

For the first draft, turn in whatever works by its due date, the same way. Questions and what you have tried are welcome in the readme.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. Read the Proficient column before you submit: if your work matches every entry there, you have full credit. The first draft is scored 1 to 3 in each of its rows, and the final rubric asks how you used that feedback.

## Self-Check

Before you submit, check that:

- `13` in decimal is `1101` in binary and `D` in hex, and `255` is `11111111` and `FF`
- `0` converts correctly in every direction
- `ff` and `FF` give the same answer
- a bad base or digit gives a clear message, not a crash
- `make` works in a fresh copy of the folder, and the test target passes
- no library call converts between bases anywhere in your code
