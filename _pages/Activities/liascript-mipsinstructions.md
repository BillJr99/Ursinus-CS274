<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsinstructions.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The MIPS Assembly Language and Instructions

MIPS has only a few dozen instructions, in just three formats. That small size is on purpose, and it is what makes the language easy to learn and fast to build in hardware.

**By the end of today you can:**

- Write a simple program using the instructions of the MIPS Assembly Language
- Identify the three instruction formats
- Relate the relatively few instructions and formats to the regularity of the language design
- Explain the function of a system call
- Differentiate between registers and memory

<details><summary>Speaker notes</summary>

This is our first day of assembly, so go slowly. Have the simulator open, and have a MIPS reference sheet (the green sheet) next to you. We start by reading a program before we learn any rules about it.

</details>

## A First Program

`A = 5 + 10`

<!-- run: id=cs274-activity-mipsinstructions-1 viz=mips -->
```
.text

.globl main

main:
    li $t0, 5
    li $t1, 10
    add $t2, $t0, $t1
    
    # exit
    li $v0, 10
    syscall    
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsinstructions-1)

**Discuss:** Using your best guess, write comments for each line of code. What do you think they do?

**Do:** Save and import this program into the MIPS Simulator and run it. What happens?

<details><summary>Speaker notes</summary>

Do not explain anything yet. Let teams guess from the names alone, then check the guesses in the simulator by watching the registers. Wrong guesses are useful here.

</details>

## Arithmetic and Memory Instructions

| Instruction | Note | Type | Example | Effect |
|---|---|---|---|---|
| add | Add two registers | R | `add $t1, $t2, $t3` | t1 = t2 + t3 |
| subtract | Subtract two registers | R | `sub $t1, $t2, $t3` | t1 = t2 - t3 |
| add immediate (constant) | Add a register and a 16-bit value | I | `addi $t1, $t2, 10` | t1 = t2 + 10 |
| load word | Load from memory at address register + immediate into a register | I | `lw $s0, 4($sp)` | s0 = *(sp + 4) |
| store word | Store a register to memory at address register + immediate | I | `sw $s0, 4($sp)` | *(sp + 4) = s0 |
| load immediate | Store a 16-bit value in the lower half of a 32-bit register | I | `li $t0, 100` | t0 = 100 |
| load upper immediate | Store a 16-bit value in the upper half of a 32-bit register | I | `lui $t0, 100` | t0 = (100 << 16) |

**Discuss:**

- Why do you think there are three different types of instructions (R, I and J)? Why couldn't they all use the same format?
- Suppose you have two values in memory, and you wish to add them together. How do you do it?

**Do:** Find each instruction above in the program you just ran, and mark its type.

<details><summary>Speaker notes</summary>

The table is a reference, so do not read it aloud. Point out the Type column and ask what the R and I rows have in common. For the second question, have teams list the steps in order before naming any instruction.

</details>

## Logic and Shift Instructions

| Instruction | Note | Type | Example | Effect |
|---|---|---|---|---|
| and | Bitwise and two registers | R | `and $t1, $t2, $t3` | t1 = t2 & t3 |
| or | Bitwise or two registers | R | `or $t1, $t2, $t3` | t1 = t2 \| t3 |
| nor | Bitwise nor two registers | R | `nor $t1, $t2, $t3` | t1 = ~(t2 \| t3) |
| and immediate | Bitwise and a register and a value | I | `andi $t1, $t2, 4` | t1 = the value at the third least significant bit of t2 |
| or immediate | Bitwise or a register and a value | I | `ori $t1, $t2, 7` | t1 = the value of t2 but the least three significant bits are set to 1 |
| shift left logical | Shift the bits of a register left | R | `sll $t1, $t2, 1` | t1 = t2 << 1 = t2 * 2 |
| shift right logical | Shift the bits of a register right | R | `srl $t1, $t2, 1` | t1 = t2 >> 1 = t2 / 2 |
| not | ??? | ??? | ??? | ??? |

**Discuss:** The `not` instruction does not exist in the language set. What other bitwise instruction could you use to re-create a `not` behavior?

**Do:** Fill in the `not` row using only instructions from this table, and test it on a value in the simulator.

<details><summary>Speaker notes</summary>

Have teams write a truth table for `not` and compare it with the `nor` and `or` rows. Ask what a second operand would have to be.

</details>

## Decision Instructions

| Instruction | Note | Type | Example | Effect |
|---|---|---|---|---|
| branch if equal | Move the program counter to its current location (the next instruction to execute) plus four times the immediate (a word offset; can be specified as a label) if the registers are equal | I | `beq $t1, $t2, 8` | t1 == t2? PC = PC + 4 + 4*8 : PC = PC + 4 |
| branch if not equal | Move the program counter to its current location (the next instruction to execute) plus four times the immediate (a word offset; can be specified as a label) if the registers are NOT equal | I | `bne $t1, $t2, 8` | t1 != t2? PC = PC + 4 + 4*8 : PC = PC + 4 |
| set if less than | Set the result to 1 if the source register is less than the target register, 0 otherwise | R | `slt $t1, $t2, $t3` | t2 < t3 ? t1 = 1: t1 = 0 |
| set if less than immediate | Set the result to 1 if the source register is less than the immediate, 0 otherwise | I | `slti $t1, $t2, 1` | t2 < 1 ? t1 = 1: t1 = 0 |
| branch if less than | ??? | ??? | ??? | ??? |

**Discuss:** Similarly, the "branch if less than" instruction `blt` is a pseudoinstruction, and does not exist as a machine level language. Instead, it translates to other existing MIPS instructions. How could you implement this using two MIPS instructions?

**Do:** Write your two instructions, and fill in the `blt` row.

<details><summary>Speaker notes</summary>

Ask what each existing instruction in this table can compare and what it can only test for. The conditionals deck uses this idea in every `if`, so we do not need to finish it now.

</details>

## Jump Instructions

| Instruction | Note | Type | Example | Effect |
|---|---|---|---|---|
| jump | Set the program counter to the jump target (augmented by the first 4 bits of the current program counter, and assuming the last two bits are 0 for word alignment) | J | `j loop` | Set PC to the address of loop |
| jump and link (function call) | Same as jump, but set the jr register to the current program counter (the next instruction to execute) to enable a return | J | `jal factorial` | Set PC to the address of factorial, set `$ra` to PC+4 |
| jump register (return) | Set the program counter to the value in the register | R | `jr $ra` | Set the PC to the value of `$ra` |

**Do:** Pick a jump instruction and say, in one sentence, what the program counter does.

<details><summary>Speaker notes</summary>

We only name these today. Branches and jumps get their own sessions on conditionals, iteration and procedures.

</details>

## Registers

| Register | Number | Type |
|---|---|---|
| `$zero` | 0 | 0 |
| `$at` | 1 | Assembler Temporary |
| `$v0` - `$v1` | 2 - 3 | Return Values |
| `$a0` - `$a3` | 4 - 7 | Procedure Arguments |
| `$t0` - `$t7` | 8 - 15 | Temporary Registers |
| `$s0` - `$s7` | 16 - 23 | Saved Registers (procedures must restore these values before returning) |
| `$t8` - `$t9` | 24 - 25 | Temporary Registers |
| `$k0` - `$k1` | 26 - 27 | Kernel Registers |
| `$gp` | 28 | Global Pointer (procedures must restore) |
| `$sp` | 29 | Stack Pointer (procedures must restore) |
| `$fp` | 30 | Frame Pointer (procedures must restore) |
| `$ra` | 31 | Return Address |

**Discuss:**

- What do you think is the difference between the `t` registers and the `s` registers?
- When might you use a `t` register as opposed to an `s` register in your program?

**Do:** Look at the Type column and decide which registers you would use for the sum in the first program.

<details><summary>Speaker notes</summary>

Do not give the t versus s rule yet. Have teams use the Type column and make a guess. The procedures deck revisits it with a real example, and the full rule is on the recap slide.

</details>

## System Calls

`printf("Hello, world!");`

<!-- run: id=cs274-activity-mipsinstructions-2 viz=mips -->
```
        .text
    
        .globl main
    
main:
    # print
    li $v0, 4
    la $a0, msg
    syscall
    
    # exit
    li $v0, 10
    syscall

        .data
msg:    .asciiz "Hello, world!"  
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsinstructions-2)

**Discuss:** What do you think system call number 4 does, and what do you think system call number 10 does?

**Do:** Save and import this program into the MIPS Simulator and run it. What happens? Then look up both numbers in the system call table.

<details><summary>Speaker notes</summary>

Both calls use the same pattern: put a number in `$v0`, and then run `syscall`. Ask what `$a0` is doing in the first one before they check the table.

</details>

## Instruction Fields

Every MIPS instruction, no matter what it does, is exactly 32 bits long. Those 32 bits are chopped up into *fields*, and each field always lives at the same bit positions within its format. Bit 31 is the leftmost (most significant) bit, and bit 0 is the rightmost.

| R Format Field | opcode | rs | rt | rd | shamt | funct |
|---|---|---|---|---|---|---|
| Bit positions | 31-26 | 25-21 | 20-16 | 15-11 | 10-6 | 5-0 |
| Width (bits) | 6 | 5 | 5 | 5 | 5 | 6 |
| Meaning | always 0 for R type | first source register | second source register | destination register | shift amount (0 unless shifting) | which R operation (add, sub, ...) |

| I Format Field | opcode | rs | rt | immediate |
|---|---|---|---|---|
| Bit positions | 31-26 | 25-21 | 20-16 | 15-0 |
| Width (bits) | 6 | 5 | 5 | 16 |
| Meaning | which I instruction | source register | destination register (usually!) | 16-bit constant or offset (sign-extended) |

| J Format Field | opcode | address |
|---|---|---|
| Bit positions | 31-26 | 25-0 |
| Width (bits) | 6 | 26 |
| Meaning | 2 for `j`, 3 for `jal` | 26-bit word address of the jump target |

**Discuss:** Which field tells the hardware what to do, and where does it always sit?

**Do:** Take `add $t2, $t0, $t1` from the first program and label which register goes in which field.

<details><summary>Speaker notes</summary>

The key point is that the opcode is always in the same place, so the hardware can look at the same six bits of any instruction. Notice that the assembly order and the field order are not the same, which causes most of the mistakes later.

</details>

## Worked Example 1: Encode an R Type

`add $t0, $s1, $s2`

1. Identify the format: `add` is an R type instruction, so we need opcode, rs, rt, rd, shamt, and funct.
2. Look up the register numbers: `$t0` = 8, `$s1` = 17, `$s2` = 18 (from the register table above).
3. Match assembly positions to fields. In assembly, the destination comes *first*: `add rd, rs, rt`. So rd = `$t0` = 8, rs = `$s1` = 17, rt = `$s2` = 18.
4. Look up opcode and funct: R type instructions have opcode = 0, and `add` has funct = 0x20 = 32.
5. Convert each field to binary at its required width: opcode = `000000` (6 bits), rs = 17 = `10001` (5 bits), rt = 18 = `10010` (5 bits), rd = 8 = `01000` (5 bits), shamt = 0 = `00000` (5 bits), funct = 32 = `100000` (6 bits).
6. Concatenate the fields left to right: `000000 10001 10010 01000 00000 100000`.
7. Regroup the 32 bits into groups of 4 for hex: `0000 0010 0011 0010 0100 0000 0010 0000`.
8. Convert each group of 4 to a hex digit: `0x02324020`. Done!

**Do:** Cover the steps, and encode `sub $t0, $s1, $s2` using funct 0x22. Then compare.

<details><summary>Speaker notes</summary>

Work the first four steps together at the board, and let teams do steps five to eight themselves. Most mistakes come from steps three and five.

</details>

## Worked Example 2: Encode an I Type

`lw $t0, 8($sp)`

1. Identify the format: `lw` is an I type instruction, so we need opcode, rs, rt, and a 16-bit immediate.
2. Look up the register numbers: `$t0` = 8 and `$sp` = 29.
3. Match assembly positions to fields: for loads and stores, the register in parentheses is the *base address* register rs, and the register being loaded is rt. So rs = `$sp` = 29, rt = `$t0` = 8, immediate = 8.
4. Look up the opcode: `lw` has opcode 0x23 = 35.
5. Convert each field to binary: opcode = 35 = `100011` (6 bits), rs = 29 = `11101` (5 bits), rt = 8 = `01000` (5 bits), immediate = 8 = `0000000000001000` (16 bits).
6. Concatenate: `100011 11101 01000 0000000000001000`.
7. Regroup into fours: `1000 1111 1010 1000 0000 0000 0000 1000`.
8. Convert to hex: `0x8FA80008`.

**Do:** Explain to a neighbor why `$sp` ended up in rs and `$t0` in rt.

<details><summary>Speaker notes</summary>

Compare the field order here with Example 1. The destination moved from the third register field to the second one, and it will keep doing that.

</details>

## Worked Example 3: Decode

What instruction is `0x012A4022`?

1. Convert each hex digit to 4 bits: `0000 0001 0010 1010 0100 0000 0010 0010`.
2. Take the top 6 bits as the opcode: `000000` = 0. An opcode of 0 means this is an R type instruction, so slice the rest using the R field widths.
3. Slice the fields: rs = bits 25-21 = `01001` = 9, rt = bits 20-16 = `01010` = 10, rd = bits 15-11 = `01000` = 8, shamt = bits 10-6 = `00000` = 0, funct = bits 5-0 = `100010` = 0x22.
4. Look up funct 0x22 on your reference sheet: it is `sub`.
5. Translate register numbers back to names: 9 = `$t1`, 10 = `$t2`, 8 = `$t0`.
6. Write the assembly with the destination first: `sub $t0, $t1, $t2`.

**Do:** Decode a hex word of your own choosing from a neighbor, and check it with them.

<details><summary>Speaker notes</summary>

Decoding is the same process run backward. Point out that the opcode tells us which format to use to slice the rest.

</details>

## Practice

Six encoding and decoding problems, with solutions behind a reveal, are in [the practice deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsinstructions-practice.md). They go from easy to hard, and they include the common pitfalls.

**Do:** Open the practice deck and do the first two problems before you leave.

<details><summary>Speaker notes</summary>

Do the first problem together if time allows. The rest is for after class.

</details>

## Key Rules

| Rule | Micro-example |
|---|---|
| Every instruction is exactly 32 bits (one word), in one of just three formats: R, I, or J. | `add` is R, `addi`/`lw`/`beq` are I, `j`/`jal` are J |
| Arithmetic happens only between registers (or a register and an immediate); memory is touched only by loads and stores. | To add two values in memory: `lw`, `lw`, `add`, then maybe `sw` |
| There are 32 registers, numbered 0-31; `$zero` (register 0) is always 0. | `add $t0, $t1, $zero` copies `$t1` into `$t0` |
| The destination register is written first in assembly. | `sub $t0, $t1, $t2` means t0 = t1 - t2 |
| Loads and stores compute their address as register + constant offset. | `lw $s0, 4($sp)` reads the word at address sp + 4 |
| Immediates are 16 bits, so building a full 32-bit constant takes two instructions. | `lui $t0, 0xABCD` then `ori $t0, $t0, 0x5678` |
| Some "instructions" are pseudoinstructions the assembler expands for you. | `blt $t0, $t1, L` becomes `slt $at, $t0, $t1` + `bne $at, $zero, L` |
| System calls request services from the OS: put the call number in `$v0`, arguments in `$a0`, then `syscall`. | `li $v0, 1` + `syscall` prints the integer in `$a0`; call 10 exits |

```
R:  | opcode(6)=0 | rs(5) | rt(5) | rd(5) | shamt(5) | funct(6) |   e.g. add, sub, and, or, slt, sll, jr
I:  | opcode(6)   | rs(5) | rt(5) |      immediate(16)         |   e.g. addi, lw, sw, beq, bne, li (pseudo)
J:  | opcode(6)   |              address(26)                   |   e.g. j, jal
```

**Do:** Use this table to check your answers to the questions on the earlier slides.

<details><summary>Speaker notes</summary>

This is the summary to keep next to your green sheet. If an answer you gave earlier disagrees with a row here, find out why.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Register | A 32-bit storage location inside the processor; MIPS has 32 of them. |
| Immediate | A constant value baked directly into an instruction (16 bits in MIPS I types). |
| Opcode | The top 6 bits of every instruction, telling the processor which operation (or format) it is. |
| Program Counter (PC) | The register holding the address of the instruction being fetched; normally advances by 4. |
| Word | 4 bytes (32 bits): the size of a MIPS register, instruction, and `lw`/`sw` transfer. |
| Pseudoinstruction | A convenience instruction (like `li`, `blt`, `move`) the assembler translates into real instructions. |
| System call | A request to the operating system (print, read, exit) made with the `syscall` instruction. |
| Label | A name for an address in your program, used as a branch or jump target or a data location. |
| Saved vs. temporary registers | `$s` registers must be preserved across procedure calls; `$t` registers may be overwritten. |

**Further reading:**

- [JsSpim MIPS Simulator by Shawn Zhong](https://www.billmongan.com/JsSpim/)
- [MIPS Reference Sheet](https://checkoway.net/teaching/cs210/2021-fall/MIPS_Green_Sheet.pdf)
- [MIPS Assembly Formats](https://en.wikibooks.org/wiki/MIPS_Assembly/Instruction_Formats)
- [MIPS System Call Table](https://web.archive.org/web/20071023203444/http://courses.missouristate.edu/KenVollmar/MARS/Help/SyscallHelp.html)

**Exit question (in your notebook):** Why can the hardware decode any instruction without knowing its format ahead of time?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next time we turn assembly into machine language and back.

</details>
