<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-stack.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The MIPS Stack

Procedures need somewhere to keep saved registers, local values and return addresses. The stack is that place, and it follows a few simple rules.

**By the end of today you can:**

- Say which way the stack grows, and why
- Push and pop one value or several with `$sp`
- Draw the stack as one procedure calls another
- Say when a procedure must save `$ra`

<details><summary>Speaker notes</summary>

This is the idea that makes procedures work, so we take it slowly. You will use it in the procedures lab and again in the recursion lab. Keep a MIPS reference sheet open, and have a marker ready, because most of today is drawing.

</details>

## The Stack in Memory

![MIPS Stack Diagram](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/stack.svg)

**Discuss:** In which direction does the stack grow? Why do you think this is? In other words, why not have it grow in the same direction as the heap?

**Do:** Point to the stack, the heap and the free space between them on the diagram.

<details><summary>Speaker notes</summary>

Have teams commit to an answer before anyone speaks. The reason has to do with the free space between the two regions, so steer them to ask what happens to that space as each one grows. We met the memory map in the MIPS intro lab.

</details>

## Push and Pop

| Rule | Micro-example |
|---|---|
| The stack grows DOWNWARD, from high addresses toward low ones. The heap grows upward toward it. | If `$sp` = `0x7FFFEFFC`, pushing moves it to `0x7FFFEFF8` |
| Push one word: subtract 4 from `$sp`, then store. | `addi $sp, $sp, -4` then `sw $s0, 0($sp)` |
| Pop one word: load, then add 4 back to `$sp`. | `lw $s0, 0($sp)` then `addi $sp, $sp, 4` |
| Push n registers at once: subtract 4n, then store at offsets 0, 4, 8, ... | Two values: `addi $sp, $sp, -8`; `sw $s0, 0($sp)`; `sw $s1, 4($sp)` |
| Last in, first out: restore in the reverse order you saved, and leave `$sp` exactly where you found it. | A procedure that does `-8` on entry must do `+8` before `jr $ra` |
| Save `$ra` on the stack whenever your procedure calls another one (including itself). | If `f1` calls `f2`, `f1` saves `$ra`; a leaf procedure like `f2` need not |

**Discuss:** What MIPS instructions would save a value to the stack? How would you save two values?

**Do:** Without looking at the table, write the instructions that save `$s0` and `$s1`. Then compare.

<details><summary>Speaker notes</summary>

The table is a one-page summary, so students should be able to rebuild any row from the first one. Notice that `$sp` moves first, then the store happens. Doing it in the other order overwrites a value that is already there.

</details>

## Two Calls Deep

Suppose a function `f1` saves three values to the stack, and then calls a function `f2`, which saves two more. This is the memory map:

```
high addresses
+---------------------+  0x7FFFFFFF-ish
|  stack (grows down) |
|    f1: word 3       |
|    f1: word 2       |
|    f1: word 1       |   <- $sp after f1's pushes (-12)
|    f2: word 2       |
|    f2: word 1       |   <- $sp during f2 (-8 more, -20 total)
|         |           |
|         v           |
|                     |
|         ^           |
|         |           |
|  heap (grows up)    |
+---------------------+
|  data (globals)     |
+---------------------+
|  text (your code)   |
+---------------------+
low addresses
```

**Discuss:** What does the stack look like, and where does the stack pointer point, after each function call?

**Do:** Cover the diagram, and draw the stack after `f1` pushes, and again after `f2` pushes. Then uncover it and check.

<details><summary>Speaker notes</summary>

Have a team draw this on the board before we reveal the picture. The point to leave them with: all the words one call pushes are popped as a unit when it returns, and that unit is called a stack frame.

</details>

## Does a Procedure Save `$ra`?

**Discuss:** Do `f1` and `f2` need to save the return address register `$ra` to the stack? Why or why not?

**Do:** Trace what `$ra` holds after `f1` calls `f2` with `jal`, and say what `f1` loses if it did not save it.

<details><summary>Speaker notes</summary>

This is the question people get wrong in the recursion lab. Ask them what a second `jal` does to `$ra`. The rule on the earlier slide is the short answer, but I want them to see why it is true.

</details>

## Your Turn

**Do:** Write a program that calls a procedure, which then calls another procedure, saving registers to the stack along the way. Diagram your call stack and share it with the class.

**Discuss:** Compare diagrams with another team. Where do they differ, and which one is right?

<details><summary>Speaker notes</summary>

Walk around and check three things in each program: `$sp` moved by the same amount on the way in and out, registers restored in reverse order, and `$ra` saved by the procedure that calls another one. Run one team's program in the simulator and step through it while the class watches `$sp`.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Stack | The last-in-first-out memory region used for saved registers, locals and return addresses. |
| Stack pointer (`$sp`) | Register 29: always holds the address of the newest (lowest) word on the stack. |
| Push / Pop | Adding a word to the stack (move `$sp` down, store) / removing one (load, move `$sp` up). |
| Stack frame | All the words one procedure call pushed; popped as a unit when it returns. |
| Heap | The region for dynamically allocated data. It grows upward, opposite the stack, so they share free space. |
| LIFO | Last in, first out: the most recently pushed word is the first one popped. |
| Word alignment | Stack pushes move `$sp` in multiples of 4 because registers are 4 bytes. |

**Exit question (in your notebook):** Why must a procedure leave `$sp` exactly where it found it?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next we write real procedures in the Procedures lab, and this page is the reference you will use.

</details>
