---
layout: assignment
permalink: /Assignments/MIPSProgramming
title: "CS274: Computer Architecture - MIPS Programming"


info:
  purpose: "This is your first complete MIPS program. You manage registers by hand, build a loop out of branches, and talk to the user through syscalls. Later we build the datapath that runs instructions like these, so it helps to write them yourself first."
  tilt:
    task: "Write a MIPS program that reads x and y, computes x to the power y with a loop, and prints the result. Add a memory layout sketch, three textbook questions and two address conversions to your readme."
    criteria: "I look for a program that matches the algorithm and gives correct answers (including y = 0), a correct memory sketch, and complete written answers. The rubric below lists every item."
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
      - description: "Submitted on time"
        one: "Submitted two or more days late, or not at all."
        two: "Submitted up to one day late."
        three: "Submitted on or before the due date and time."
      - description: "Documentation"
        one: "No comments."
        two: "Some comments or a short readme that is incomplete."
        three: "Comments and a short readme on how to run it."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or hard to tell apart by name."
        two: "The files are present, but the names or the layout are unclear."
        three: "The needed files are present, named as the assignment says (or by a clear convention you use consistently), and in a clean folder with no extras."
  rubric:
    - weight: 6
      description: "Prompt for and read x and y"
      preemerging: "No input is read"
      beginning: "Only one value is read, or one is hard-coded"
      progressing: "Both values are read but one prompt is missing"
      proficient: "The program prompts with syscall 4 and reads x and y with syscall 5 into separate registers"
    - weight: 13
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
      preemerging: "You did not answer it"
      beginning: "The translation has an error"
      progressing: "The translation is correct but comments are missing"
      proficient: "The C statement is translated to MIPS with each line commented and register choices stated"
    - weight: 4
      description: "Textbook question 2.2"
      preemerging: "You did not answer it"
      beginning: "The C has an error"
      progressing: "The C is correct but roles are not identified"
      proficient: "The MIPS sequence is translated back to C with each register's role identified"
    - weight: 4
      description: "Textbook question 2.3"
      preemerging: "You did not answer it"
      beginning: "The translation has an error"
      progressing: "The translation is correct but comments are missing"
      proficient: "A working MIPS translation with each line commented and constants handled correctly"
    - weight: 6
      description: "Address conversion question A"
      preemerging: "You did not answer it"
      beginning: "The offset is computed but the sign or the units are wrong"
      progressing: "The answer is correct but the check is missing"
      proficient: "The branch immediate is derived step by step (PC + 4, byte and word offset, 16-bit two's complement) and the target is recomputed as a check"
    - weight: 6
      description: "Address conversion question B"
      preemerging: "You did not answer it"
      beginning: "The field is derived but the opcode or the shift is wrong"
      progressing: "The encoding is correct but the target is not rebuilt"
      proficient: "The j instruction is encoded with the 26-bit field derived by dividing the target by 4, and the 32-bit target is rebuilt"
    - weight: 4
      description: "Testing evidence"
      preemerging: "No testing is shown"
      beginning: "Tests are mentioned but not recorded"
      progressing: "Tests are listed but without expected values"
      proficient: "The readme lists several small (x, y) pairs (including y = 0) with the program's output and the expected result"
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
      proficient: "Comments describe each block of the program (prompt, loop, print, exit), and the readme describes your solution and holds the memory layout sketch, textbook answers, and address conversions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme with the sketch, the textbook answers, and the two address conversion answers"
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
      proficient: "The program runs in order prompt, read, loop, print, exit, and the readme sections follow the order of the page"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
    - weight: 10
      description: "Revision from the first draft"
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

## What to Do

Plan on a first draft by its due date, then the finished program and readme by the final due date.

1. Write the algorithm in C on paper first. This is the loop we will translate:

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

2. Choose a register for `x`, `y`, `result` and `i`, and write the choices in a comment at the top of your `.asm` file.
3. Prompt for `x` and `y` and read them with syscalls. Print a label and the result with syscalls too.
4. Write the loop with a branch that exits when `i > y` and a jump back to the top. Use the pseudoinstruction `mul` to multiply. Products overflow a 32-bit register quickly, so test with small values.
5. Run it on pairs whose answers you can check by hand, such as `2 ^ 3 = 8`. Include `y = 0`, which should give `1`.
6. In your readme, describe your solution and add the memory layout sketch (below).
7. Answer the three textbook questions (2.1, 2.2, 2.3) and the two address conversions (below) in your readme.

### Memory Layout Sketch

Sketch where your program lives in the MIPS memory map: the text segment (your code) starts at `0x00400000`, static data (your `.asciiz` prompts) at `0x10010000`, and the stack grows down from `0x7FFFFFFC`. Show the heap too, and mark where `main` and each of your prompt labels sit. An ASCII drawing or a photo of a hand drawing is fine. The simulator's text and data windows show the real addresses.

Here is a worked example for a program with one string, `hello: .asciiz "Hello!"`, and its code at `main:`:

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

### Written Questions

Each question is worth 3 points, except the readme and sketch, which together are worth 5. A complete answer shows:

| Item | A complete answer shows |
| ---- | ----------------------- |
| Readme and sketch (5) | Your solution described, and the sketch with all four segments, the three anchor addresses and your own labels |
| Question 2.1 (3) | The C statement translated to MIPS, each line commented, with your register choices stated |
| Question 2.2 (3) | The MIPS sequence translated back to one C statement, with the role of each register |
| Question 2.3 (3) | A working MIPS translation of the C code, each line commented, with constants and immediates handled correctly |
| Address Conversion A (3) | The branch offset worked step by step (PC + 4, byte offset, word offset, 16-bit two's complement), then the target recomputed as a check |
| Address Conversion B (3) | The jump field (target / 4), the assembled 32-bit word, and the target rebuilt from it |

Hints:

- **2.1:** Translate directly, using the registers the problem gives. Use one operation per instruction and a temporary register for the middle of an expression.
- **2.2:** Work backward. Write what each instruction does to its registers, then collapse the sequence into one C assignment.
- **2.3:** Map each C variable to its register before you write any code. `addi` sign-extends its constant. Comment each line with the C operation it does.
- **Address Conversion A:** The stored immediate is `(target - (PC + 4)) / 4`. The target is behind the branch, so expect a negative number: write it in 16-bit two's complement (invert, add one). Check by sign-extending, multiplying by 4 and adding to PC + 4. The [Machine Language activity](../Activities/MachineLanguage) works the same steps.
- **Address Conversion B:** The jump field is the target divided by 4 (the two low bits are always zero), kept to 26 bits. The word is the opcode in bits 31-26 followed by the field. The processor rebuilds the target by shifting the field left 2 and adding bits 31-28 of PC + 4.

## Quick Check

A checker script runs your program with the command-line SPIM simulator and checks the pairs from the self-check: `2 3` gives `8`, `5 1` gives `5`, and `7 0` gives `1`. Save [mipsprogramming_check.py]({{ site.baseurl }}/files/tests/mipsprogramming_check.py) beside your `.asm` file, install SPIM, then run:

```
python3 mipsprogramming_check.py your_program.asm
```

It prints `ok` for each pair it passes and `FAIL` with the expected and actual values for each pair it does not. It reads the last number your program prints, so print the result with syscall 1. It never changes your file. If you use MARS or another simulator from the readings, run the same pairs by hand and compare the answers.

## What to Turn In

Upload to Canvas one zip file, or the two files below in the same submission:

- your `.asm` file
- a readme with your solution description, the memory layout sketch, your textbook answers and your two address conversions

Name the files clearly and use one convention throughout. Leave out simulator output, IDE or operating system files, old copies, and anything secret or personal. The first draft goes in the same way, with whatever works by its due date.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit. The first draft is scored 1 to 3 in each of its rows, and the final rubric asks how you used that feedback.

## Self-Check

- `2 3` prints `8`, `5 1` prints `5` and `7 0` prints `1`.
- Your register choices are in a comment at the top, and every line of the loop has a comment.
- The sketch names `main` and each prompt label with an address.
- You showed the arithmetic for both address conversions, not just the answers.
