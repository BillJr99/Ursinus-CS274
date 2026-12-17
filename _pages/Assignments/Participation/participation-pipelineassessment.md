---
layout: assignment
permalink: /Assignments/Participation/PipelineAssessment
title: "CS274: Computer Architecture - In-Class Assessment: Pipelining"


info:
  coursenum: CS274
  points: 10
  goals:
    - To schedule instructions through the five stage MIPS pipeline
    - To identify data and control hazards and resolve them with forwarding, stalls, or reordering
  readings:
    - rlink: ../../Activities/MIPSPipeline
      rtitle: MIPS Pipeline Activity
    - rlink: ../../Activities/MIPSPipelineHazards
      rtitle: MIPS Pipeline Hazards Activity
  rubric:
    - weight: 24
      description: "Pipeline diagram table"
      preemerging: "The table is missing"
      beginning: "The table has several errors"
      progressing: "The table is right except for one stage or cycle"
      proficient: "The table shows each instruction across the cycles with IF, ID, EX, MEM, and WB, with stalls placed correctly"
    - weight: 16
      description: "Data dependences identified"
      preemerging: "None are identified"
      beginning: "Fewer than half are identified"
      progressing: "Most are identified, but at least one is missed"
      proficient: "Every data dependence is circled and labeled as hazard or not"
    - weight: 18
      description: "Resolution of each hazard"
      preemerging: "None are resolved"
      beginning: "Some are resolved without reasons"
      progressing: "Most are resolved with reasons"
      proficient: "Each hazard is resolved with forwarding, a stall, or reordering, with a one-line reason (a load-use hazard costs one bubble)"
    - weight: 16
      description: "Cycle counts with and without forwarding"
      preemerging: "No totals are given"
      beginning: "Totals are given with errors"
      progressing: "One total is correct"
      proficient: "Both totals are computed correctly with the arithmetic shown"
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
      proficient: "Table, dependences, resolutions, and counts are all present"
    - weight: 4
      description: "Name and instructions labeled"
      preemerging: "Nothing is labeled"
      beginning: "Your name and the instruction labels are both missing from part of the work"
      progressing: "One is missing"
      proficient: "Your name and each instruction are labeled on the page"

tags:
  - participation
  - pipeline

---

This is a short, low-stakes in-class assessment, completed individually on paper during class and graded on the basis of demonstrated reasoning (showing your work earns credit even when a slip occurs in one cycle of the table).  It counts toward the Participation and Quizzes portion of your grade.

## What to Expect

You will be given a short MIPS code sequence (3-5 instructions).  In roughly 15 minutes, you will:

1. Fill in a pipeline diagram table (instructions down the rows, clock cycles across the columns, stages `IF`/`ID`/`EX`/`MEM`/`WB` in the cells) for the sequence.
2. Circle each data dependence between instructions, and state whether it causes a hazard.
3. Show how the hazards are resolved: which can be fixed by forwarding, which require a stall (bubble), and whether reordering the instructions could avoid the stall entirely.
4. Compute the total number of cycles for the sequence with and without forwarding.

## How to Prepare

* Practice drawing the stage/cycle table quickly: instruction *i* is in stage `IF` in cycle *i*, and moves one stage per cycle unless stalled.
* Remember the two classic cases: an ALU result needed by the next instruction can be forwarded with no stall, but a `lw` result needed by the very next instruction always costs one bubble (the load-use hazard).
* Be able to explain, in one sentence each, what forwarding hardware does and why a branch creates a control hazard.

## What to Turn In

- **What you hand in:** your completed paper sheet(s) from the assessment: the pipeline diagram table, the circled data dependences with a note on which are hazards, how each hazard is resolved (forwarding, stall, or reordering), and the cycle counts with and without forwarding.
- **Where and format:** hand in the paper before you leave class. There is nothing to upload to Canvas and no files to name.
- **Naming:** Write your name at the top of every sheet.
- **Leave out:** loose scratch paper and notes. Show your work on the sheet itself so it can earn partial credit.

## Grading

Full credit requires a correct pipeline table, all dependences identified, correct stall/forwarding decisions with one-line justifications, and correct cycle counts.  Partial credit is given for tables and hazard analyses that demonstrate understanding of the pipeline's operation even if a cycle is misplaced.
