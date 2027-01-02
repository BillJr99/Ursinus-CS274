---
layout: assignment
permalink: /Assignments/Participation/SingleCycleAssessment
title: "CS274: Computer Architecture - In-Class Assessment: The Single Cycle Datapath"


info:
  purpose: "This short in-class check asks whether you can trace an instruction through the single cycle datapath and say what each control signal does. It is low stakes, and it counts toward the Participation and Quizzes part of your grade."
  tilt:
    task: "On paper, in about 15 minutes, highlight the path of one or two MIPS instructions through the datapath, fill in the control signal table, and work out a branch target."
    criteria: "I look for a legible trace, a complete control table with a short reason for each value, and branch arithmetic with every step shown. Showing your work earns partial credit. The rubric below lists every item."
  coursenum: CS274
  points: 10
  goals:
    - To trace an instruction through the single cycle datapath
    - To determine the control signal values required to execute a MIPS instruction
  readings:
    - rlink: ../../Activities/MIPSSingleCycle
      rtitle: MIPS Single Cycle Activity
  rubric:
    - weight: 21
      description: "Path of each instruction highlighted"
      preemerging: "No paths are shown"
      beginning: "Only one instruction's path is shown, or the paths include several wrong components"
      progressing: "The paths are mostly right with one component wrong"
      proficient: "The path through the datapath is highlighted for each instruction (an R-type and a memory or branch instruction), and unused components are left alone"
    - weight: 21
      description: "Control signal table"
      preemerging: "The table is missing"
      beginning: "Several values are wrong or one row is missing"
      progressing: "One or two values are wrong"
      proficient: "The table gives RegDst, RegWrite, ALUSrc, ALUOp, MemRead, MemWrite, MemtoReg, and Branch correctly for each instruction"
    - weight: 11
      description: "Brief justification of control values"
      preemerging: "No reasons are given"
      beginning: "Few values have a reason"
      progressing: "Most values have a reason"
      proficient: "Each value has a short reason (for example, ALUSrc picks a register or the immediate)"
    - weight: 17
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
    - weight: 11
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
    - weight: 5
      description: Submitted on time
      preemerging: Not submitted before it closes, 10 days after the due date.
      beginning: Submitted two or more days late, before it closes. The 10% per day late penalty also applies.
      progressing: Submitted up to one day late. The 10% late penalty also applies.
      proficient: Submitted on or before the due date and time.

tags:
  - participation
  - singlecycle

---

## What to Do

You work alone, on paper, during class. You get a copy of the single cycle datapath diagram and one or two MIPS instructions, such as an R-type instruction like `add` and a memory or branch instruction like `lw` or `beq`.

1. Highlight the path each instruction takes. Show which components it uses and which it ignores.
2. Fill in a table of the control signals (`RegDst`, `RegWrite`, `ALUSrc`, `ALUOp`, `MemRead`, `MemWrite`, `MemtoReg`, `Branch`) for each instruction, with a short reason for each value.
3. For a branch, compute the target address from the PC and the encoded offset, and show each step.

Showing your work earns credit even when an arithmetic slip happens.

### How to Prepare

- Redo the traces from the single cycle activity and lab without your notes, then check against them.
- For each control signal, say in one sentence what question it answers. For example, `ALUSrc` asks: does the ALU's second input come from a register, or from the sign-extended immediate?
- Practice the branch arithmetic: offset = (target - (PC + 4)) / 4, and target = PC + 4 + (offset x 4).

## What to Turn In

Hand in your paper sheet(s) before you leave class: the highlighted datapath diagram, the control signal table and the branch arithmetic. There is nothing to upload. Write your name at the top of every sheet, and show your work on the sheet itself.

## How It Is Graded

The rubric at the bottom of this page has a row for the traced paths, the control table, the justifications and the branch arithmetic, plus rows for finishing in class, showing legible and organized work, including every part and labeling your sheet. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Each instruction has its own highlighted path.
- Every control signal has a value for every instruction, and a reason.
- The branch arithmetic shows PC + 4, the offset times 4, and the target.
