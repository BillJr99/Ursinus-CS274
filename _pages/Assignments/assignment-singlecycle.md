---
layout: assignment
permalink: /Assignments/SingleCycle
title: "CS274: Computer Architecture - Single Cycle Datapath and Control"


info:
  coursenum: CS274
  points: 100
  goals:
    - To manipulate the single cycle datapath and control signals of the MIPS architecture
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan lists some components but not how they connect or how you will test them."
        three: "A plan lists the components, their inputs and outputs, and how you will test each one."
      - description: "Working start"
        one: "Little or no code runs."
        two: "Some components exist (for example, the register file), but nothing runs end to end."
        three: "The simulator runs one instruction (for example, add) through the components and you can show it."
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
      description: "Read the assembly program from a text file"
      preemerging: "The program is hard-coded"
      beginning: "Parsing works only for a fixed program"
      progressing: "Parsing works for most lines but fails on one format (for example, offsets in lw and sw)"
      proficient: "The simulator reads a program from a text file in the page's format and parses each line into an instruction and operands"
    - weight: 4
      description: "Register file and memory arrays"
      preemerging: "Neither array is modeled"
      beginning: "Only one array is modeled"
      progressing: "Both exist but one is read or written directly without a function"
      proficient: "A 32-register array and a memory array are created, initialized, and read and written through functions"
    - weight: 8
      description: "Control unit"
      preemerging: "The control unit is missing"
      beginning: "The control values are correct for two or three instructions"
      progressing: "The control values are correct for four of the five instructions"
      proficient: "A control unit sets RegDst, RegWrite, ALUSrc, ALUOp, MemRead, MemWrite, MemtoReg, and Branch correctly for each supported opcode"
    - weight: 6
      description: "ALU and add and sub"
      preemerging: "Neither works"
      beginning: "Both execute but with a wrong destination or operand"
      progressing: "add works and sub fails (or the reverse)"
      proficient: "The ALU supports add, sub, and the compare for beq, and add and sub execute correctly, writing the result to the destination register"
    - weight: 8
      description: "lw and sw"
      preemerging: "Neither works"
      beginning: "The address is computed but memory is not accessed"
      progressing: "lw works and sw fails (or the reverse)"
      proficient: "lw and sw compute the address from the base and sign-extended offset and read or write memory, with lw writing the register file"
    - weight: 8
      description: "beq and the PC update"
      preemerging: "beq does not work"
      beginning: "The branch decision is right but the target is wrong"
      progressing: "The taken branch works but the not taken path is wrong"
      proficient: "beq compares registers, and the PC becomes PC + 4 + offset * 4 when taken and PC + 4 otherwise, with correct results for taken and not taken"
    - weight: 6
      description: "Unit tests for ALU, control, and register file"
      preemerging: "There are no unit tests"
      beginning: "One component is tested"
      progressing: "Two of three components are tested"
      proficient: "Each component has asserts (for example, the control unit's expected signals per opcode), and all tests pass"
    - weight: 4
      description: "Makefile and make test"
      preemerging: "There is no Makefile"
      beginning: "The Makefile needs manual edits"
      progressing: "The Makefile builds and runs but has no test target"
      proficient: "The Makefile builds and runs a short sample program, and make test runs the tests"
    - weight: 3
      description: "Textbook question 4.1"
      preemerging: "Not answered"
      beginning: "Some subparts are right, with little reasoning"
      progressing: "Most subparts are right"
      proficient: "Each subpart is answered with signal values and widths, with reasoning"
    - weight: 3
      description: "Textbook question 4.2"
      preemerging: "Not answered"
      beginning: "The trace has several wrong values"
      progressing: "The trace is correct but one value is missing"
      proficient: "The instruction is traced and the value on each requested wire is stated"
    - weight: 3
      description: "Textbook question 4.4"
      preemerging: "Not answered"
      beginning: "Some are right with weak reasoning"
      progressing: "Most scenarios are right"
      proficient: "For each fault, which instructions still work and which break is stated and justified by the blocks and lines involved"
    - weight: 3
      description: "Textbook question 4.5"
      preemerging: "Not answered"
      beginning: "The table has several errors"
      progressing: "The table is correct but X values are unexplained"
      proficient: "The control signal table is re-derived for the modified datapath, with X values justified"
    - weight: 4
      description: "Textbook question 4.6"
      preemerging: "Not answered"
      beginning: "The sums contain an error"
      progressing: "The sums are correct but the critical path is not named"
      proficient: "Latency is summed along each instruction's path with arithmetic shown, and the critical path and clock period are named"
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
      beginning: "Documentation is thin: the component comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the component comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each component (ALU, control, register file, memory) has a comment describing its inputs and outputs, and the readme describes the structure, how to build, run, and test with make, an example run with its register and memory state, and the textbook answers; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the simulator source, the unit test file(s), the Makefile, a sample input program, and the readme with the textbook answers"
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
      proficient: "Components are separate files or classes and the main loop wires them in datapath order (fetch, decode, execute, memory, write back)"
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
  readings:
    - rlink: ../Activities/MIPSSingleCycle
      rtitle: MIPS Single Cycle Activity
    - rlink: https://makefiletutorial.com/
      rtitle: Makefile Tutorial by Example
    - rlink: https://www.gnu.org/software/make/manual/html_node/Introduction.html
      rtitle: "GNU Make Manual: Introduction"
    - rlink: https://www.gnu.org/software/libc/manual/html_node/Consistency-Checking.html
      rtitle: "Unit Testing in C with <code>assert.h</code>"
    - rlink: https://docs.python.org/3/library/unittest.html
      rtitle: "<code>unittest</code>: Unit Testing Framework in Python (if you choose Python)"

  questions:
    - Patterson and Hennessy Textbook Question 4.1
    - Patterson and Hennessy Textbook Question 4.2
    - Patterson and Hennessy Textbook Question 4.4
    - Patterson and Hennessy Textbook Question 4.5
    - Patterson and Hennessy Textbook Question 4.6

tags:
  - mips
  - singlecycle

---

### Purpose

This assignment asks you to build in software the machine we have been drawing on the board: the MIPS single cycle datapath and its control unit.  Deciding how each instruction flows through the register file, ALU, and memory -- and which control signals steer it -- cements how hardware executes the assembly you wrote earlier in the course, and sets up our study of pipelining, where this same datapath is split into stages.

### Task

In this assignment, you will simulate the datapath and control of the MIPS single cycle architecture in a programming language of your choice.  You may use arrays to simulate the register units and memory.

Read a MIPS assembly program from a text file, in this format:

```mips
add $t1, $t2, $t3
beq $t1, $t2, Label
Label: lw $t5, 0($sp)
```

You should support the `add`, `sub`, `beq`, `lw`, and `sw` instructions.  You may support more if you would like to test your program.

### Testing Your Work

Unit test the datapath components in isolation before wiring them together: your ALU, your control unit (given an opcode, assert the expected signal values from the control truth table), and your register file are each a few asserts away from confidence (see the unit testing readings above).  Automate the build and a sample simulation run with a Makefile -- a `make test` target that runs a short assembly file and checks the final register values will catch regressions as you add instructions.

## What to Turn In

- **Files:** your simulator source, your unit tests, a `Makefile`, a sample input program, and a readme with the structure of your design, how to build, run, and test with `make`, an example run showing register and memory state, and your textbook answers.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** compiled programs, object files, the build directory, IDE or OS files such as `.DS_Store` or `.vscode`, virtual environments, and old copies of your work, and no secrets, passwords, or personal data.
- The first draft is turned in the same way, with whatever you have working by its due date.

### Written Questions: Points and Hints

The Writeup, Textbook Questions, and Submission criterion is worth 20 points, allocated as follows:

| Item | Points | A complete answer shows... |
| ---- | ------ | -------------------------- |
| Readme writeup | 5 | A description of your simulator's structure, how to build and run it via the Makefile, and an example program with its resulting register/memory state |
| Textbook Question 4.1 | 3 | Each subpart answered with the specific datapath signal values and widths identified, with reasoning |
| Textbook Question 4.2 | 3 | The instruction's effect traced through the datapath, stating the value carried on each requested wire/signal |
| Textbook Question 4.4 | 3 | For each fault or scenario given, which instructions still work and which break, justified by the datapath blocks and control lines involved |
| Textbook Question 4.5 | 3 | The requested datapath/control analysis with each control signal's value stated and defended |
| Textbook Question 4.6 | 3 | The latency computed along each relevant path (instruction memory, register file, ALU, data memory, muxes), with the arithmetic shown and the critical path identified |

**Hints**

* **General approach for all of these:** start from the single cycle datapath figure and, for the instruction or scenario in question, trace left to right -- PC, instruction memory, register file, sign extension, ALU, data memory, write-back mux -- writing down each control signal's value as you pass it.  Your simulator is doing exactly this, so the questions and the program check each other.
* **4.1:** Read the given logic carefully and answer in terms of bit widths and signal values; most subparts follow directly from which fields of the instruction word feed which datapath inputs.
* **4.2:** Identify the instruction's type (R-type, load/store, branch) first; that determines every mux setting, and the requested values fall out of tracing the operands through the datapath.
* **4.4:** For each fault, ask which instructions actually use the affected block or control line; an instruction that never exercises the broken element still works.  Organize your answer instruction-by-instruction (add/sub, lw, sw, beq).
* **4.5:** Determine what the modified or described datapath does to each instruction class by re-deriving the control signal table for it; state each signal as 0, 1, or X (don't care) and justify the X's.
* **4.6:** Sum the component latencies along each candidate path for each instruction type; lw usually exercises the longest path (instruction memory, register file, ALU, data memory, write-back).  The clock period is set by the slowest instruction's path -- show that comparison explicitly.
