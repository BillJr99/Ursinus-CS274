---
layout: assignment
permalink: /Assignments/FloatingPoint
title: "CS274: Computer Architecture - Floating Point Bit Fields"


info:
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
      - description: "Submitted on time and documented"
        one: "Late, or no notes on the code."
        two: "On time, with some comments or a short readme that is incomplete."
        three: "On time, with comments and a short readme on how to build and run."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or unnamed."
        two: "The files are present, but names (against the assignment, or a consistent convention of your choosing) or layout are unclear."
        three: "The needed files are present, named as the assignment specifies (or with a clear, consistent convention of your choosing), and in a clean folder with no extras."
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
    - weight: 12
      description: "Decode a double precision value"
      preemerging: "The decoding is wrong or missing"
      beginning: "The decoding is correct only for simple patterns"
      progressing: "The decoding is correct except for one step (for example, using 127 as the bias)"
      proficient: "The program uses the double bias of 1023 and the 52-bit fraction, and prints correct decimals for several patterns"
    - weight: 4
      description: "Special values"
      preemerging: "None are addressed"
      beginning: "One is handled or documented"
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
      preemerging: "Not answered"
      beginning: "The work is shown but the result is wrong"
      progressing: "The result is correct but steps are missing"
      proficient: "The arithmetic is done in the requested representation, with intermediate values and any overflow noted"
    - weight: 4
      description: "Textbook question 3.13"
      preemerging: "Not answered"
      beginning: "The work is shown but the result is wrong"
      progressing: "The result is correct but steps are missing"
      proficient: "Each step of the computation is shown, not just the final value"
    - weight: 4
      description: "Textbook question 3.18"
      preemerging: "Not answered"
      beginning: "The fields are shown but wrong"
      progressing: "The result is correct but a field is not identified"
      proficient: "The value is converted to the requested IEEE format with the sign, biased exponent, and mantissa identified"
    - weight: 4
      description: "Textbook question 3.21"
      preemerging: "Not answered"
      beginning: "One reading is correct"
      progressing: "Two of three readings are correct"
      proficient: "The pattern is interpreted under each requested reading, with work for each"
    - weight: 4
      description: "Textbook question 3.23"
      preemerging: "Not answered"
      beginning: "The conversion is partly wrong"
      progressing: "The conversion is correct but the accuracy statement is missing"
      proficient: "The conversion is shown with a statement of rounding and accuracy consequences"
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
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each decoding step is commented (bias, implicit 1, fraction), and the readme describes your approach, how to build and run with make, the textbook answers, and the 0.1 question; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s) for single and double precision, the Makefile, and the readme with the textbook answers and the 0.1 answer"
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
      proficient: "Single and double precision code are separate functions or files, in order, with the readme sections in the order of the page"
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

### Purpose

This assignment develops your working knowledge of the IEEE 754 floating point standard by having you reconstruct decimal values from their sign, exponent, and mantissa fields by hand and in code.  Decoding the bias, the implicit leading 1, and the fractional place values makes concrete why floating point arithmetic rounds the way it does, which we build on in our study of computer arithmetic hardware.

Recall the C program to extract the IEEE bit fields from an IEEE 754 `float` data type, shown below:

<iframe height="500px" width="100%" src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS274%2Fgh-pages%2Ffiles%2Freplit%2FFloatingPointStandard.zip&title=Floating%20Point%20Standard" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>


### Task

In this assignment, you will write a program to prompt the user for the sign, mantissa, and exponent of an IEEE 754 single precision floating point value (in binary).  Using the IEEE 754 standard, calculate the decimal value of this float.

Repeat this process for an IEEE 754 double precision floating point value.  Instead of an `int`, you can declare the mantissa as a `long int` to enable the additional bit storage.

You may use C, C++, Java, or Python for your solution, but be sure to include a Makefile that compiles and runs the program(s).

## What to Turn In

- **Files:** the source file(s) for single and double precision, a `Makefile`, and a readme with your approach, how to build and run it with `make`, your textbook answers, and your answer to the 0.1 question.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** compiled programs, object files, the build directory, IDE or OS files such as `.DS_Store` or `.vscode`, virtual environments, and old copies of your work, and no secrets, passwords, or personal data.
- The first draft is turned in the same way, with whatever you have working by its due date.

### Written Questions: Points and Hints

The Writeup, Textbook Questions, and Submission criterion is worth 10 points, allocated as follows:

| Item | Points | A complete answer shows... |
| ---- | ------ | -------------------------- |
| Readme writeup | 4 | A description of your decoding approach and how to build and run your program(s) via the Makefile |
| Textbook Question 3.9 | 1 | The arithmetic carried out in the requested representation, with intermediate values and any overflow noted |
| Textbook Question 3.13 | 1 | Each step of the computation shown, not just the final bit pattern or value |
| Textbook Question 3.18 | 1 | The value converted to the requested IEEE format, with the sign, biased exponent, and mantissa fields identified separately |
| Textbook Question 3.21 | 1 | The bit pattern interpreted under each requested reading, with the work for each interpretation |
| Textbook Question 3.23 | 1 | The conversion and a statement of the rounding/accuracy consequences the problem asks about |
| IEEE 754 representation of 0.1 | 1 | The single precision bit pattern for 0.1, the exact decimal value that pattern actually represents, and a sentence on why they differ |

**Hints**

* **3.9:** Set up the operands in the requested format first, then perform the arithmetic digit-by-digit in that base; state explicitly whether the result fits in the given number of bits.
* **3.13:** Convert to binary scientific notation (normalize to 1.xxxx times 2^e) before touching the fields; then apply the bias to get the stored exponent and truncate/round the fraction to the available mantissa bits.
* **3.18:** Work field by field: sign bit from the value's sign, exponent from the normalized power of two plus the bias, mantissa from the bits after the implicit leading 1.  Double-check your bias against the format's exponent width.
* **3.21:** The same 32 bits mean different things under different interpretations; decode the pattern once per requested reading (integer, instruction, floating point), and for the floating point reading undo the bias and re-attach the implicit 1.
* **3.23:** After converting, compare the exactly representable neighbor values; the gap between them tells you how much accuracy is lost and connects to your program's output.
* **0.1 question:** 0.1 has an infinitely repeating binary fraction; carry the expansion a few bits past the 23-bit mantissa so you can round correctly, then convert the stored pattern back to decimal to see the exact value your program would report.
