---
layout: assignment
permalink: /Assignments/Participation/PipelineAssessment
title: "CS274: Computer Architecture - In-Class Assessment: Pipelining"


info:
  purpose: "This short in-class check shows you, and me, whether you can follow instructions through the pipeline and spot where they collide. It is low stakes, and it counts toward the Participation and Quizzes part of your grade."
  tilt:
    task: "On paper, in about 15 minutes, draw the pipeline diagram for a short MIPS sequence, find the data dependences, say how each hazard is resolved, and count the cycles with and without forwarding."
    criteria: "I look for a correct table, every dependence found, the right stall or forwarding decision with a line of justification, and correct cycle counts. Showing your work earns partial credit. The rubric below lists every item."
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
    - weight: 23
      description: "Pipeline diagram table"
      preemerging: "The table is missing"
      beginning: "The table has several errors"
      progressing: "The table is right except for one stage or cycle"
      proficient: "The table shows each instruction across the cycles with IF, ID, EX, MEM, and WB, with stalls placed correctly"
    - weight: 15
      description: "Data dependences identified"
      preemerging: "None are identified"
      beginning: "Fewer than half are identified"
      progressing: "Most are identified, but at least one is missed"
      proficient: "Every data dependence is circled and labeled as hazard or not"
    - weight: 17
      description: "Resolution of each hazard"
      preemerging: "None are resolved"
      beginning: "Some are resolved without reasons"
      progressing: "Most are resolved with reasons"
      proficient: "Each hazard is resolved with forwarding, a stall, or reordering, with a one-line reason (a load-use hazard costs one bubble)"
    - weight: 15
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
      proficient: "Table, dependences, resolutions, and counts are all present"
    - weight: 4
      description: "Name and instructions labeled"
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
  - pipeline

---

## What to Do

You work alone, on paper, during class. You get a sequence of 3 to 5 MIPS instructions.

1. Fill in a pipeline diagram: instructions down the rows, clock cycles across the columns, and the stages `IF`, `ID`, `EX`, `MEM` and `WB` in the cells.
2. Circle each data dependence between instructions, and say whether it causes a hazard.
3. Show how each hazard is resolved: fixed by forwarding, a stall (bubble), or avoided by reordering the instructions.
4. Count the total cycles for the sequence with forwarding and without it.

Showing your work earns credit even when one cycle of the table is misplaced.

### How to Prepare

- Practice drawing the table quickly. Instruction *i* is in `IF` in cycle *i* and moves one stage per cycle unless it stalls.
- Remember the two classic cases. An ALU result needed by the next instruction can be forwarded with no stall. A `lw` result needed by the very next instruction always costs one bubble (the load-use hazard).
- Be ready to say in one sentence what forwarding hardware does, and why a branch creates a control hazard.

## What to Turn In

Hand in your paper sheet(s) before you leave class: the diagram, the circled dependences with a note on which are hazards, how each is resolved, and both cycle counts. There is nothing to upload. Write your name at the top of every sheet, and show your work on the sheet itself.

## How It Is Graded

The rubric at the bottom of this page has a row for the table, the dependences, the hazard decisions and the cycle counts, plus rows for finishing in class, showing legible and organized work, including every part and labeling your sheet. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Every instruction has all five stages, and the stalls are marked.
- Every dependence has a note: forwarded, stalled or no hazard.
- Both cycle counts are written, and the one with forwarding is not larger.
