---
layout: assignment
permalink: /Assignments/Participation/SingleCycleAssessment
title: "CS274: Computer Architecture - In-Class Assessment: The Single Cycle Datapath"


info:
  coursenum: CS274
  points: 10
  goals:
    - To trace an instruction through the single cycle datapath
    - To determine the control signal values required to execute a MIPS instruction
  readings:
    - rlink: ../../Activities/MIPSSingleCycle
      rtitle: MIPS Single Cycle Activity
  rubric:
    - weight: 22
      description: "Path of each instruction highlighted"
      preemerging: "No paths are shown"
      beginning: "Only one instruction's path is shown, or the paths include several wrong components"
      progressing: "The paths are mostly right with one component wrong"
      proficient: "The path through the datapath is highlighted for each instruction (an R-type and a memory or branch instruction), and unused components are left alone"
    - weight: 22
      description: "Control signal table"
      preemerging: "The table is missing"
      beginning: "Several values are wrong or one row is missing"
      progressing: "One or two values are wrong"
      proficient: "The table gives RegDst, RegWrite, ALUSrc, ALUOp, MemRead, MemWrite, MemtoReg, and Branch correctly for each instruction"
    - weight: 12
      description: "Brief justification of control values"
      preemerging: "No reasons are given"
      beginning: "Few values have a reason"
      progressing: "Most values have a reason"
      proficient: "Each value has a short reason (for example, ALUSrc picks a register or the immediate)"
    - weight: 18
      description: "Branch target arithmetic"
      preemerging: "The arithmetic is missing"
      beginning: "The arithmetic is shown but with a slip"
      progressing: "The target is right but a step is missing"
      proficient: "The branch target is computed from PC + 4 and the offset with each step shown"
    - weight: 6
      description: "Completed during the class period"
      preemerging: "Not completed in class"
      beginning: "Only part was done"
      progressing: "Finished slightly after the period"
      proficient: "Finished within the class period"
    - weight: 12
      description: "Work shown, legible, and organized"
      preemerging: "Much of the work is illegible or out of order"
      beginning: "Some steps are hard to follow"
      progressing: "Mostly legible and in order, with one or two hard-to-read spots"
      proficient: "Work is legible and ordered, so a grader can follow each step"
    - weight: 4
      description: "Every required part present"
      preemerging: "Only one part is present"
      beginning: "Two parts are missing"
      progressing: "One part is missing"
      proficient: "Paths, control table, and branch arithmetic are all present"
    - weight: 4
      description: "Name and instruction labeled"
      preemerging: "Nothing is labeled"
      beginning: "Your name and the instruction labels are both missing from part of the work"
      progressing: "One is missing"
      proficient: "Your name and each instruction are labeled on the page"

tags:
  - participation
  - singlecycle

---

This is a short, low-stakes in-class assessment, completed individually on paper during class and graded on the basis of demonstrated reasoning (showing your work earns credit even when an arithmetic slip occurs).  It counts toward the Participation and Quizzes portion of your grade.

## What to Expect

You will be given a copy of the single cycle datapath diagram and one or two MIPS instructions (for example, an R-type instruction like `add`, and a memory or branch instruction like `lw` or `beq`).  In roughly 15 minutes, you will:

1. Highlight the path each instruction takes through the datapath (which components are used, and which are ignored).
2. Fill in a table of the control signal values (`RegDst`, `RegWrite`, `ALUSrc`, `ALUOp`, `MemRead`, `MemWrite`, `MemtoReg`, `Branch`) for each instruction.
3. For a branch instruction, compute the branch target address from the PC and the encoded offset, showing each step of the arithmetic.

## How to Prepare

* Re-work the traces from the single cycle activity and lab without looking at your notes, then check yourself against them.
* For each control signal, be able to say in one sentence what question it answers (for example, `ALUSrc` answers: "does the ALU's second input come from a register, or from the sign-extended immediate?").
* Practice the branch offset arithmetic: offset = (target − (PC + 4)) / 4, and target = PC + 4 + (offset × 4).

## What to Turn In

- **What you hand in:** your completed paper sheet(s) from the assessment: the datapath diagram with each instruction's path highlighted, the control signal table, and the branch target arithmetic with every step shown.
- **Where and format:** hand in the paper before you leave class. There is nothing to upload to Canvas and no files to name.
- **Naming:** Write your name at the top of every sheet.
- **Leave out:** loose scratch paper and notes. Show your work on the sheet itself so it can earn partial credit.

## Grading

Full credit requires a legible trace, a complete control signal table with a brief justification for each value, and branch arithmetic with the steps shown.  Partial credit is given for partially correct tables and traces that demonstrate understanding of the datapath's structure.
