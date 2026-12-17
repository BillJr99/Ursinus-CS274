---
layout: assignment
permalink: /Labs/ComputerArithmetic
title: "CS274: Computer Architecture - Computer Arithmetic"


info:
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
    - weight: 18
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
      proficient: "Submitted as a single submission in Canvas, using the .asm file(s) and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Comments map each register to its place in the circuit, label each state of the control flow, and the readme answers the lab questions and shows tested inputs; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the MIPS source for the multiplier and the divider (two files or two clearly labeled functions) and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of either program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Multiplication and division are in clearly separated files or functions, and each follows the flowchart's state order"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

### What to Do

In this lab, you will write two programs (or two functions): one to multiply two binary numbers, and one to divide two binary numbers.  Follow the circuitry and control from the flowcharts for the algorithm we learned.  In other words, each register in the circuit should be a variable in your program, and your implementation should simulate a state machine as indicated by the algorithm control flowchart.

You will write this program in MIPS assembly, storing the multiplicand and multiplier values in 32-bit registers, and storing the result in a pair of 32-bit registers for the result of the multiplication or division.  For the quotient, one register will represent the quotient and the other will represent the remainder.  For simplicity, you may assume that the values are 16-bit in size, and use a 32-bit register to store the product (or quotient).  For division, you can store the quotient in the upper half of the register and the remainder in the lower half, or use two different registers, if you choose.

Note that you may not use the `mul` or `div` instructions on this lab; rather, you will use the arithmetic instructions `sll`, `add` and others as you may need.

## What to Turn In

- **Files:** your MIPS source for the multiplier and the divider (two `.asm` files, or two clearly labeled functions in one file) and a readme that answers the lab questions and lists the inputs you tested.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
