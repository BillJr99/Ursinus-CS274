<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsinstructions-practice.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Practice: Translating and Encoding Instructions

This deck is for after class. It uses the field layouts and worked examples from [The MIPS Assembly Language and Instructions](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsinstructions.md).

**By the end of this practice you can:**

- Encode R type and I type instructions into binary and hex
- Decode a hex word back into an assembly instruction
- Compute the memory address of a load or store

Work each problem on paper first, and then open its solution to check. The problems go from easier to harder.

## Problem 1 (Easy)

Encode `addi $t0, $t0, 1` to binary and hex.

<details><summary>Solution</summary>

1. `addi` is I type with opcode 0x8 = `001000`.
2. rs = source = `$t0` = 8 = `01000`; rt = destination = `$t0` = 8 = `01000` (I type destinations go in rt!).
3. immediate = 1 = `0000000000000001`.
4. Concatenate: `001000 01000 01000 0000000000000001` = `0010 0001 0000 1000 0000 0000 0000 0001` = `0x21080001`.

</details>

**Discuss:** The same register `$t0` appeared in two different fields. Why is that not a problem for the hardware?

## Problem 2 (Easy-Medium)

Encode `and $s0, $t1, $t2` to binary and hex. (`and` has funct 0x24.)

<details><summary>Solution</summary>

1. R type: opcode = `000000`, funct = 0x24 = `100100`.
2. rd = `$s0` = 16 = `10000`, rs = `$t1` = 9 = `01001`, rt = `$t2` = 10 = `01010`, shamt = `00000`.
3. Concatenate in field order (rd is third-from-left in machine code, even though it is first in assembly): `000000 01001 01010 10000 00000 100100`.
4. Regroup: `0000 0001 0010 1010 1000 0000 0010 0100` = `0x012A8024`.

</details>

## Problem 3 (Medium)

Encode `sll $t0, $t1, 4`. Careful: shifts are R type, but they use the shamt field, and rs is unused (0).

<details><summary>Solution</summary>

1. opcode = `000000`, funct for `sll` = 0 = `000000`.
2. rs = 0 = `00000` (unused), rt = source = `$t1` = 9 = `01001`, rd = destination = `$t0` = 8 = `01000`, shamt = 4 = `00100`.
3. Concatenate: `000000 00000 01001 01000 00100 000000` = `0000 0000 0000 1001 0100 0001 0000 0000` = `0x00094100`.

</details>

## Problem 4 (Medium)

Suppose `$t1` holds the address `0x10010020`. What memory address does `sw $s0, -12($t1)` write to, and what is the machine encoding? (`sw` has opcode 0x2B.)

<details><summary>Solution</summary>

1. Effective address = base + offset = `0x10010020` + (-12).
2. -12 in hex is -0xC, so `0x10010020` - `0xC` = `0x10010014`. That is the address written.
3. Encoding: opcode = 0x2B = `101011`, rs = `$t1` = 9 = `01001`, rt = `$s0` = 16 = `10000`.
4. immediate = -12 as 16-bit two's complement: 12 = `0000000000001100`; invert to `1111111111110011`; add 1 to get `1111111111110100` = `0xFFF4`.
5. Concatenate: `101011 01001 10000 1111111111110100` = `1010 1101 0011 0000 1111 1111 1111 0100` = `0xAD30FFF4`.

</details>

## Problem 5 (Medium-Hard)

Decode `0x8D0B0004` back into a MIPS assembly instruction.

<details><summary>Solution</summary>

1. Binary: `1000 1101 0000 1011 0000 0000 0000 0100`.
2. opcode = `100011` = 0x23 = `lw`, so this is I type.
3. rs = `01000` = 8 = `$t0`, rt = `01011` = 11 = `$t3`, immediate = `0000000000000100` = 4.
4. Assembly: `lw $t3, 4($t0)`.

</details>

## Problem 6 (Challenge)

Decode `0x0810000A`. What kind of instruction is it, and (assuming the upper 4 bits of PC+4 are 0) what address does it transfer control to?

<details><summary>Solution</summary>

1. Binary: `0000 1000 0001 0000 0000 0000 0000 1010`.
2. opcode = `000010` = 2 = `j`, so this is J type.
3. Take the remaining 26 bits (bits 25-0): `00 0001 0000 0000 0000 0000 1010` = `0x10000A`.
4. Multiply by 4 (shift left 2) to restore the byte address: `0x10000A` × 4 = `0x400028`.
5. Prepend the upper 4 bits of PC+4 (0000): the target is `0x00400028`. So this is `j 0x00400028`.

</details>

**Do:** Make up an R type instruction of your own, encode it, and trade with a neighbor to decode each other's work.

## Common Pitfalls

- **The destination moves!** In assembly, the destination register is written first, but in R type machine code the destination (rd) is the *third* register field. In I type instructions, the destination is rt, the *second* register field.
- **Register names are not register numbers.** `$t0` is register 8, not register 0. Always translate through the register table.
- **Immediates are sign-extended** for `addi`, `lw`, `sw`, and branches, so `0xFFF4` means -12, not 65524. (The logical instructions `andi` and `ori` zero-extend instead.)
- **Shift amounts go in shamt**, not in an immediate field: `sll` and `srl` are R type even though they contain a constant.
- **Every instruction is exactly 32 bits.** If your concatenation doesn't have exactly 32 bits, one of your fields has the wrong width; pad each field with leading zeros to its full width.

**Exit question (in your notebook):** Which pitfall did you hit, and how did you catch it?
