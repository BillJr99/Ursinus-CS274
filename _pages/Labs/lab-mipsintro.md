---
layout: assignment
permalink: /Labs/MIPSIntro
title: "CS274: Computer Architecture - Introduction to MIPS Programming"


info:
  purpose: "Every program later in this course starts as an instruction a person can read, so we start by writing some. In this lab you write your first MIPS program: it prompts for input, reads it, does arithmetic with registers and prints the result. You also run it in a simulator and learn where its code and data live in memory."
  tilt:
    task: "Write a MIPS program that reads words per sentence and syllables per word and prints the integer grade level, then sketch your program's memory layout and answer two questions about addresses."
    criteria: "I look for a program that prompts, reads, computes and prints correctly, a correct memory sketch, and clear answers to the address questions. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To read, write, and execute a MIPS Assembly Language Program
    - To gain familiarity with a MIPS simulator to run MIPS assembly language code

  rubric:
    - weight: 8
      description: "Program skeleton and data section"
      preemerging: "The program does not assemble, or has no .data section"
      beginning: "The program assembles only after you fix the directives, or has one prompt"
      progressing: "The skeleton is correct but one prompt lacks a newline or the .globl main line is missing"
      proficient: "The program has .text and .globl main, a main label, and a .data section with two .asciiz prompts that each end with a newline"
    - weight: 10
      description: "Prompt for and read wps and spw using syscalls"
      preemerging: "No input is read, or the program uses a hard-coded wps and spw"
      beginning: "Only one value is read correctly, or the syscall numbers are used in the wrong order"
      progressing: "Both values are read, but one is overwritten because the same register is reused, or one prompt is missing"
      proficient: "Syscall 4 prints each prompt (with $v0 set by li and $a0 by la) and syscall 5 reads each integer, and each value is copied into its own register before $v0 is reused"
    - weight: 11
      description: "Flesch-Kincaid formula computed with add, sub, and mul"
      preemerging: "The formula is missing, or uses instructions the lab does not allow"
      beginning: "The formula uses the right instructions but gives wrong results because of a missing constant or sign error"
      progressing: "The formula is correct for simple inputs, but one operation is in the wrong order (for example, 5 is added instead of multiplied)"
      proficient: "gradeLevel = wps + 5*spw - 12 is computed with the constants loaded by li and the order of operations respected, and the answer is correct for several inputs"
    - weight: 8
      description: "Result printed and program exits cleanly"
      preemerging: "Nothing is printed, or the program crashes"
      beginning: "The result prints from the wrong register so the value is wrong"
      progressing: "The result prints but with no exit syscall, or with stray output"
      proficient: "Syscall 1 prints the integer from $a0 and syscall 10 ends the program, with no extra output or crash"
    - weight: 10
      description: "Memory layout sketch"
      preemerging: "No sketch is included"
      beginning: "The sketch shows some segments or addresses, but no labels from your program"
      progressing: "The sketch shows all four segments and the anchor addresses, but your own labels are missing or in the wrong segment"
      proficient: "The sketch shows the text segment at 0x00400000, static data at 0x10010000, the heap growing up, and the stack growing down from near 0x7FFFFFFC, with main in text and both prompt labels in data"
    - weight: 8
      description: "Segments for $sp and PC"
      preemerging: "Neither is addressed"
      beginning: "Both are stated but placed in the wrong segment, or only named without saying where they point"
      progressing: "One of the two is correct"
      proficient: "The sketch (or text) says $sp points into the stack and the PC points into the text segment at the executing instruction"
    - weight: 8
      description: "Address of the first prompt string and why la loads it"
      preemerging: "You did not answer the question"
      beginning: "The address is guessed or copied from the example without checking the simulator"
      progressing: "The address is correct but the explanation of la is vague"
      proficient: "The answer gives the first label's address from the simulator (0x10010000) and explains that la loads the label's address into $a0"
    - weight: 10
      description: "Address of the second string and the terminator"
      preemerging: "You did not answer the question"
      beginning: "The address is off by the length of the terminator, or is stated without any arithmetic"
      progressing: "The address is right but the \\0 byte is not accounted for in the explanation"
      proficient: "The answer gives the second string's address and shows it equals the first address plus the first string's length including the invisible \\0 terminator"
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
      proficient: "Submitted once in Canvas, with an .asm file and a readme (text, PDF, or Markdown); every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the program comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the program comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each block of the program is commented with what it does (prompt, read, compute, print, exit), and the readme holds the memory layout sketch and the answers to the two address questions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme with the memory layout sketch and the two address answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The program runs in the order prompt, read, compute, print, exit with the .data section before .text, and the readme puts the sketch before the two answers"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Activities/MIPSInstructions
      rtitle: MIPS Instruction Set Activity
    - rlink: https://www.billmongan.com/JsSpim/
      rtitle: JsSpim MIPS Simulator by Shawn Zhong
    - rlink: https://pages.cs.wisc.edu/~larus/spim.html#qtspim
      rtitle: SPIM MIPS Simulator
    - rlink: https://computerscience.missouristate.edu/mars-mips-simulator.htm
      rtitle: MARS MIPS Simulator    
    - rlink: https://dpetersanderson.github.io/Help/SyscallHelp.html
      rtitle: MIPS System Calls    
    - rlink: https://checkoway.net/teaching/cs210/2021-fall/MIPS_Green_Sheet.pdf
      rtitle: MIPS Reference Sheet      

  questions:
    - "Step through the &quot;Hello World&quot; example assembly program in your MIPS Simulator.  As you step from instruction to instruction, what registers and memory values change?"

tags:
  - mips
  - programming

---

## What to Do

The Flesch-Kincaid Reading Level estimates the grade level a reader needs for some text. The real formula uses floating point values. To keep this lab to integers, we use:

<span>\\(gradeLevel \approx wps + 5 \times spw - 12\\)</span>

where `wps` is the words per sentence and `spw` is the syllables per word. (Integers and floating point values use different instructions, as you will see soon.) Your program reads `wps` and `spw` from the user and prints the grade level. Plan on a class period for the program, and a bit more for the sketch.

Review the [MIPS Instruction Set activity](../Activities/MIPSInstructions) and keep a [reference sheet](https://checkoway.net/teaching/cs210/2021-fall/MIPS_Green_Sheet.pdf) open. Use any simulator in the readings.

**Step 1.** Start with a blank program:

```
.text
.globl main
```

**Step 2.** Print a prompt. A `syscall` does the work: set `$v0` to 4 with `li`, set `$a0` to your prompt label with `la`, and call `syscall`. Declare the string in `.data`, and end it with `\n` so the cursor moves to a new line:

<!-- run: id=cs274-lab-mipsintro-1 viz=mips lang=mips -->
```
        .data
msg:   .asciiz "Please enter the number of words per sentence:\n"

        .text
# what you had before!
li $v0, 4
la $a0, msg
syscall
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-mipsintro-1) <!-- code-viz link -->

**Step 3.** Read an integer: set `$v0` to 5 and call `syscall`. The number the user types comes back in `$v0`. Copy it right away into a different register, for example `add $t0, $v0, $zero`, because the next `syscall` will overwrite `$v0`. Use one register for `wps` and another for `spw`.

**Step 4.** Compute the grade level with `add`, `sub` and the pseudoinstruction `mul` (we learn how processors multiply later). Load the constants `5` and `12` into registers with `li`, and watch the order of operations.

**Step 5.** Print the answer: copy it into `$a0`, set `$v0` to 1, and call `syscall`. Then set `$v0` to 10 and call `syscall` to quit.

**Step 6.** Run it on values you can check by hand. With `wps = 10` and `spw = 2`, the answer is `10 + 10 - 12 = 8`.

In order, the program does this:

1. `syscall` 4: print the prompt for `wps`.
2. `syscall` 5: read an integer, and copy it from `$v0` to the `wps` register.
3. `syscall` 4, then 5: prompt for and read `spw`, and copy it to its own register.
4. `li` the constants, then compute with `add`, `sub` and `mul` into a new register.
5. Copy the answer to `$a0`, and `syscall` 1 to print it.
6. `syscall` 10 to quit. The two prompt strings, each ending in `\n`, are in `.data`.

### Memory Layout Sketch

In your readme, sketch the memory layout of your program. Every MIPS program is laid out the same way:

- The **text segment** (your code, everything after `.text`) begins at `0x00400000`.
- The **static data segment** (everything after `.data`, including your `.asciiz` strings) begins at `0x10010000`.
- The **heap** (dynamic memory) sits just above the static data and **grows upward**.
- The **stack** starts near `0x7FFFFFFC` and **grows downward**.

Label where each of **your** labels lives: `main:` is in the text segment, and each prompt string is in the data segment. Also say which segment `$sp` points into (the stack) and which the program counter `PC` points into (the text segment, at the instruction running now).

Here is a worked example for a tiny hello world program whose code is at `main:` and whose string is at `msg:`:

<!-- run: id=cs274-lab-mipsintro-2 viz=mips lang=mips -->
```
        .data
msg:    .asciiz "Hello, world!\n"

        .text
        .globl main
main:   li $v0, 4
        la $a0, msg
        syscall
        li $v0, 10
        syscall
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-mipsintro-2) <!-- code-viz link -->

```
High addresses
0x7FFFFFFC  +----------------------------+  <-- $sp starts here
            |           Stack            |
            |   (grows DOWNWARD)  |      |
            |                     v      |
            |............................|
            |                            |
            |      (unused memory)       |
            |                            |
            |............................|
            |                     ^      |
            |   (grows UPWARD)    |      |
            |           Heap             |
            +----------------------------+
0x10010000  |     Static Data (.data)    |
            |  msg: "Hello, world!\n"    |  <-- msg is at 0x10010000
            |  (first .data label gets   |
            |   the first data address)  |
            +----------------------------+
            |                            |
0x00400024  |   main: li $v0, 4          |  <-- your code starts here*
            |         la $a0, msg        |  <-- PC points somewhere in
            |         syscall            |      this text segment as
            |         li $v0, 10         |      your program runs
            |         syscall            |
0x00400000  +--- Text Segment (.text) ---+
Low addresses

* SPIM places a few startup instructions at 0x00400000 before
  jumping to your main label, so main may begin at 0x00400024;
  in MARS, main may begin right at 0x00400000.
```

Because `msg:` is the first label in `.data`, it sits at the very start of the static data segment, `0x10010000`. In your program, the first prompt begins at `0x10010000`, and the second begins right after the first string's characters, including its invisible `\0` terminator.

You can check these addresses in your simulator. Look at the data and text segment panes (in MARS, the Data Segment and Text Segment windows), and single-step while you watch `PC` and `$sp`.

Answer these in your readme next to your sketch:

**What address does your first prompt string label get in the simulator, and why does `la $a0, msg` load exactly that value into `$a0`?**

**At what address does your second string begin? Explain how the length of the first string (do not forget the `\0` terminator!) decides it.**

Also answer: step through the Hello World example in your simulator. As you step from instruction to instruction, what registers and memory values change?

## Quick Check

A checker script runs your program with the command-line SPIM simulator and checks three inputs, including the worked example `wps = 10`, `spw = 2` that gives `8`. Save [mipsintro_check.py]({{ site.baseurl }}/files/tests/mipsintro_check.py) beside your `.asm` file, install SPIM, then run:

```
python3 mipsintro_check.py your_program.asm
```

It prints `ok` for each case it passes and `FAIL` with the expected and actual values for each case it does not. It never changes your file. If you use MARS or another simulator from the readings, run the same three cases by hand and compare the answers.

## What to Turn In

Upload one submission in Canvas with:

- your `.asm` file
- a readme (text, PDF or Markdown) with your memory layout sketch (a photo or an ASCII drawing is fine), your answers to the two address questions, and your answer about stepping through Hello World

Name the files clearly and use one convention throughout. Leave out simulator output files, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each part of the program and each written answer, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- `10` and `2` print `8`. Try `0` and `0`, which should print `-12`.
- Each prompt ends with a new line, and each register has a comment saying what it holds.
- Your sketch names `main` and both prompt labels with addresses you checked in the simulator.
