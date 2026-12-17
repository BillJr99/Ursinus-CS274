---
layout: assignment
permalink: /Assignments/MIPSProgramming
title: "CS274: Computer Architecture - MIPS Programming"


info:
  coursenum: CS274
  points: 100
  goals:
    - To read, write, and execute a MIPS Assembly Language Program
    - To implement an algorithm in MIPS assembly

  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan lists some steps but not the registers or how you will test them."
        three: "A plan covers the registers, the loop, and how you will test several (x, y) pairs."
      - description: "Working start"
        one: "Little or no code assembles."
        two: "The program assembles and reads input, but the loop does not run yet."
        three: "The program reads x and y and computes at least one power in the simulator, and you can show it."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or blocker is described, but not what you tried."
        three: "Specific questions about what is hard, with what you already tried."
      - description: "Submitted on time and documented"
        one: "Late, or no comments."
        two: "On time, with some comments or a short readme that is incomplete."
        three: "On time, with comments and a short readme on how to run it."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or unnamed."
        two: "The files are present, but names (against the assignment, or a consistent convention of your choosing) or layout are unclear."
        three: "The needed files are present, named as the assignment specifies (or with a clear, consistent convention of your choosing), and in a clean folder with no extras."
  rubric:
    - weight: 6
      description: "Prompt for and read x and y"
      preemerging: "No input is read"
      beginning: "Only one value is read, or one is hard-coded"
      progressing: "Both values are read but one prompt is missing"
      proficient: "The program prompts with syscall 4 and reads x and y with syscall 5 into separate registers"
    - weight: 14
      description: "Iterative power loop"
      preemerging: "There is no working loop"
      beginning: "The loop runs only for fixed values or does not terminate for some inputs"
      progressing: "The loop works for most pairs but is off by one in the count"
      proficient: "The loop multiplies the result by x once per pass, counts y down (or up), uses branches and labels correctly, and gives correct powers for several (x, y) pairs"
    - weight: 6
      description: "Edge cases"
      preemerging: "None are correct"
      beginning: "One or two are correct"
      progressing: "Three of these are correct"
      proficient: "y = 0 gives 1, y = 1 gives x, x = 0 gives 0, and 1 raised to any power gives 1"
    - weight: 4
      description: "Result printed and clean exit"
      preemerging: "Nothing is printed"
      beginning: "The wrong register is printed"
      progressing: "The result prints but there is no clean exit"
      proficient: "The result prints with syscall 1 and the program ends with syscall 10"
    - weight: 6
      description: "Memory layout sketch"
      preemerging: "No sketch is included"
      beginning: "Some segments or addresses are shown"
      progressing: "All four segments and addresses are shown but your labels are missing"
      proficient: "The sketch shows text at 0x00400000, data at 0x10010000, the heap growing up, and the stack growing down, with your own labels placed"
    - weight: 4
      description: "Textbook question 2.1"
      preemerging: "Not answered"
      beginning: "The translation has an error"
      progressing: "The translation is correct but comments are missing"
      proficient: "The C statement is translated to MIPS with each line commented and register choices stated"
    - weight: 4
      description: "Textbook question 2.2"
      preemerging: "Not answered"
      beginning: "The C has an error"
      progressing: "The C is correct but roles are not identified"
      proficient: "The MIPS sequence is translated back to C with each register's role identified"
    - weight: 4
      description: "Textbook question 2.3"
      preemerging: "Not answered"
      beginning: "The translation has an error"
      progressing: "The translation is correct but comments are missing"
      proficient: "A working MIPS translation with each line commented and constants handled correctly"
    - weight: 6
      description: "Address conversion question A"
      preemerging: "Not answered"
      beginning: "The offset is computed but the sign or the units are wrong"
      progressing: "The answer is correct but the check is missing"
      proficient: "The branch immediate is derived step by step (PC + 4, byte and word offset, 16-bit two's complement) and the target is recomputed as a check"
    - weight: 6
      description: "Address conversion question B"
      preemerging: "Not answered"
      beginning: "The field is derived but the opcode or the shift is wrong"
      progressing: "The encoding is correct but the target is not rebuilt"
      proficient: "The j instruction is encoded with the 26-bit field derived by dividing the target by 4, and the 32-bit target is rebuilt"
    - weight: 4
      description: "Testing evidence"
      preemerging: "No testing is shown"
      beginning: "Tests are mentioned but not recorded"
      progressing: "Tests are listed but without expected values"
      proficient: "The readme lists several small (x, y) pairs (including y = 0) with the program's output and the expected result"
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
      proficient: "Comments describe each block of the program (prompt, loop, print, exit), and the readme describes your solution and holds the memory layout sketch, textbook answers, and address conversions; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme with the sketch, the textbook answers, and the two address conversion answers"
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
      proficient: "The program runs in order prompt, read, loop, print, exit, and the readme sections follow the order of the page"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
    - weight: 10
      description: "Use of first-draft feedback"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
  questions:
    - Patterson and Hennessy Textbook Question 2.1
    - Patterson and Hennessy Textbook Question 2.2
    - Patterson and Hennessy Textbook Question 2.3
    - "Address Conversion Question A: a beq instruction at address 0x00400020 must branch back to a label at address 0x00400008.  Show, step by step, the 16-bit immediate field the assembler stores, and verify your answer by recomputing the target from PC + 4 and your immediate."
    - "Address Conversion Question B: encode the instruction j 0x00400024 as a 32-bit machine word (the opcode for j is 2).  Show how the 26-bit address field is derived from the target, and how the processor reconstructs the full 32-bit target address from the field."

  readings:
    - rlink: https://makefiletutorial.com/
      rtitle: Makefile Tutorial by Example
    - rlink: https://www.gnu.org/software/make/manual/html_node/Introduction.html
      rtitle: "GNU Make Manual: Introduction"
    - rlink: https://docs.python.org/3/library/unittest.html
      rtitle: "<code>unittest</code>: Unit Testing Framework in Python (useful for scripting checks of your program's outputs)"

tags:
  - mips
  - programming
  - iteration

---

### Purpose

This assignment gives you your first end-to-end experience writing, assembling, and running a MIPS assembly program: managing registers by hand, structuring a loop with branches, and interacting with the user through syscalls.  These skills underpin everything that follows in the course, because we will later build the very datapath and control hardware that executes instructions like these.

### Task

In this assignment, you will write a MIPS program that raises a value `x` to the power of `y`, according to the iterative algorithm given below.

```c
int power(int x, int y)
{
    int result = 1;
    for (int i = 1; i <= y; i++) {
        result = result * x;
    }
    return result;
}
```

Prompt the user for values of `x` and `y`, and print the result to the console using system calls.

You can use the pseudoinstruction `mul` as an R-type instruction to multiply two values together.  Multiplication can quickly overflow a 32-bit register, and although we will learn later how to deal with this, you can simply use small input values for `x` and `y` for now.

### Memory Layout Sketch

In your readme, include a sketch of your program's memory layout in the MIPS memory map.  Show where the text segment (your code), the data segment (your string literals and prompts declared with `.data`/`.asciiz`), the heap, and the stack live.  Label the approximate starting addresses: the text segment starts at `0x00400000`, static data starts at `0x10010000`, and the stack grows downward from `0x7FFFFFFC`.  Mark where your own labels (your `main` code and each of your `.asciiz` prompts) live within those segments.  An ASCII sketch in the readme is perfectly fine; a photographed hand drawing is fine too.

Here is a fully worked example for a small hello-world-style program with one prompt string `hello: .asciiz "Hello!"` and its code at `main:`:

```
High addresses
0x7FFFFFFC  +----------------------------+
            |   Stack ($sp starts here,  |
            |   grows DOWNWARD)          |
            |            |               |
            |            v               |
            ~                            ~
            |            ^               |
            |            |               |
            |   Heap (grows UPWARD,      |
            |   from sbrk/syscall 9)     |
0x10040000  +----------------------------+
            |   Static Data Segment      |
0x10010000  |   hello: .asciiz "Hello!"  |  <-- my label 'hello' is the first
            +----------------------------+      thing in .data, at 0x10010000
            |   Text Segment (code)      |
            |     ...                    |
            |     syscall                |
            |     la $a0, hello          |
0x00400000  |   main: li $v0, 4          |  <-- my label 'main' at 0x00400000
            +----------------------------+
            |   Reserved                 |
0x00000000  +----------------------------+
Low addresses
```

Your sketch should do the same for *your* program: same segments and addresses, but with your own labels marked where they actually live (you can confirm the addresses in the simulator's data and text segment windows).  This sketch is assessed as part of the Writeup, Textbook Questions, and Submission rubric criterion.

## What to Turn In

- **Files:** your `.asm` source file and a readme with a description of your solution, the memory layout sketch, your textbook answers, and your two address conversion answers.
- **Where and format:** Upload one submission in Canvas, as a single zip file. You may instead upload the `.asm` file and the readme as two separate files in the same submission. The sketch can be a photo or an ASCII drawing placed in the readme.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
- The first draft is turned in the same way, with whatever you have working by its due date.

### Written Questions: Points and Hints

The Writeup, Textbook Questions, and Submission criterion is worth 20 points, allocated as follows:

| Item | Points | A complete answer shows... |
| ---- | ------ | -------------------------- |
| Readme writeup and memory layout sketch | 5 | A description of your solution, plus the memory layout sketch with all four segments, the three anchor addresses, and your own labels marked |
| Textbook Question 2.1 | 3 | The C statement translated to MIPS, each line commented, with register choices stated |
| Textbook Question 2.2 | 3 | The MIPS sequence translated back to a C statement, with the role of each register identified |
| Textbook Question 2.3 | 3 | A working MIPS translation of the C code, each line commented, with correct handling of any constants/immediates |
| Address Conversion Question A | 3 | The branch offset arithmetic shown step by step (PC + 4, byte offset, word offset, 16-bit two's complement), with the target recomputed as a check |
| Address Conversion Question B | 3 | The jump field derivation shown (target / 4), the assembled 32-bit word, and the pseudo-direct reconstruction of the target |

**Hints**

* **2.1:** Translate the C statement directly, respecting the register mappings given in the problem.  Break compound expressions into one operation per instruction, and use a temporary register for the intermediate value.
* **2.2:** Work backward: annotate what each instruction does to its registers, then collapse the sequence into a single C assignment.  Keep track of which register corresponds to which C variable per the problem's stated conventions.
* **2.3:** As in 2.1, map each C variable to its assigned register before writing any code.  Watch the signed immediates (`addi` sign-extends its constant), and comment each line with the C-level operation it performs.
* **Address Conversion A:** The stored immediate is `(target - (PC + 4)) / 4`, in words.  Since the target is *behind* the branch, expect a negative offset -- convert it to 16-bit two's complement (invert and add one), then check yourself by sign-extending, multiplying by 4, and adding back to PC + 4.  The worked examples in the [Machine Language activity](../Activities/MachineLanguage) follow exactly these steps.
* **Address Conversion B:** The jump field is the target address divided by 4 (dropping the two always-zero low bits), kept to 26 bits.  The machine word is the opcode in bits 31-26 followed by the field; the processor rebuilds the target by shifting the field left 2 and prepending bits 31-28 of PC + 4.

### Testing Your Work

Before you submit, test your program the way the rubric will: run it in the simulator on several small `(x, y)` pairs whose answers you can verify by hand, and be sure to include the edge case `y = 0` (the result should be 1).  If you find yourself re-running the same cases repeatedly, consider scripting your checks or driving the simulator from a Makefile target -- see the Makefile and unit testing readings above, which we will lean on heavily in the upcoming C assignments.
