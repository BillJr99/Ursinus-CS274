---
layout: assignment
permalink: /Labs/SingleCycle
title: "CS274: Computer Architecture - Lab: Tracing the Single Cycle Datapath"


info:
  coursenum: CS274
  points: 100
  goals:
    - To trace instructions through the single cycle datapath of the MIPS architecture by hand
    - To determine the control signal values that execute each MIPS instruction
    - To begin a software simulation of the single cycle datapath
  rubric:
    - weight: 8
      description: "Part 1: trace of add"
      preemerging: "No trace is included"
      beginning: "The trace has several wrong values or no reasons"
      progressing: "The trace is correct but one signal lacks a reason"
      proficient: "The trace labels the PC, register file reads, ALU inputs and output, write-back value, and each control signal for add $t0, $t1, $t2, with a sentence per control signal"
    - weight: 8
      description: "Part 1: trace of lw"
      preemerging: "No trace is included"
      beginning: "The trace has several wrong values or no reasons"
      progressing: "The trace is correct but one signal lacks a reason"
      proficient: "The trace for lw $t3, 4($sp) shows the address computation, the memory read, and the write-back, with control signals explained"
    - weight: 8
      description: "Part 1: trace of sw"
      preemerging: "No trace is included"
      beginning: "The trace has several wrong values or no reasons"
      progressing: "The trace is correct but one signal lacks a reason"
      proficient: "The trace for sw $t1, 4($sp) shows the address computation and memory write with RegWrite off and control signals explained"
    - weight: 10
      description: "Part 1: trace of beq with offset arithmetic"
      preemerging: "No trace is included"
      beginning: "Only one of the two outcomes is traced"
      progressing: "The trace is correct but the offset arithmetic is incomplete"
      proficient: "The trace shows where the PC goes when the branch is taken and not taken, with the offset arithmetic worked out"
    - weight: 10
      description: "Part 2: register file and memory arrays"
      preemerging: "Neither array exists"
      beginning: "Only one array is created"
      progressing: "Both exist but initialization is missing"
      proficient: "The simulator creates a 32-element register array and a memory array and initializes them"
    - weight: 10
      description: "Part 2: decode the add instruction"
      preemerging: "No decoding is done"
      beginning: "Fields are hard-coded and not decoded"
      progressing: "Most fields are decoded, with one wrong"
      proficient: "The instruction is decoded into opcode, rs, rt, rd, shamt, and funct (from text or machine code)"
    - weight: 10
      description: "Part 2: control signals and execution"
      preemerging: "The instruction does not execute"
      beginning: "The result is correct but computed without the control variables"
      progressing: "Execution works but the control signals are not set from the trace"
      proficient: "Control signal variables are set as in your paper trace, add executes by moving values between arrays, and the destination register is printed before and after"
    - weight: 6
      description: "Comparison with the paper trace"
      preemerging: "No comparison is included"
      beginning: "The values are shown but not compared"
      progressing: "A comparison is given but incomplete"
      proficient: "The readme compares the simulator's register values with the paper trace and says they match (or explains any difference)"
    - weight: 4
      description: "Questions 4.1, 4.2, and the sub question"
      preemerging: "None are answered"
      beginning: "One of three is answered, or answers lack reasoning"
      progressing: "Two of three are answered with reasoning"
      proficient: "Textbook questions 4.1 and 4.2 and the question on why sub changes only the ALU operation are answered with reasoning"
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
      proficient: "Submitted as a single submission in Canvas, using source files, images or ASCII sketches, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the readme and the comments mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the readme and the comments), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The readme includes the paper traces, the comparison with the simulator, and the textbook answers, and the code is commented by field and control signal; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the simulator source, the paper traces (photos or ASCII sketches), and the readme with the comparison and the textbook answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled output, IDE or OS files, duplicate photos, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The paper traces, the simulator, and the readme are separate and ordered Part 1 then Part 2"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide, and files cannot be told apart by name"
      beginning: "Many names are vague (x, temp, file1, final2) or ignore a convention the assignment or style guide sets"
      progressing: "Names are mostly meaningful and follow the required conventions, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Traces and files are named for their instruction (for example, trace-add, trace-lw) and variables use the datapath's signal names"
  readings:
    - rlink: ../Activities/MIPSSingleCycle
      rtitle: MIPS Single Cycle Activity
    - rlink: ../Assignments/SingleCycle
      rtitle: "Programming Assignment: Single Cycle Datapath and Control"

  questions:
    - Patterson and Hennessy Textbook Question 4.1
    - Patterson and Hennessy Textbook Question 4.2

tags:
  - mips
  - singlecycle

---

**Note**: This lab is the in-class companion to the [Single Cycle Datapath and Control programming assignment](../Assignments/SingleCycle).  Here, you will trace the datapath *by hand* and start a small simulator for a single instruction; in the assignment, you will grow that simulator to support a full (small) instruction set.

### Purpose

Before you can simulate the single cycle processor in software, you have to be able to execute it in your head: for any one instruction, which datapath components are used, what value is on each wire, and what each control signal must be.  This lab builds that skill with paper traces, and then converts one of your paper traces into the first lines of your simulator.

### Task

#### Part 1: Paper Traces of the Datapath

Using the single cycle datapath diagram from the [MIPS Single Cycle Activity](../Activities/MIPSSingleCycle), trace each of the following instructions.  For each one, sketch (or annotate a printout of) the datapath and label: (1) the value of the PC, (2) the values read from the register file, (3) the ALU inputs and output, (4) any memory address and data values, (5) the value written back (and to where), and (6) the value of every control signal (`RegDst`, `RegWrite`, `ALUSrc`, `ALUOp`, `MemRead`, `MemWrite`, `MemtoReg`, `Branch`, `Jump`).

Assume the instruction is at address `0x00400000`, that `$t0 = 8`, `$t1 = 5`, `$t2 = 12`, and `$sp = 0x7FFFEFFC`, and that memory at `0x7FFFF000` contains `42`.

1. `add $t0, $t1, $t2`
2. `lw $t3, 4($sp)`
3. `sw $t1, 4($sp)`
4. `beq $t1, $t2, 0x000C` (**Where does the PC go when the branch is taken?  When it is not taken?  Show the offset arithmetic.**)

**For each trace, write one sentence explaining why each control signal has the value it does.**

#### Part 2: A One-Instruction Simulator

In a programming language of your choice, begin the simulator you will complete in the programming assignment.  You may use arrays to simulate the register file and memory.

1. Create a 32-element array of registers and a small memory array.
2. Hard-code (or read from a file) the single instruction `add $t1, $t2, $t3`.
3. Decode the instruction into its fields (opcode, `rs`, `rt`, `rd`, `shamt`, `funct`) - you may decode from the assembly text or from the 32-bit machine encoding (the machine encoding is closer to what the real datapath does, and is worth the extra effort).
4. Set your control signal variables the way your paper trace says they should be set, "execute" the instruction by moving values between your arrays accordingly, and print the destination register before and after.

Verify that your simulator's register values match your Part 1 paper trace exactly.  **Include the paper traces from Part 1 (photos or ASCII sketches are fine) and this comparison in your readme writeup.**

If you finish early, add `sub` - you should find that only the ALU operation changes, and none of the control wiring; **why is that the case?**

## What to Turn In

- **Files:** your simulator source, your Part 1 paper traces (photos or ASCII sketches), and a readme with the comparison of your traces to the simulator and your textbook answers.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name each trace for its instruction (for example, `trace-add`, `trace-lw`) and the archive `singlecycle-lab-<lastname>.zip`. The page does not set names, so use the `<assignment>-<lastname>` pattern.
- **Leave out:** compiled output, IDE or OS files, duplicate photos, and old copies, and no secrets, passwords, or personal data.
