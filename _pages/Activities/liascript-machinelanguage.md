<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-machinelanguage.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# From MIPS to Machine Language

The processor never sees `add $t0, $t1, $t2`. It sees 32 bits. Today we translate in both directions, so you can see exactly what an assembler does.

**By the end of today you can:**

- Translate between MIPS assembly instructions and MIPS 32-bit machine language
- Explain that all MIPS assembly instructions are 32 bits in size, regardless of format
- Compute the immediate for a branch and the address field for a jump

<details><summary>Speaker notes</summary>

This follows the MIPS instructions deck, so the three formats are not new. Today is about precision: every bit goes in one place. Keep your reference sheet open, along with paper to work on, because we do a lot of conversion by hand.

</details>

## The Three Formats

| R Type | opcode | rs | rt | rd | shamt | function |
|---|---|---|---|---|---|---|
| bits | 6 | 5 | 5 | 5 | 5 | 6 |
| `add $t0, $t1, $t2` | 0 | `$t1` = 9 | `$t2` = 10 | `$t0` = 8 | 0 | 0x20 |

| I Type | opcode | rs | rt | immediate |
|---|---|---|---|---|
| bits | 6 | 5 | 5 | 16 |
| `addi $s0, $s1, 100` | 0x8 | `$s1` = 17 | `$s0` = 16 | 100 |

| J type | opcode | jump-address |
|---|---|---|
| bits | 6 | 26 |
| `j loop` | 0x2 | 10010001101 |

For the `j loop` row, assume the address of `loop` is 0x80001234 (0b10000000000000000001001000110100) and PC+4 is 0x80000000.

**Discuss:**

- Why are all addresses and instructions 32 bits in size?
- A jump instruction allows 26 bits for the jump address, but addresses are 32 bits in length. Why can't we allow a 32-bit jump address in an instruction, and what do you think is done instead?

**Do:** Add up the bits in each row of the table. What do you notice?

<details><summary>Speaker notes</summary>

Have teams add the widths before we talk. For the jump question, ask how many bits are left for an address after the opcode, and what the hardware could do with the bits it does not store.

</details>

## Reading a Format

**Discuss:**

- Where is the "answer" register (`rd` in an R type instruction, and `rt` in an I type instruction) typically found in a MIPS assembly instruction, and where is it typically found in the machine code translation?
- How can you tell if an instruction is R type or not? If it is not R type, how can you tell if it is J type or I type?
- Why do you think the designers stopped at only 3 instruction formats?

**Do:** Compare the `add` row with the `addi` row in the table, and circle where the destination register sits in each.

<details><summary>Speaker notes</summary>

Have a team put the assembly line and the fields side by side on the board. For the last question, ask what the hardware would need to know before it could read each field, and what that costs.

</details>

## The shamt Field

**Discuss:** The `shamt` field holds the number of bits that a register shifts left or right. In your MIPS reference sheet, look up what instruction would consist of all 0 bits. What might you call this instruction, and what does it do?

**Do:** Write out all 32 zero bits, and split them into the R type fields.

<details><summary>Speaker notes</summary>

Walk the room while teams do this. The surprise is how ordinary an all-zero word looks once it is split into fields. Ask what shifting by zero does to a register.

</details>

## Field Positions

Memorize (or bookmark!) the exact bit positions of every field. Bit 31 is the leftmost (most significant) bit and bit 0 is the rightmost.

| Format | Bits 31-26 | Bits 25-21 | Bits 20-16 | Bits 15-11 | Bits 10-6 | Bits 5-0 |
|---|---|---|---|---|---|---|
| R | opcode (6) = 0 | rs (5) | rt (5) | rd (5) | shamt (5) | funct (6) |
| I | opcode (6) | rs (5) | rt (5) | immediate (16), bits 15-0, sign-extended | | |
| J | opcode (6) | address (26), bits 25-0 | | | | |

**Do:** Without looking, draw the three formats as a row of boxes, with each width.

<details><summary>Speaker notes</summary>

Cover the table once they have looked at it. If a drawing does not add to 32 bits, the field widths are wrong. Check before moving on.

</details>

## Worked Example 1: Encode an R Type

`sub $s0, $s1, $s2`

1. Format: `sub` is R type (opcode 0, funct 0x22).
2. Register numbers: `$s0` = 16, `$s1` = 17, `$s2` = 18.
3. Assembly order is `sub rd, rs, rt`, so rd = 16, rs = 17, rt = 18.
4. Fields in binary at full width: opcode = `000000`, rs = 17 = `10001`, rt = 18 = `10010`, rd = 16 = `10000`, shamt = `00000`, funct = 0x22 = 34 = `100010`.
5. Concatenate: `000000 10001 10010 10000 00000 100010`.
6. Regroup into fours: `0000 0010 0011 0010 1000 0000 0010 0010`.
7. Hex digit by hex digit: `0x02328022`.

**Do:** Cover the steps and redo the encoding. Then compare.

<details><summary>Speaker notes</summary>

Say each step aloud. The step that goes wrong most often is the third one, where the assembly order and the field order differ.

</details>

## Worked Example 2: Encode an I Type

`addi $t1, $sp, 16`

1. Format: `addi` is I type with opcode 0x8.
2. Register numbers: `$t1` = 9, `$sp` = 29.
3. For I types the destination is rt: rt = `$t1` = 9, rs = `$sp` = 29, immediate = 16.
4. Fields in binary: opcode = 8 = `001000`, rs = 29 = `11101`, rt = 9 = `01001`, immediate = 16 = `0000000000010000`.
5. Concatenate: `001000 11101 01001 0000000000010000`.
6. Regroup: `0010 0011 1010 1001 0000 0000 0001 0000`.
7. Hex: `0x23A90010`.

**Do:** Say which register is the source and which is the destination, and which field each one lands in.

<details><summary>Speaker notes</summary>

Place this next to the first example and compare the position of the destination. This is the same lesson that the instructions deck introduced.

</details>

## Worked Example 3: Decode

What is `0xAE1100F0`?

1. Hex to binary: `1010 1110 0001 0001 0000 0000 1111 0000`.
2. opcode = top 6 bits = `101011` = 0x2B. Not zero, so it isn't R type; look up 0x2B: it is `sw`, an I type.
3. Slice I type fields: rs = `10000` = 16 = `$s0`, rt = `10001` = 17 = `$s1`, immediate = `0000000011110000` = 0xF0 = 240.
4. For a store, rt is the register being *stored* and rs is the base address: `sw $s1, 240($s0)`.

**Discuss:**

- Translate the 32 bit instruction `0x00571020` from hexadecimal to binary, and then to a MIPS assembly instruction. How can you tell just by looking at the hexadecimal that it's an R-type instruction?
- Translate the instruction `addi $t1, $t2, $t3` to a MIPS 32 bit machine instruction.

**Do:** Try both on paper. If one of them gives you trouble, say exactly where it breaks.

<details><summary>Speaker notes</summary>

For the first, work through steps one and two with the class and have teams finish the rest. For the second, have teams compare what the instruction asks for with what the format provides.

</details>

## Pseudoinstructions

**Discuss:** What instructions might implement the pseudoinstruction `li $t0, 0xabcd5678`? Why can't this instruction be represented with a single operation?

**Do:** Write the two real instructions. Then say how many bits of the constant each one carries.

<details><summary>Speaker notes</summary>

Ask how wide the immediate field is, and how wide the constant is.

</details>

## Decoding Any Word

**Discuss:**

- Decode a classmate's favorite hex word. What happens if the opcode isn't a legal MIPS opcode?
- Why can you decode any 32-bit word uniquely; that is, why is it impossible for one word to be two different instructions?

**Do:** Write a hex word, trade with a neighbor, and decode each other's.

<details><summary>Speaker notes</summary>

Let teams invent words freely. Some will land on opcodes that do not exist, and that is the point of the first question.

</details>

## Translating Jump Instructions

`printf("Hello, world!");`

<!-- run: id=cs274-activity-machinelanguage-1 viz=mips -->
```
        .text
    
        .globl main
    
main: 
    # print
    li $a0, 4       # suppose this is address 0x00400024
    jal procedure   # what is this instruction in binary?
    
    # exit
    li $v0, 10
    syscall

procedure: 
    addi $v0, $a0, 1 # what is this address?
    jr $ra
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-machinelanguage-1)

**Discuss:** What do you think this program does? Suppose the first line of `main` is instruction address `0x00400024`. What is the address of the first instruction at label `procedure`? What is the binary translation of the `jal` instruction above?

**Do:** List the address of each instruction, four bytes apart, starting at `0x00400024`. Then encode the `jal`.

<details><summary>Speaker notes</summary>

Count the instructions with the class, giving each one its own address. Ask what `jal` stores in the instruction, and what it stores in `$ra`.

</details>

## Branch Offsets

When you write `beq $t0, $t1, mylabel`, the assembler does not store the address of `mylabel` in the instruction, because there isn't room! Instead it stores a *word offset* relative to the instruction after the branch.

Branch offset recipe (PC-relative addressing):

1. Compute the address of the instruction *after* the branch: `PC + 4`. (By the time the branch executes, the PC has already moved on.)
2. Subtract: `byte offset = target address - (PC + 4)`. This can be negative for backward branches!
3. Divide by 4 to convert bytes to words: `word offset = byte offset / 4`. (Instructions are word-aligned, so the bottom two bits are always 0; why waste them?)
4. Write the word offset as a 16-bit two's complement immediate.

**Discuss:**

- A branch immediate is 16 bits of *words*. How many bytes forward and backward can a branch reach? What should the assembler do if the target is farther away?
- Why does the branch recipe use PC + 4 rather than PC?

**Do:** Write the largest positive and the most negative 16-bit immediates in hex.

<details><summary>Speaker notes</summary>

For the first question, have teams do the arithmetic from the number of bits. The second question connects to how the processor fetches: ask what the PC already holds when the branch is being executed.

</details>

## Worked Example: A Backward Branch

A `beq` at address `0x00400018` branches back to a loop at `0x00400008`.

1. PC + 4 = `0x00400018` + 4 = `0x0040001C`.
2. byte offset = `0x00400008` - `0x0040001C` = `-0x14` = -20 bytes.
3. word offset = -20 / 4 = -5 words.
4. -5 as a 16-bit two's complement value: 5 = `0000000000000101`; invert: `1111111111111010`; add 1: `1111111111111011` = `0xFFFB`. That is the immediate stored in the instruction.

**Do:** Cover the steps and redo them, then check against the answer.

<details><summary>Speaker notes</summary>

Go slowly on the sign: the offset is negative because we are going backward. If students ask why the hex differs from `-0x14`, tie it back to two's complement from the number systems lab.

</details>

## Worked Example: A Jump

`j` and `jal` use *pseudo-direct addressing*. The 26-bit field holds the target's word address, and the hardware rebuilds the full 32-bit byte address like this:

```
target = { (PC+4)[31:28] , address field (26 bits) , 00 }
            4 bits          26 bits                  2 bits  = 32 bits
```

A `j` at address `0x00400030` targets `0x00400020`.

1. The target's bottom two bits are 00 (word aligned), so drop them: `0x00400020` / 4 = `0x00100008`. This fits in 26 bits, so it becomes the address field.
2. Check the top 4 bits: the target `0x00400020` and PC + 4 = `0x00400034` both start with `0000`, so the jump is legal (same 256 MB region).
3. Assemble the word: opcode `000010` followed by the 26-bit field. Numerically: (2 << 26) + `0x00100008` = `0x08000000` + `0x00100008` = `0x08100008`.

**Do:** Say why a `j` cannot reach an address whose top four bits differ from PC + 4.

<details><summary>Speaker notes</summary>

Walk through the formula on the board with the three pieces in different colors. Remind everyone of the earlier question about the 26-bit field.

</details>

## Practice

Branch and jump problems (forward and backward branches, decoding an offset, and encoding and decoding a jump), plus the instruction-encoding problems with solutions, are in [the practice deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-machinelanguage-practice.md).

**Do:** Open the practice deck and do Problem 1 of each part before you leave.

<details><summary>Speaker notes</summary>

Do the first of each together if time allows. Everything else is for after class.

</details>

## Key Formulas

| Formula | Micro-example |
|---|---|
| Load/store effective address = Reg[rs] + sign-extended immediate | `lw $s0, 8($sp)` with sp = `0x7FFFEFF0` reads `0x7FFFEFF8` |
| Branch immediate = (target - (PC + 4)) / 4, stored as 16-bit two's complement | branch at `0x00400018` to `0x00400008`: -20 bytes = -5 words = `0xFFFB` |
| Branch target = (PC + 4) + (immediate × 4) | immediate `0x0004` at `0x00400020` targets `0x00400024` + 16 = `0x00400034` |
| Jump target = { (PC+4)[31:28], 26-bit field, 00 } | field `0x0100008` with PC top bits 0000 targets `0x00400020` |
| Two's complement negation: invert all bits, then add 1 | -5 in 16 bits: `0000000000000101` → `1111111111111010` → `0xFFFB` |
| Format test: opcode 0 → R type; opcode 2 or 3 → J type; anything else → I type | `0x02328022` starts `000000`, so R type |

```
bit:  31    26 25  21 20  16 15  11 10   6 5     0
R:   | opcode | rs   | rt   | rd   | shamt | funct |     opcode = 0; funct picks the operation
I:   | opcode | rs   | rt   |      immediate       |     16-bit immediate, sign-extended
J:   | opcode |             address                |     26-bit word address
```

**Do:** Use the format test on three hex words from today, and say which formats they are.

<details><summary>Speaker notes</summary>

Keep this next to your green sheet. It is the whole day on one page.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| opcode | Bits 31-26 of every instruction; identifies the operation or, for R types, defers to funct. |
| funct | Bits 5-0 of an R type; selects which ALU operation (add = 0x20, sub = 0x22, ...). |
| rs, rt, rd | 5-bit register numbers: two sources and a destination (rd for R types; rt doubles as the I type destination). |
| shamt | 5-bit shift amount used by `sll`/`srl`; 0 for everything else. |
| Sign extension | Copying bit 15 of a 16-bit immediate into bits 31-16 so its value is preserved in 32 bits. |
| PC-relative addressing | Branch targets stored as a word offset from PC + 4 rather than as an absolute address. |
| Pseudo-direct addressing | Jump targets stored as a 26-bit word address, completed by the top 4 bits of PC + 4. |
| Word alignment | Instructions and words live at addresses divisible by 4, so their bottom two bits are always 00. |
| Two's complement | The binary representation of signed numbers; the top bit indicates negative values. |

**Further reading:**

- [Review of the MIPS Instruction Set](https://www.billmongan.com/Ursinus-CS274/Activities/MIPSInstructions)
- [Cross-Compiler Explorer](https://godbolt.org/)
- [MIPS to Binary Translation Reference Guide](https://web.archive.org/web/20240805121947/http://mipsconverter.com/opcodes.html)
- [MIPS Green Sheet Textbook Reference](https://checkoway.net/teaching/cs210/2021-fall/MIPS_Green_Sheet.pdf)

**Exit question (in your notebook):** Why does the assembler store a word offset for a branch, not a byte offset?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next we write real programs with conditionals.

</details>
