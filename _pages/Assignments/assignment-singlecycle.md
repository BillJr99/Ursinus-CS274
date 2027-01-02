---
layout: assignment
permalink: /Assignments/SingleCycle
title: "CS274: Computer Architecture - Single Cycle Datapath and Control"


info:
  purpose: "In class we drew the MIPS single cycle datapath on the board. Here you build it in software. Deciding how each instruction flows through the register file, the ALU and memory, and which control signals steer it, shows how hardware runs the assembly you already wrote. It also sets up pipelining, where this same datapath is split into stages."
  tilt:
    task: "Write a program that reads a MIPS assembly file and simulates the single cycle datapath and control for add, sub, beq, lw and sw. Add unit tests, a Makefile and answers to five textbook questions."
    criteria: "I look for correct control signals and results for each instruction, tests of each component, a Makefile that builds, runs and tests, and written answers that show each step. The rubric below lists every item."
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
      preemerging: "You did not answer it"
      beginning: "Some subparts are right, with little reasoning"
      progressing: "Most subparts are right"
      proficient: "Each subpart is answered with signal values and widths, with reasoning"
    - weight: 3
      description: "Textbook question 4.2"
      preemerging: "You did not answer it"
      beginning: "The trace has several wrong values"
      progressing: "The trace is correct but one value is missing"
      proficient: "The instruction is traced and the value on each requested wire is stated"
    - weight: 3
      description: "Textbook question 4.4"
      preemerging: "You did not answer it"
      beginning: "Some are right with weak reasoning"
      progressing: "Most scenarios are right"
      proficient: "For each fault, which instructions still work and which break is stated and justified by the blocks and lines involved"
    - weight: 3
      description: "Textbook question 4.5"
      preemerging: "You did not answer it"
      beginning: "The table has several errors"
      progressing: "The table is correct but X values are unexplained"
      proficient: "The control signal table is re-derived for the modified datapath, with X values justified"
    - weight: 4
      description: "Textbook question 4.6"
      preemerging: "You did not answer it"
      beginning: "The sums contain an error"
      progressing: "The sums are correct but the critical path is not named"
      proficient: "Latency is summed along each instruction's path with arithmetic shown, and the critical path and clock period are named"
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
      beginning: "Documentation is thin: the component comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the component comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each component (ALU, control, register file, memory) has a comment describing its inputs and outputs, and the readme describes the structure, how to build, run, and test with make, an example run with its register and memory state, and the textbook answers; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the simulator source, the unit test file(s), the Makefile, a sample input program, and the readme with the textbook answers"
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
      proficient: "Components are separate files or classes and the main loop wires them in datapath order (fetch, decode, execute, memory, write back)"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
    - weight: 9
      description: "Revision from the first draft"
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

## What to Do

Plan on a first draft by its due date, then the finished simulator and readme by the final due date. Use any language you like, and arrays are fine for the registers and memory.

1. Review the [Single Cycle activity](../Activities/MIPSSingleCycle). Trace `add $t1, $t2, $t3` through the figure by hand, writing down the value of every control signal.
2. Write the components one at a time: the register file, the ALU, the memory and the control unit. The control unit takes an opcode and returns the control signals from the truth table.
3. Write a unit test for each component before you connect them. Test the ALU on each operation, the control unit on each opcode, and the register file on a read and a write. Plain `assert` is enough (see the testing readings above).
4. Read a program from a text file, one instruction per line, in this format:

   ```mips
   add $t1, $t2, $t3
   beq $t1, $t2, Label
   Label: lw $t5, 0($sp)
   ```

5. Support `add`, `sub`, `beq`, `lw` and `sw`. You may add more if you want to test further.
6. Run each instruction through the datapath, and print the registers and memory when the program ends.
7. Write a `Makefile` that builds the program and has a `test` target. The target runs a short sample program and checks the final register values.
8. Write the readme and answer the questions below.

### Written Questions

The readme and the five textbook questions are worth 20 points together. A complete answer shows:

| Item | Points | A complete answer shows |
| ---- | ------ | ----------------------- |
| Readme | 5 | The structure of your simulator, how to build, run and test with `make`, and an example program with its final register and memory state |
| Question 4.1 | 3 | Each subpart answered with the datapath signal values and widths, and your reasoning |
| Question 4.2 | 3 | The instruction traced through the datapath, with the value on each requested wire |
| Question 4.4 | 3 | For each fault, which instructions still work and which break, and the blocks and control lines that explain it |
| Question 4.5 | 3 | The datapath and control analysis, with each control signal's value stated and defended |
| Question 4.6 | 3 | The latency along each relevant path, with the arithmetic and the critical path identified |

The questions are from Patterson and Hennessy.

Hints:

- **For all of them:** start from the datapath figure and trace left to right (PC, instruction memory, register file, sign extension, ALU, data memory, write-back mux), writing each control signal as you pass it. Your simulator does exactly this, so the questions and the program check each other.
- **4.1:** Answer in bit widths and signal values. Most subparts follow from which instruction fields feed which inputs.
- **4.2:** Find the instruction type first (R-type, load/store or branch). It sets every mux, and the requested values follow.
- **4.4:** For each fault, ask which instructions use the broken block. An instruction that never uses it still works. Answer instruction by instruction (add/sub, lw, sw, beq).
- **4.5:** Re-derive the control table for the changed datapath. Write each signal as 0, 1 or X (don't care), and justify the X's.
- **4.6:** Add up the component latencies along each path for each instruction type. `lw` usually has the longest path. The slowest instruction sets the clock period, so show that comparison.

## Quick Check

Optional. To compare your simulator with a known trace, run it on a small public example (not a graded part). The default example is one `add`:

```
add $s0, $s1, $s2
```

Start with `pc=0x00400000`, `s0=0`, `s1=6`, `s2=7`, `s3=0`, `sp=0x7FFFEFFC` and the memory word at `0x7FFFEFFC` equal to `42`. Save the register and memory values after each step as a text table, one line per step, as `name=value` pairs: the first line is the state before the first instruction, then one line per instruction. Save [singlecycle_trace_check.py]({{ site.baseurl }}/files/tests/singlecycle_trace_check.py) beside the table and run:

```
python3 singlecycle_trace_check.py trace.txt
```

For a second example that adds a load word, run `python3 singlecycle_trace_check.py trace.txt add-lw` and save the values for `add $s0, $s1, $s2` then `lw $s3, 0($sp)`. It prints `ok` for each step it matches and `FAIL` with the expected and actual values for each step it does not. It never changes your files. The examples use `add` and `lw`, so they check the datapath and the write-back, not the whole instruction set.

## What to Turn In

Upload one zip file to Canvas with:

- your simulator source and your unit tests
- a file named `Makefile`
- a sample input program
- a readme (text, Markdown or PDF) with your design, how to build, run and test, an example run, and your textbook answers

Name the other files clearly and use one convention throughout. Leave out compiled programs, object files, build folders, IDE or operating system files, virtual environments, old copies, and anything secret or personal. The first draft goes in the same way, with whatever works by its due date.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit. The first draft is scored 1 to 3 in each of its rows, and the final rubric asks how you used that feedback.

## Self-Check

- Each component has a test, and `make test` passes.
- Your sample program uses all five instructions, and you checked its final registers by hand.
- The control signals your simulator prints match your hand trace from step 1.
- Each textbook answer names the instructions or paths it is about, and shows the arithmetic.
