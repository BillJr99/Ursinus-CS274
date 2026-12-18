<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsrecursion.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Recursion in MIPS

A recursive procedure calls itself. Everything you know about the stack and `$ra` has to work for that to be safe, so this is the best test of whether those rules make sense.

**By the end of today you can:**

- Use recursion properly and save the stack
- Diagram a call stack trace for a given program
- Say why a recursive procedure must save `$ra`

<details><summary>Speaker notes</summary>

This is the last of the procedure decks, so expect to lean on the stack and procedure rules. Have a marker or a whiteboard ready, because the call stack diagram is the main task today.

</details>

## A Recursive Algorithm

This program reads an integer x and prints its factorial ([source gist](https://gist.github.com/Peng-YM/be70d28079833bd701b05a5ce7772ff1)).

```
.data
    prompt: .asciiz "Input an integer x:\n"
    result: .asciiz "Fact(x) = "
.text
main:
    # show prompt
    li        $v0, 4
    la        $a0, prompt
    syscall
    # read x
    li        $v0, 5
    syscall
    # function call
    move      $a0, $v0
    jal      factorial       # jump factorial and save position to $ra
    move      $t0, $v0        # $t0 = $v0
    # show prompt
    li        $v0, 4
    la        $a0, result
    syscall
    # print the result
    li        $v0, 1        # system call #1 - print int
    move      $a0, $t0        # $a0 = $t0
    syscall                # execute
    # return 0
    li        $v0, 10        # $v0 = 10
    syscall


.text
factorial:
    # base case -- still in parent's stack segment
    # adjust stack pointer to store return address and argument
    addi    $sp, $sp, -8
    # save $s0 and $ra
    sw      $s0, 4($sp)
    sw      $ra, 0($sp)
    bne     $a0, 0, else
    addi    $v0, $zero, 1    # return 1
    j fact_return

else:
    # backup $a0
    move    $s0, $a0
    addi    $a0, $a0, -1 # x -= 1
    jal     factorial
    # when we get here, we already have Fact(x-1) store in $v0
    multu   $s0, $v0 # return x*Fact(x-1)
    mflo    $v0
fact_return:
    lw      $s0, 4($sp)
    lw      $ra, 0($sp)
    addi    $sp, $sp, 8
    jr      $ra
```

**Do:** Run it for x = 3 and step through it, watching `$sp` and `$ra`.

<details><summary>Speaker notes</summary>

Walk the base case and the recursive case separately. Ask where the program stops recursing and what happens to the saved registers on the way back out.

</details>

## The Call Stack

**Discuss:** What registers did `factorial` save to the stack, and why? In particular, why did it save `ra`?

**Do:** Draw a call stack for a call to `factorial(3)`. Then open the reveal and compare.

<details><summary>Solution</summary>

The call stack for `factorial(3)` at its deepest moment, which is the call `factorial(0)`. The stack grows downward. Each call makes a frame of 8 bytes that saves `$ra` at offset 0 and the caller's `$s0` at offset 4. The program stops recursing at `factorial(0)`, so there are four frames:

```
higher addresses
+------------------------------------+
| main's frame                       |
+------------------------------------+
| factorial(3): $ra = back in main   |
|               saved $s0 = main's   |
+------------------------------------+
| factorial(2): $ra = else in fact   |
|               saved $s0 = 3        |
+------------------------------------+
| factorial(1): $ra = else in fact   |
|               saved $s0 = 2        |
+------------------------------------+
| factorial(0): $ra = else in fact   |
|               saved $s0 = 1        |   <- $sp (base case: returns v0 = 1)
+------------------------------------+
lower addresses

unwinding: factorial(0) returns 1 -> factorial(1) computes 1*1 = 1 -> factorial(2) computes 2*1 = 2 -> factorial(3) computes 3*2 = 6
```

Each frame holds its own `n` in `$s0` while it waits for the call below it. That is why the next call saves `$s0` first: the value in `$s0` belongs to the caller, so it is stored in the new frame and restored on the way out.

</details>

<details><summary>Speaker notes</summary>

Have teams draw before anyone opens the reveal. Count frames as you go, then watch the answer come back out as they unwind. Check that every team has four frames and has noticed that `factorial(0)` gets a frame too.

</details>

## Break It on Purpose

**Discuss:** Remove `ra` from the stack and re-run this program. What happens, and why?

**Do:** Comment out the `sw $ra` and `lw $ra` lines, run the program with x = 3, and describe what you see.

<details><summary>Speaker notes</summary>

Have a prediction on the board first. Then ask what `jal` writes into `$ra` each time it runs, and what that does to the first return.

</details>

## Another Recursion

**Discuss:** How might one implement the Fibonacci sequence?

**Do:** Write a recursive `fib` procedure in MIPS. Draw its call stack for `fib(3)` before you run it.

<details><summary>Speaker notes</summary>

Two base cases and two recursive calls make this harder than factorial, and the second call needs the first result saved. Ask what has to be on the stack between the two calls.

</details>

## Key Rules

| Rule | Micro-example (factorial) |
|---|---|
| A recursive procedure calls `jal`, and `jal` overwrites `$ra`, so `$ra` MUST be saved to the stack in the prologue and restored in the epilogue. | Without it, `factorial` returns to itself forever (or crashes) |
| Save any argument you will still need *after* the recursive call, because `$a0` gets overwritten too. | Copy n into `$s0` before the call, and save the caller's `$s0` first; after `jal factorial` returns (n-1)!, compute n × (n-1)! |
| Every recursion needs a base case that returns without another call. | if n == 0, set `$v0` = 1 and return |
| Each call gets its OWN stack frame; depth n recursion uses n frames of stack space. | `factorial(3)` stacks 4 frames (down to `factorial(0)`) of (saved `$ra`, saved caller's `$s0`): 8 bytes each = 32 bytes |
| Results flow back through `$v0` as the frames unwind, last call first. | 1 → 1 × 1 = 1 → 2 × 1 = 2 → 3 × 2 = 6 |

The recursive skeleton, step by step:

1. Prologue: `addi $sp, $sp, -8`; `sw $s0, 4($sp)`; `sw $ra, 0($sp)`.
2. Base case test: `bne $a0, 0, else`; if `$a0` is 0, set `$v0` = 1 and skip to the epilogue.
3. Recurse: `move $s0, $a0` (keep n); `addi $a0, $a0, -1`; `jal factorial`.
4. Combine: multiply `$s0` by `$v0` with `multu`, and move the result into `$v0` with `mflo`.
5. Epilogue: `lw $s0, 4($sp)`; `lw $ra, 0($sp)`; `addi $sp, $sp, 8`; `jr $ra`.

**Do:** Compare your `fib` with the skeleton, and mark where it needs a second save.

<details><summary>Speaker notes</summary>

This is a recap, so use it to check your own work after you try. If your program looks different from the skeleton but gives the right answer, that is fine.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Recursion | A procedure that calls itself on a smaller version of the problem. |
| Base case | The input for which the procedure answers directly, ending the chain of calls. |
| Call stack | The stack of frames for every call currently in progress, deepest call on top (lowest address). |
| Stack frame | One call's saved registers (at minimum `$ra`, plus any register the call changes, such as `$s0`) on the stack. |
| Unwinding | The return phase: frames pop off and partial results combine into the final answer. |
| Stack overflow | Running out of stack memory, e.g. when a missing base case recurses forever. |
| Call stack trace (diagram) | A drawing of the frames on the stack at some instant, like the one in the reveal above. |

**Exit question (in your notebook):** What goes wrong if a recursive procedure has no base case?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next we use the stack and pointers for data structures.

</details>
