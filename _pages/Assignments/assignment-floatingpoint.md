---
layout: assignment
permalink: /Assignments/FloatingPoint
title: "CS274: Computer Architecture - Floating Point Bit Fields"


info:
  purpose: "A float is a sign, an exponent and a mantissa packed into 32 or 64 bits. In this assignment you rebuild a decimal value from those three fields, by hand and in code. Once you have undone the bias and the implicit leading 1 yourself, it is clear why floating point rounds the way it does."
  tilt:
    task: "Write a program that reads the sign, exponent and mantissa of an IEEE 754 single precision value (and then a double precision value) in binary, and prints the decimal value. Answer five textbook questions and one question about 0.1 in your readme."
    criteria: "I look for correct decoding in both formats, a Makefile that builds and runs, and written answers that show each step. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To manipulate the fields of an IEEE 754 floating point value

  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan lists some steps but not how you will test them."
        three: "A plan covers the fields, bias, and implicit 1, the data you need, and how you will test it."
      - description: "Working start"
        one: "Little or no code runs."
        two: "Part of the decoder runs, for example only the sign or the exponent."
        three: "A single precision value decodes on a simple pattern and you can show it."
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
    - weight: 6
      description: "Prompt for sign, exponent, and mantissa bits (single precision)"
      preemerging: "The program does not prompt for the fields"
      beginning: "The program reads the fields but takes a combined value"
      progressing: "The prompts work but lengths are not checked"
      proficient: "The program prompts for the sign, exponent, and mantissa as binary strings and checks their lengths (1, 8, and 23 bits)"
    - weight: 12
      description: "Decode a single precision value"
      preemerging: "The decoding is wrong or missing"
      beginning: "The decoding is correct only for simple patterns such as 1.0"
      progressing: "The decoding is correct except for one step (for example, the bias or the implicit 1)"
      proficient: "The program removes the bias, adds the implicit leading 1, applies fractional place values, and prints the correct decimal for several test patterns"
    - weight: 4
      description: "Prompt for double precision fields"
      preemerging: "There is no double precision input"
      beginning: "The prompts read only part of the fields"
      progressing: "The prompts work but the mantissa overflows an int"
      proficient: "The program prompts for the sign, 11-bit exponent, and 52-bit mantissa, with the mantissa stored in a long int"
    - weight: 11
      description: "Decode a double precision value"
      preemerging: "The decoding is wrong or missing"
      beginning: "The decoding is correct only for simple patterns"
      progressing: "The decoding is correct except for one step (for example, using 127 as the bias)"
      proficient: "The program uses the double bias of 1023 and the 52-bit fraction, and prints correct decimals for several patterns"
    - weight: 4
      description: "Special values"
      preemerging: "None are addressed"
      beginning: "One of these is handled or documented"
      progressing: "Two of these are handled or documented"
      proficient: "Zero, denormals, infinity, and NaN are handled or clearly documented as unsupported"
    - weight: 6
      description: "Makefile builds and runs"
      preemerging: "There is no Makefile"
      beginning: "The Makefile is incomplete"
      progressing: "The Makefile works but needs one manual step"
      proficient: "The Makefile compiles and runs the program(s) on a clean copy"
    - weight: 4
      description: "Textbook question 3.9"
      preemerging: "You did not answer it"
      beginning: "The work is shown but the result is wrong"
      progressing: "The result is correct but steps are missing"
      proficient: "The arithmetic is done in the requested representation, with intermediate values and any overflow noted"
    - weight: 4
      description: "Textbook question 3.13"
      preemerging: "You did not answer it"
      beginning: "The work is shown but the result is wrong"
      progressing: "The result is correct but steps are missing"
      proficient: "Each step of the computation is shown, not just the final value"
    - weight: 4
      description: "Textbook question 3.18"
      preemerging: "You did not answer it"
      beginning: "The fields are shown but wrong"
      progressing: "The result is correct but a field is not identified"
      proficient: "The value is converted to the requested IEEE format with the sign, biased exponent, and mantissa identified"
    - weight: 4
      description: "Textbook question 3.21"
      preemerging: "You did not answer it"
      beginning: "One reading is correct"
      progressing: "Two of three readings are correct"
      proficient: "The pattern is interpreted under each requested reading, with work for each"
    - weight: 4
      description: "Textbook question 3.23"
      preemerging: "You did not answer it"
      beginning: "The conversion is partly wrong"
      progressing: "The conversion is correct but the accuracy statement is missing"
      proficient: "The conversion is shown with a statement of rounding and accuracy consequences"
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
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Each decoding step is commented (bias, implicit 1, fraction), and the readme describes your approach, how to build and run with make, the textbook answers, and the 0.1 question; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s) for single and double precision, the Makefile, and the readme with the textbook answers and the 0.1 answer"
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
      proficient: "Single and double precision code are separate functions or files, in order, with the readme sections in the order of the page"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
  readings:
    - rlink: ../Activities/ComputerArithmeticFloatingPoint
      rtitle: "Computer Arithmetic: Floating Point Activity"

  questions:
    - Patterson and Hennessy Textbook Question 3.9
    - Patterson and Hennessy Textbook Question 3.13
    - Patterson and Hennessy Textbook Question 3.18
    - Patterson and Hennessy Textbook Question 3.21
    - Patterson and Hennessy Textbook Question 3.23
    - "What is the IEEE 754 single precision representation for the value 0.1?  What is the actual value of this binary representation?"

tags:
  - arithmetic
  - floatingpoint

---

## What to Do

Plan on a first draft by its due date, then the finished program and readme by the final due date. You may use C, C++, Java or Python.

1. Review the [Floating Point activity](../Activities/ComputerArithmeticFloatingPoint) and the C program below, which pulls the bit fields out of a `float`.

   <iframe title="Floating Point Standard" height="500px" width="100%" src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS274%2Fgh-pages%2Ffiles%2Freplit%2FFloatingPointStandard.zip&title=Floating%20Point%20Standard" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

2. Decode one value by hand before you write code. Pick a pattern, subtract the bias from the exponent, put the implicit `1.` in front of the mantissa bits, and add up the place values.
3. Write a program that prompts for the sign, the exponent and the mantissa of a single precision value, all in binary. Compute and print the decimal value.
4. Repeat for double precision. Declare the mantissa as a `long int` so it has room for the extra bits.
5. Write a `Makefile` that compiles and runs your program(s).
6. In your readme, describe your approach, explain how to build and run with `make`, and answer the questions below.

### Written Questions

The readme, the textbook questions and the 0.1 question are worth 10 points together. A complete answer shows:

| Item | Points | A complete answer shows |
| ---- | ------ | ----------------------- |
| Readme | 4 | Your decoding approach, and how to build and run with the Makefile |
| Question 3.9 | 1 | The arithmetic in the requested representation, with intermediate values and any overflow noted |
| Question 3.13 | 1 | Each step of the computation, not just the final value |
| Question 3.18 | 1 | The value in the requested IEEE format, with sign, biased exponent and mantissa shown separately |
| Question 3.21 | 1 | The bit pattern under each requested reading, with the work for each |
| Question 3.23 | 1 | The conversion, and the rounding and accuracy consequences the problem asks about |
| Representation of 0.1 | 1 | The single precision bit pattern for 0.1, the exact decimal value that pattern stands for, and a sentence on why they differ |

The textbook questions are from Patterson and Hennessy. For the 0.1 question: what is the IEEE 754 single precision representation for 0.1, and what is the actual value of that binary representation?

Hints:

- **3.9:** Put the operands in the requested format first. Do the arithmetic digit by digit in that base, and say whether the result fits.
- **3.13:** Normalize to `1.xxxx` times 2 to the power `e` before you touch the fields. Add the bias to get the stored exponent, and round the fraction to the mantissa bits you have.
- **3.18:** Work one field at a time: the sign bit, the exponent (the normalized power of two plus the bias), and the mantissa (the bits after the implicit 1). Check the bias against the exponent width.
- **3.21:** The same 32 bits mean different things under different readings. Decode once per reading (integer, instruction, floating point). For floating point, undo the bias and put back the implicit 1.
- **3.23:** After converting, compare the nearest representable values. The gap between them is the accuracy you lose.
- **0.1:** The binary fraction repeats forever. Carry it a few bits past the 23-bit mantissa so you can round correctly, then convert the stored pattern back to decimal.

## Quick Check

Optional. A checker script runs `make run` in your folder and feeds it the sign, exponent and mantissa in binary, then compares the last line your program prints with the values in the self-check. Save [floatingpoint_check.py]({{ site.baseurl }}/files/tests/floatingpoint_check.py) in your folder and run:

```
python3 floatingpoint_check.py .
```

It prints `ok` for each value it passes and `FAIL` with the expected and actual values for each one it does not. It reads the last line, so print the decimal value there, with the digits after the point (`1.0`, not `1`). If your program reads its input or prints its answer differently, edit the two adapter functions at the top of the checker (`start` and `read`); the defaults are the convention used here. It never changes your files.

## What to Turn In

Upload one zip file to Canvas with:

- your source file(s) for single and double precision
- a file named `Makefile`
- a readme (text, Markdown or PDF) with your approach, how to build and run, your textbook answers and your answer for 0.1

Name the other files clearly and use one convention throughout. Leave out compiled programs, object files, build folders, IDE or operating system files, virtual environments, old copies, and anything secret or personal. The first draft goes in the same way, with whatever works by its due date.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit. The first draft is scored 1 to 3 in each of its rows, and the final rubric asks how you used that feedback.

## Self-Check

- The bit pattern for `1.0` (sign 0, exponent `01111111`, mantissa all zeros) prints `1.0`.
- The pattern for `-2.0` prints `-2.0`.
- Your double precision version gives the same answers as the single precision one for values both can store exactly.
- `make` builds and runs from a fresh copy of the folder.
- Each textbook answer shows its steps.
