<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-virtualmemory2.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Virtual Memory: A Logical Address Space

Every program we compile has the same layout, but many programs share one machine. A record player is a surprisingly good picture of how we can let them coexist.

**By the end of today you can:**

- Explain why memory is split into a stack and a heap that grow toward each other
- Say why a consistent layout and a logical address space make it possible to run several programs
- Describe how a program's logical addresses could be placed in physical memory

<details><summary>Speaker notes</summary>

This is the first of three short pieces on virtual memory. Today is an analogy, and the next two decks map it onto real MIPS and C programs. Do not hurry the analogy: if the record player makes sense, the rest of the unit follows from it.

</details>

## The Record Player

<img src="https://www.vinylrecordlife.com/wp-content/uploads/2020/07/VINYL-RECORD-LIFE-TRACK-LISTING-1024x683.jpg?ezimgfmt=ng:webp/ngcb2" alt="Record showing tracks from vinylrecordlife.com">

Think of the record as memory, and each track as a program.

**Discuss:** How might you describe to someone where to put the needle on the record to play the beginning of Track (program!) 1? How about the beginning of Track 2?

**Do:** Write your description for each track on the board, in words a stranger could follow.

<details><summary>Speaker notes</summary>

Let teams argue about what a good description is. Some will point to the grooves, some will measure. Both are fine, and we compare them on the next slide.

</details>

## What Do You Need to Keep Track Of?

**Discuss:** What do you need to keep track of to know where the beginning of each song is located?

**Do:** Where would you position the needle on the record to play Track 3 starting from the 1 minute mark?

<details><summary>Speaker notes</summary>

Steer toward two numbers: where the track starts, and how far into it you want to go. Say out loud that the second number does not change when the first one does. That separation is the whole idea behind logical and physical addresses.

</details>

## Without the Grooves

**Discuss:** Suppose you could not see the grooves for the start of each track on the record, but you knew that each song was exactly 5 minutes long. How could this help you to place the needle to play the third song from the beginning?

**Do:** Write the needle position as a formula in the track number.

<details><summary>Speaker notes</summary>

If every program had a fixed, known size, we could compute where it starts. Real programs differ in size, so next time we ask what the machine needs to remember instead of a formula.

</details>

## Back to Memory

**Discuss:** How might we apply this idea to the memory layout of our programs so that we can compile them with a consistent layout, but also load multiple programs at the same time?

**Do:** Draw one memory with two programs loaded. Mark each program's start, and label where the stack and heap of each one sit.

<details><summary>Speaker notes</summary>

Name the pieces for them: a logical address is a position within a program, and the starting position of the program in physical memory is added to it. We use that in the next deck with a real compiled program.

</details>
