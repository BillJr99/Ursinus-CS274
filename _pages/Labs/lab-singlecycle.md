---
layout: assignment
permalink: /Labs/SingleCycle
title: "CS274: Computer Architecture - Lab: Tracing the Single Cycle Datapath"


info:
  purpose: "Before you can simulate the single cycle processor in software, you have to run it in your head: for one instruction, which parts of the datapath are used, what value is on each wire, and what each control signal must be. This lab builds that skill with paper traces, and then turns one trace into the first lines of your simulator."
  tilt:
    task: "Trace four MIPS instructions through the datapath by hand, then write a small program that decodes and executes `add` and compare it with your trace. Answer textbook questions 4.1 and 4.2."
    criteria: "I look for correct values on the datapath and a reason for every control signal, a simulator that matches your paper trace, and complete textbook answers. The rubric below lists every item."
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
    - weight: 9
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
      proficient: "Submitted once in Canvas, with source files, images or ASCII sketches, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the readme and the comments mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the readme and the comments), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The readme includes the paper traces, the comparison with the simulator, and the textbook answers, and the code is commented by field and control signal; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the simulator source, the paper traces (photos or ASCII sketches), and the readme with the comparison and the textbook answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled output, IDE or OS files, duplicate photos, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The paper traces, the simulator, and the readme are separate and ordered Part 1 then Part 2"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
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

## What to Do

This lab is the in-class companion to the [Single Cycle Datapath programming assignment](../Assignments/SingleCycle). Here you trace the datapath by hand and start a simulator for one instruction. In the assignment, you grow that simulator to run a full (small) instruction set.

### Part 1: Paper Traces of the Datapath

Use the datapath diagram in the [MIPS Single Cycle activity](../Activities/MIPSSingleCycle), either by sketching it or by annotating a printout. Assume the instruction is at address `0x00400000`, that `$t0 = 8`, `$t1 = 5`, `$t2 = 12` and `$sp = 0x7FFFEFFC`, and that memory at `0x7FFFF000` contains `42`.

For each instruction below, label:

1. the value of the PC
2. the values read from the register file
3. the ALU inputs and output
4. any memory address and data values
5. the value written back, and where it goes
6. the value of every control signal (`RegDst`, `RegWrite`, `ALUSrc`, `ALUOp`, `MemRead`, `MemWrite`, `MemtoReg`, `Branch`, `Jump`)

The instructions:

1. `add $t0, $t1, $t2`
2. `lw $t3, 4($sp)`
3. `sw $t1, 4($sp)`
4. `beq $t1, $t2, 0x000C`. **Where does the PC go when the branch is taken? When it is not taken? Show the offset arithmetic.**

Start with `add`, the simplest: it reads two registers, the ALU adds them, and the result goes back to a register. **For each trace, write one sentence explaining why each control signal has the value it does.**

### Part 2: A One-Instruction Simulator

In a programming language of your choice, begin the simulator you will finish in the programming assignment. You may use arrays to simulate the register file and memory.

1. Create a 32-element array of registers and a small memory array.
2. Hard-code (or read from a file) the single instruction `add $t1, $t2, $t3`.
3. Decode the instruction into its fields: opcode, `rs`, `rt`, `rd`, `shamt` and `funct`. You may decode the assembly text or the 32-bit machine encoding. The machine encoding is closer to what the real datapath does, and is worth the extra effort.
4. Set your control signal variables the way your paper trace says, "execute" the instruction by moving values between your arrays, and print the destination register before and after.

Verify that your simulator's register values match your Part 1 paper trace exactly. **Include the paper traces from Part 1 (photos or ASCII sketches are fine) and this comparison in your readme.**

If you finish early, add `sub`. You should find that only the ALU operation changes, and none of the control wiring. **Why is that the case?**

Also answer Patterson and Hennessy textbook questions 4.1 and 4.2 in your readme.

## Quick Check

Optional. To compare your simulator with a known trace, run it on this small public example (not a graded part):

```
add $s0, $s1, $s2
```

Start with `pc=0x00400000`, `s0=0`, `s1=6`, `s2=7`, `s3=0`, `sp=0x7FFFEFFC` and the memory word at `0x7FFFEFFC` equal to `42`. Save the register and memory values after each step as a text table, one line per step, as `name=value` pairs: the first line is the state before the first instruction, then one line per instruction. Save [singlecycle_trace_check.py]({{ site.baseurl }}/files/tests/singlecycle_trace_check.py) beside the table and run:

```
python3 singlecycle_trace_check.py trace.txt
```

It prints `ok` for each step it matches and `FAIL` with the expected and actual values for each step it does not. It never changes your files. The example uses the `add` your Part 2 asks for, so it checks the datapath, the control signals and the write-back, not the whole instruction set.

## What to Turn In

Upload one zip file to Canvas with:

- your simulator source
- your Part 1 paper traces (photos or ASCII sketches)
- a readme with the comparison of your traces to the simulator, and your textbook answers

Name the files clearly and use one convention throughout. Leave out compiled output, IDE or operating system files, duplicate photos, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each trace, each part of the simulator, the comparison and the written answers, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Each trace labels all six items, and every control signal has a reason.
- For `beq`, you show both the taken and not-taken PC, with the offset arithmetic.
- Your simulator prints the same register values as your `add` trace.
