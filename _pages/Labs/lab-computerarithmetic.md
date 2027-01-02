---
layout: assignment
permalink: /Labs/ComputerArithmetic
title: "CS274: Computer Architecture - Computer Arithmetic"


info:
  purpose: "A multiplier and a divider are circuits made of registers, shifters, an adder and a controller. In this lab you build them in MIPS assembly, with one variable for each register in the circuit and one state for each step in the flowchart. Doing it without `mul` and `div` shows what those instructions hide."
  tilt:
    task: "Write two MIPS programs (or two procedures): one multiplies two 16-bit values and one divides two, each following its flowchart. Do not use `mul` or `div`. Describe your tests in a readme."
    criteria: "I look for each circuit register as a named variable, programs that follow the flowcharts, only allowed instructions, results in the right registers, and tests that include edge cases. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To implement computer multiplication and division algorithms

  rubric:
    - weight: 8
      description: "Registers modeled as variables"
      preemerging: "The program does not follow the circuit; there is no mapping to registers"
      beginning: "Only some circuit registers appear, and the rest are hidden in the code"
      progressing: "Most circuit registers are modeled, but one is merged with another"
      proficient: "Each register in the multiplier and divider circuit (multiplicand, multiplier, product, quotient, remainder) is a named register or variable in your program"
    - weight: 18
      description: "Multiplication algorithm as a state machine"
      preemerging: "There is no working multiplication"
      beginning: "The multiply program produces correct results only for small or special inputs"
      progressing: "The multiply loop is correct for most inputs but one step (for example, the shift direction) is wrong"
      proficient: "The multiply program follows the flowchart: test the low multiplier bit, add the multiplicand to the product if set, shift the multiplicand left and the multiplier right, and repeat for each bit"
    - weight: 17
      description: "Division algorithm as a state machine"
      preemerging: "There is no working division"
      beginning: "The division gives a correct quotient but a wrong remainder, or the reverse"
      progressing: "The division is correct for most inputs but fails on one case (for example, a divisor larger than the dividend)"
      proficient: "The divide program follows the flowchart: subtract the divisor, test the sign, restore or keep the remainder, shift, and repeat, producing a correct quotient and remainder"
    - weight: 10
      description: "Allowed instructions only"
      preemerging: "Both programs rely on mul or div"
      beginning: "A disallowed instruction is the core of one program"
      progressing: "One use of a disallowed instruction appears in a helper step"
      proficient: "No mul or div instructions are used; only sll, add, and the other allowed arithmetic and logic instructions"
    - weight: 10
      description: "Result registers and 16-bit assumption"
      preemerging: "Results are not stored in registers the lab describes"
      beginning: "Results are stored but over- or underflow for 16-bit inputs"
      progressing: "Results are stored correctly but placement is unclear"
      proficient: "The product is placed in a pair of 32-bit registers (or a 32-bit register for 16-bit inputs), and the quotient and remainder are in their own registers or halves, as the lab states"
    - weight: 10
      description: "Tested inputs"
      preemerging: "No tests are shown"
      beginning: "Tests are listed without their outputs"
      progressing: "Tests cover typical values but not the edge cases"
      proficient: "The readme shows tested inputs for each program, including zero, one, and a large 16-bit value, and the outputs are correct"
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
      proficient: "Submitted once in Canvas, with the .asm file(s) and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Comments map each register to its place in the circuit, label each state of the control flow, and the readme answers the lab questions and shows tested inputs; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the MIPS source for the multiplier and the divider (two files or two clearly labeled functions) and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of either program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Multiplication and division are in clearly separated files or functions, and each follows the flowchart's state order"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
  readings:
    - rlink: ../Activities/ComputerArithmeticMultiplyDivide
      rtitle: "Computer Arithmetic: Multiplication and Division Algorithms"

tags:
  - arithmetic
  - multiplication
  - division

---

## What to Do

Review the [Multiply and Divide activity](../Activities/ComputerArithmeticMultiplyDivide) first, and keep its flowcharts open. Each register in the circuit becomes a variable (a register) in your program, and your code runs as a state machine, one flowchart box at a time.

You may assume the values are 16 bits wide, so a 32-bit register holds a product or a quotient. Do not use `mul` or `div`. Use `sll`, `srl`, `add`, `sub`, branches and the other arithmetic and logic instructions instead.

1. **Plan the registers.** Write down which register holds the multiplicand, the multiplier and the product, and which hold the divisor, the quotient and the remainder. Put this list in a comment at the top of each program.
2. **Multiply.** Follow the flowchart: test the low bit of the multiplier. If it is 1, add the multiplicand to the product. Shift the multiplicand left and the multiplier right, and repeat for each bit.
3. **Divide.** Follow the flowchart: subtract the divisor from the remainder and test the sign. If the result is negative, restore the remainder. Shift, and repeat. For the answer, keep the quotient in one register and the remainder in another, or put the quotient in the upper half of one register and the remainder in the lower half.
4. **Test.** Run each program on values you can check by hand, including `0`, `1`, equal values, a divisor larger than the dividend, and a large 16-bit value. Write the inputs and outputs in your readme.
5. **Comment.** Label each state of the control flow in your code.

## Quick Check

Optional. A checker script runs your two programs with the command-line SPIM simulator and checks the values from the self-check: `6 x 7` gives `42`, `0 x 9` gives `0`, `17 / 5` gives quotient `3` and remainder `2`, and `5 / 17` gives quotient `0` and remainder `5`. Save [computerarithmetic_check.py]({{ site.baseurl }}/files/tests/computerarithmetic_check.py) beside your `.asm` files, install SPIM, then run:

```
python3 computerarithmetic_check.py multiply.asm divide.asm
```

It prints `ok` for each case it passes and `FAIL` with the expected and actual values for each case it does not. It reads the last number your multiplier prints, and the last two numbers your divider prints (quotient first, then remainder, separated by a space). If your programs start or print the answer differently, edit the two adapter functions at the top of the checker (`start` and `read`); the defaults are the convention used here. It never changes your files. If you use MARS or another simulator from the readings, run the same cases by hand and compare the answers.

## What to Turn In

Upload one zip file to Canvas with:

- the MIPS source for the multiplier and the divider (two `.asm` files, or two clearly labeled procedures in one file)
- a readme that lists the inputs you tested, with the outputs, and describes how each register maps to the circuit

Name the files clearly and use one convention throughout. Leave out simulator output files, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- `6 x 7` gives `42`, and `0 x 9` gives `0`.
- `17 / 5` gives quotient `3` and remainder `2`, and `5 / 17` gives quotient `0` and remainder `5`.
- A search of your code finds no `mul` or `div`.
- Each program has the same states as its flowchart, in the same order.
