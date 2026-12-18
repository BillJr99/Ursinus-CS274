<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsprocedures.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# MIPS Procedures

A procedure lets us write code once and call it from anywhere. To make that safe, every procedure follows the same rules about registers and the stack.

**By the end of today you can:**

- Read and write procedure calls
- Save and restore the stack when calling procedures
- Use registers and save registers according to the standard MIPS calling conventions

<details><summary>Speaker notes</summary>

This is where the stack deck pays off. Keep your diagram of pushes and pops nearby, along with the simulator and your reference sheet. Today's questions come from one short program, so read it carefully before we discuss.

</details>

## A Procedure Call

<!-- run: id=cs274-activity-mipsprocedures-1 viz=mips -->
```
.text
.globl main
 
main:
    # print user prompt string
    li $v0, 4
    la $a0, input
    syscall    
    
    # read integer - will be copied to v0
    li $v0, 5
    syscall

    # call procedure
    addi $a0, $v0, 0 # set a0 to the v0 value that the user just typed in
    jal add5
    
    # print the answer: be sure to set a0 before v0 so we don't lose it!
    addi $a0, $v0, 0 # print the value that add5 just returned as v0
    li $v0, 1
    syscall
    
    # exit
    li $v0, 10
    syscall  
    
add5:
    # Save one register on the stack
    addi $sp, $sp, -4
    sw $s0, 0($sp)
    
    # add 5 to the input argument, and set it to the return value
    li $s0, 5
    add $v0, $a0, $s0
    
    # Restore the register from the stack
    lw $s0, 0($sp)
    addi $sp, $sp, 4
    
    # return
    jr $ra
    
.data
input: .asciiz "Enter an integer\n"        
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsprocedures-1)

**Do:** Run the program, then step through it and watch `$a0`, `$v0`, `$ra` and `$sp` change.

<details><summary>Speaker notes</summary>

Point out the three parts of the call: the caller sets `$a0`, `jal` jumps and records where to come back, and the procedure puts its answer in `$v0`. Stepping is more useful than a quick run here.

</details>

## Questions about add5

**Discuss:**

- Why was it important to set `a0` prior to executing `syscall 1` above?
- Given that register values are 32 bits in size, why did we subtract 4 from the stack pointer prior to saving register `s0`, and add 4 back to it when restoring the register from memory?
- Why was it necessary to save register `s0` to the stack in the `add5` function?

**Do:** Write one sentence for each question, using the register names from the program.

<details><summary>Speaker notes</summary>

Give teams time to write before we compare. If answers stay vague, ask them to point at the line in the program they are explaining.

</details>

## Temporaries and Exit

**Discuss:**

- If we had used `t0` instead of `s0` in `add5`, would we have had to save it to the stack? What is the significance of this?
- Why is the `syscall 10` call important in this code? What would happen if it was not present?

**Do:** Change `s0` to `t0` in the program and run it. Then delete the `syscall 10` lines and run it again.

<details><summary>Speaker notes</summary>

Have each team report what they saw, then ask them to explain it using the idea of who is responsible for each register. We write that rule down on the recap slides.

</details>

## Writing a Procedure

<!-- run: id=cs274-activity-mipsprocedures-2 viz=mips -->
```
.text
.globl main
 
main:
    la $t0, val1
    la $t1, val2
    
    lw $t2, 0($t0)
    lw $t3, 0($t1)
    
    sw $t2, 0($t1)
    sw $t3, 0($t0)
    
    # exit
    li $v0, 10
    syscall  
    
.data
val1: .word 5
val2: .word 6
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsprocedures-2)

**Discuss:** What does this program do?

**Do:** Modify this program to execute the algorithm in a procedure, using the argument registers to correspond to the two memory addresses to be swapped. Call the procedure from `main`.

<details><summary>Speaker notes</summary>

Ask what the registers hold at each step: some hold addresses and some hold values. For the procedure, the arguments are addresses, so decide which registers carry them before writing any code. Then ask whether your procedure needs to touch the stack.

</details>

## The Calling Convention

Who uses which register:

| Registers | Purpose | Who must preserve them |
|---|---|---|
| `$a0` - `$a3` | Arguments into a procedure | Caller (they may be overwritten) |
| `$v0` - `$v1` | Return values out of a procedure | Nobody: they carry the answer back |
| `$t0` - `$t9` | Temporaries | Caller: save them yourself before `jal` if you still need them |
| `$s0` - `$s7` | Saved values | Callee: a procedure that uses one must save and restore it on the stack |
| `$ra` | Return address, set by `jal` | Callee, but only if it calls another procedure |
| `$sp` | Stack pointer: address of the top stack word | Callee: whatever you subtract, add back before `jr $ra` |

**Do:** Mark each line of `add5` with the row of this table that explains it.

<details><summary>Speaker notes</summary>

Use this table to check the answers to the questions from earlier. The last column is the one to remember.

</details>

## The Call and Return Recipe

1. Caller places arguments in `$a0`-`$a3`, then executes `jal proc` (sets `$ra` = PC + 4 and jumps).
2. Callee prologue: make room and save what the convention requires, for example `addi $sp, $sp, -8`, `sw $ra, 4($sp)`, `sw $s0, 0($sp)`. Each saved register is one word = 4 bytes, and the stack grows *downward*.
3. Callee does its work and puts the result in `$v0`.
4. Callee epilogue: restore in reverse: `lw $s0, 0($sp)`, `lw $ra, 4($sp)`, `addi $sp, $sp, 8`, then `jr $ra`.
5. Caller finds the answer in `$v0`. Micro-example: `add5` above saved one register, so it moved `$sp` by exactly 4 down and 4 back up.

The stack frame during the callee (higher addresses at the top; `$sp` points at the last word pushed):

```
higher addresses
+------------------------+
|  caller's frame        |
+------------------------+  <- $sp before the call
|  saved $ra             |   4($sp)
+------------------------+
|  saved $s0             |   0($sp)
+------------------------+  <- $sp during the callee (after addi $sp, $sp, -8)
|  (free space)          |
lower addresses ... the stack grows DOWN
```

**Do:** Check your swap procedure against the five steps.

<details><summary>Speaker notes</summary>

The picture is the one from the stack deck with real registers in it. Save what you use, restore in reverse order, and leave `$sp` where you found it.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Caller / Callee | The procedure making the call / the procedure being called. |
| `jal` | Jump-and-link: saves the return address (PC + 4) in `$ra`, then jumps. |
| `jr $ra` | Jump-register: returns by setting the PC to the address in `$ra`. |
| Stack frame (activation record) | The block of stack memory one procedure call uses for its saved registers and locals. |
| Prologue / Epilogue | The entry code that saves registers / the exit code that restores them, in reverse order. |
| Caller-saved vs. callee-saved | `$t` registers are the caller's problem; `$s` registers, `$sp`, and `$ra` are the callee's. |
| Calling convention | The shared agreement about registers and the stack that lets any procedure call any other. |
| Push / Pop | Push = `addi $sp, $sp, -4` + `sw`; pop = `lw` + `addi $sp, $sp, 4`. |

**Exit question (in your notebook):** Which registers does your swap procedure have to save, and why?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next time a procedure calls itself, and `$ra` becomes the interesting register.

</details>
