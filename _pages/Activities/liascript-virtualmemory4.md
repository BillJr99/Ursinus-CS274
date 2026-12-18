<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-virtualmemory4.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Virtual Memory: Mapping a C Program to Memory

Now we take a C program and ask which section of memory each piece of it compiles to, and how a loader could place it anywhere in physical memory.

**By the end of today you can:**

- Say which section each part of a C program compiles to
- Explain why uninitialized globals are placed late
- Compute a physical address from a logical address and a load address

<details><summary>Speaker notes</summary>

This builds on the last two decks. The video of the compile example is linked below, and it is worth watching once together before the questions.

</details>

## The Example

[![An example C program that allocates two integers, adds them together, and stores their sum in an uninitialized global variable](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/activity-virtualmemory/CompileExample1-still.png)](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/activity-virtualmemory/CompileExample1.mp4)

**Discuss:** To what sections does each highlighted portion of code compile in a C program?

**Do:** Watch the video, and list each highlighted line with its section.

<details><summary>Speaker notes</summary>

Pause the video at each highlight and have teams call out the section before the narration does. The sections to listen for are text, initialized data, uninitialized data, stack and heap.

</details>

## Uninitialized Globals

**Discuss:** Uninitialized global variables get linked together at a common memory address across all the code modules in your program. So, if you have two globals with the same name, they end up pointing to the same memory address. Why can't we immediately place an uninitialized global variable on the stack or data section of a module as soon as we see it, and where might we place it instead?

**Do:** Write a two-module example where this matters.

<details><summary>Speaker notes</summary>

The key fact is already in the question: two modules, one name, one address. Ask what the compiler of module A knows about module B.

</details>

## Stack and Heap Sizes

**Discuss:** How much memory should we allocate to the stack and how much to the heap? In other words, how should we divide up our available memory among these regions?

**Do:** Pick a split for a program that recurses deeply, and a split for a program that builds a huge list. Compare.

<details><summary>Speaker notes</summary>

There is no single right answer, and that is the point. This is why the two regions grow toward each other from opposite ends, and share the free space between them.

</details>

## Logical and Physical Addresses

**Discuss:** What is the address of the two `malloc`'ed values? How about the integer variables `a` and `b`?

**Discuss:** Suppose this program was loaded at physical location `0x00000100`. What would be the actual physical addresses of the two `malloc`'ed values? What mathematical operator would we need to apply to the logical address of each `malloc`'ed space?

**Do:** Compute the physical address for each, and show your arithmetic.

Hint: the warmup question shows the starting address of each region of a program.

<details><summary>Speaker notes</summary>

Read the starting addresses off the warmup together first. Then stress that the program itself never changes: only the number added at load time does.

</details>

## Reaching the Heap

**Discuss:** When you access `a` and `b`, what accesses take place to get to the heap?

**Do:** Trace the memory reads from `a` to the heap value, and label each as stack or heap.

<details><summary>Speaker notes</summary>

Count the memory accesses out loud. Every extra step costs time, which is why the next unit is about making those accesses fast.

</details>
