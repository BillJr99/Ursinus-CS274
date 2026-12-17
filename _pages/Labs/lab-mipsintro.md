---
layout: assignment
permalink: /Labs/MIPSIntro
title: "CS274: Computer Architecture - Introduction to MIPS Programming"


info:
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
    - weight: 12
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
      preemerging: "The question is not answered"
      beginning: "The address is guessed or copied from the example without checking the simulator"
      progressing: "The address is correct but the explanation of la is vague"
      proficient: "The answer gives the first label's address from the simulator (0x10010000) and explains that la loads the label's address into $a0"
    - weight: 10
      description: "Address of the second string and the terminator"
      preemerging: "The question is not answered"
      beginning: "The address is off by the length of the terminator, or is stated without any arithmetic"
      progressing: "The address is right but the \\0 byte is not accounted for in the explanation"
      proficient: "The answer gives the second string's address and shows it equals the first address plus the first string's length including the invisible \\0 terminator"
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
      proficient: "Submitted as a single submission in Canvas, using an .asm file and a readme (text, PDF, or Markdown); every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the program comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the program comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each block of the program is commented with what it does (prompt, read, compute, print, exit), and the readme holds the memory layout sketch and the answers to the two address questions; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the .asm source file and the readme with the memory layout sketch and the two address answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no simulator output files, IDE or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The program runs in the order prompt, read, compute, print, exit with the .data section before .text, and the readme puts the sketch before the two answers"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

The Flesch-Kincaid Reading Level is a measurement of the writing level of text.  It calculates the recommended grade level for the reader of the text.  The formula uses floating point vlues, but for simplicity, we'll modify the formula to use integers instead for this lab:

<span>\\(gradeLevel \approx wps + 5 \times spw - 12\\)</span>

Where `wps` is the number of words per sentence, and `spw` is the number of syllables per word in the text.  In this lab, you will write a MIPS assembly program to compute the Flesch-Kincaid Reading Level, given these values as inputs.

We'll use integers today because integers and floating point values are represented differently under the hood, so, as you'll soon learn, they use different instructions in the language to perform arithmetic on them!

### What to Do

#### Writing Your Program

Begin by writing a blank MIPS assembly program:

```
.text
.globl main
```

#### Reading User Input
Begin by prompting the user to input integer values fomr `wps` and `spw` using a `syscall`.  To perform the syscall that prints the prompt to the screen, set `$v0` to 4 using the `li` instruction, set `$a0` to your prompt label using the `la` instruction, and call `syscall`.  In your `.data` section, you can declare your string variables.  Be sure to add a `\n` to the end of your string to print a newline!  This will look like the following:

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

Read in an integer using `syscall`, but this time merely set `$v0` to 5.  `$v0` will contain the integer the user types in when finished.  Repeat this process for each variable you wish to input: prompt the user, read an integer, and copy that integer into a register to save it (you can `add $t0, $v0, $zero` to copy `$v0` into `$t0`, but be sure to use a different register for `wps` and `spw`).

Keep in mind that the register `$v0` is overwritten by the user's input when you type in an integer value, so you'll need to reset `$v0` before making the next `syscall`.  

#### Computing the Formula

Use the R type instructions `add`, `sub`, and the pseudoinstruction `mul` (we will learn how MIPS processors multiply numbers later), calculate the grade level using the formula and the registers containing `wps` and `spw`.

#### Outputting the Result

To print an integer, invoke `syscall` with `$v0` set to 1, and `$a0` containing the value you wish to print.  Print the grade level.

#### Summary

The general strategy is as follows:

1. Perform a `syscall` number 4 to print a message prompting the user to input `wps`.
2. Perform a `syscall` number 5 to read in an integer.
3. Copy that value from `$v0` to a temporary register that will represent the `wps` value.
4. Perform a `syscall` number 4 to print a second message prompting the user to input `spw`.
5. Perform a `syscall` number 5 to read in an integer.
6. Copy that value from `$v0` to another temporary register that will represent the `spw` value.
7. Load your formula constants (the `12` and the `5` in the formula above) into temporary registers using `li` instructions.
8. Using the `add`, `sub`, and `mul` instructions, compute the formula into a new temporary register.  Be aware of order of operations!
9. Copy your answer into the `$a0` register, and perform a `syscall` number 1 to print an integer (the one stored in `$a0`).  This will print your result.
10. Perform a `syscall` number 10 to quit the program.
11. In the `.data` section, create two strings to hold your prompt messages (including a `\n` character for each).

### Memory Layout Sketch

As part of your readme, include a **sketch of the memory layout of your MIPS program**.  Every MIPS program is laid out in memory according to a standard convention:

- The **text segment** (your code -- everything after `.text`) begins at address `0x00400000`.
- The **static data segment** (everything you declare after `.data`, including your `.asciiz` string literals) begins at address `0x10010000`.
- The **heap** (dynamically allocated memory) sits just above the static data and **grows upward** toward higher addresses.
- The **stack** starts near `0x7FFFFFFC` and **grows downward** toward lower addresses.

In your sketch, label where each of **your** labels lives: your `main:` label belongs in the text segment, and each of your prompt strings belongs in the data segment.  Also label which segment each of the following points into: the stack pointer `$sp` (the stack) and the program counter `PC` (the text segment, at whichever instruction is currently executing).

Here is a fully worked example for a tiny "hello world" program whose code is at `main:` in the text segment and whose string is at `msg:` in the data segment:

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

Notice that because `msg:` is the first (and only) label in the `.data` section, it is placed at the very start of the static data segment, `0x10010000`.  In *your* program, you have two prompt strings; the first begins at `0x10010000`, and the second begins right after the first string's characters (including its invisible terminating `\0` byte).

You can **verify these addresses in your MIPS simulator**: look at the data segment and text segment displays (in JsSpim and QtSpim, these are shown as panes; in MARS, use the Data Segment window and the Text Segment window).  Single-step your program and watch the `PC` and `$sp` registers to confirm which segments they point into.

Answer these questions in your readme along with your sketch:

**What address does your first prompt string label get in the simulator, and why does `la $a0, msg` load exactly that value into `$a0`?**

**At what address does your second string begin?  Explain how the length of the first string (don't forget the `\0` terminator!) determines this address.**

This sketch and your answers are assessed as part of the **Writeup and Submission** portion of the rubric.

## What to Turn In

- **Files:** your `.asm` source file and a readme that holds your memory layout sketch and your answers to the two address questions.
- **Where and format:** Upload one submission in Canvas: the `.asm` file and the readme (text, PDF, or Markdown). A photo or ASCII drawing of the sketch is fine.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** simulator output files, IDE or OS files, and old copies of your program, and no secrets, passwords, or personal data.
