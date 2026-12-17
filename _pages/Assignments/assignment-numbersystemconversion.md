---
layout: assignment
permalink: /Assignments/Programming/NumberSystemConversion
title: "CS274: Computer Architecture - Number System Conversions"


info:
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
      - description: "Submitted on time and documented"
        one: "Late, or no notes on the code."
        two: "On time, with some comments or a short readme that is incomplete."
        three: "On time, with comments and a short readme on how to build and run."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or unnamed."
        two: "The files are present, but names (against the assignment, or a consistent convention of your choosing) or layout are unclear."
        three: "The needed files are present, named as the assignment specifies (or with a clear, consistent convention of your choosing), and in a clean folder with no extras."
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
      proficient: "Submitted as a single submission in Canvas, using source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the function comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the function comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each conversion function has a comment on its algorithm (how place values or remainders produce digits), and the readme describes the approach for each base pair, how to build, run, and test with make, and answers the page's questions; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s), the unit test file(s), the Makefile, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, the build directory, IDE or OS files (such as .DS_Store or .vscode), virtual environments, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Conversion functions, the main program, and the tests are in separate, logically ordered files or sections, with consistent formatting"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"
    - weight: 10
      description: "Use of first-draft feedback"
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

### Purpose

This assignment builds fluency with the number systems the machine itself uses: binary, decimal, and hexadecimal.  By writing the digit-by-digit conversions yourself (rather than calling a library), you internalize place value and the bit/nibble relationship between binary and hex that we will use constantly when reading instruction encodings, addresses, and memory dumps.  You will also establish two habits we will rely on all semester: automating your build with a Makefile and validating each function with unit tests.

### Task

Recall the approaches we used to convert between a decimal value and a binary value, and between binary and hexadecimal values.  

In this assignment, you will write a program (or a series of programs) that:
1. allow the user to input which base they would like to convert from and to (base 2, 10, and 16),
2. allow the user to input a value in the base they're converting from
3. convert the value to the target base

The input value should be a string that represents the numeric value; this will facilitate your looping over each digit.  If desired, you may convert it to an integer data type.  However, you may not use a library to convert between the bases themselves: you should do that yourself!

You may use any of several programming languages: C, C++, Java, Python, or another language if pre-approved by the instructor.  You must, however, include a Makefile that compiles and runs the program.  In addition, you must provide appropriate unit tests for each of your functions.

## What to Turn In

- **Files:** your source file(s) in C, C++, Java, Python, or another language the instructor has approved, a unit test file for your conversion functions, a `Makefile` that compiles and runs the program, and a readme with your approach for each pair of bases, how to build, run, and test with `make`, and your answers to the page's questions.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** compiled programs, object files, the build directory, IDE or OS files such as `.DS_Store` or `.vscode`, virtual environments, and old copies of your work, and no secrets, passwords, or personal data.
- The first draft is turned in the same way, with whatever you have working by its due date.
