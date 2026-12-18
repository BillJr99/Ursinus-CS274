<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-machinelanguage-practice.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Practice: Machine Language, Branches and Jumps

This deck is for after class. It goes with [From MIPS to Machine Language](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-machinelanguage.md), and uses the same field layouts and recipes.

**By the end of this practice you can:**

- Encode and decode R type and I type instructions
- Compute the effective address and encoding of a load or store
- Compute a branch immediate and a jump address field, and decode them back

Solve each problem on paper first, then open its solution to check. The problems go from easier to harder.

# Translating and Encoding Instructions

## Problem 1 (Easy)

Encode `or $t0, $t1, $zero`. (`or` has funct 0x25.)

<details><summary>Solution</summary>

1. R type: opcode = `000000`, funct = 0x25 = `100101`.
2. rd = `$t0` = 8 = `01000`, rs = `$t1` = 9 = `01001`, rt = `$zero` = 0 = `00000`, shamt = `00000`.
3. Concatenate: `000000 01001 00000 01000 00000 100101` = `0000 0001 0010 0000 0100 0000 0010 0101` = `0x01204025`.
4. Bonus: this is exactly how the assembler implements the pseudoinstruction `move $t0, $t1`!

</details>

## Problem 2 (Easy-Medium)

Encode `slt $t0, $s3, $s4`. (`slt` has funct 0x2A.)

<details><summary>Solution</summary>

1. R type: opcode = `000000`, funct = 0x2A = `101010`.
2. rd = `$t0` = 8 = `01000`, rs = `$s3` = 19 = `10011`, rt = `$s4` = 20 = `10100`, shamt = `00000`.
3. Concatenate: `000000 10011 10100 01000 00000 101010` = `0000 0010 0111 0100 0100 0000 0010 1010` = `0x0274402A`.

</details>

## Problem 3 (Medium)

Suppose `$gp` holds `0x10008000`. What effective address does `lw $s0, 20($gp)` read from, and what is its encoding? (`lw` has opcode 0x23.)

<details><summary>Solution</summary>

1. Effective address = base + offset = `0x10008000` + 20.
2. 20 in hex is 0x14, so the address is `0x10008014`.
3. Encoding: opcode = 0x23 = `100011`, rs = `$gp` = 28 = `11100`, rt = `$s0` = 16 = `10000`, immediate = 20 = `0000000000010100`.
4. Concatenate: `100011 11100 10000 0000000000010100` = `1000 1111 1001 0000 0000 0000 0001 0100` = `0x8F900014`.

</details>

## Problem 4 (Medium)

Decode `0x21290001`.

<details><summary>Solution</summary>

1. Binary: `0010 0001 0010 1001 0000 0000 0000 0001`.
2. opcode = `001000` = 0x8 = `addi` (I type).
3. rs = `01001` = 9 = `$t1`, rt = `01001` = 9 = `$t1`, immediate = 1.
4. Assembly: `addi $t1, $t1, 1`, an increment!

</details>

## Problem 5 (Medium-Hard)

Decode `0x02114020`.

<details><summary>Solution</summary>

1. Binary: `0000 0010 0001 0001 0100 0000 0010 0000`.
2. opcode = `000000`, so R type; slice all six fields.
3. rs = `10000` = 16 = `$s0`, rt = `10001` = 17 = `$s1`, rd = `01000` = 8 = `$t0`, shamt = `00000`, funct = `100000` = 0x20 = `add`.
4. Assembly (destination first): `add $t0, $s0, $s1`.

</details>

## Problem 6 (Challenge)

Suppose `$fp` holds `0x7FFFEFFC`. What address does `sw $t2, -8($fp)` write to, and what is its encoding? (`sw` has opcode 0x2B.)

<details><summary>Solution</summary>

1. Effective address = `0x7FFFEFFC` + (-8) = `0x7FFFEFFC` - `0x8` = `0x7FFFEFF4`.
2. Encoding: opcode = 0x2B = `101011`, rs = `$fp` = 30 = `11110`, rt = `$t2` = 10 = `01010`.
3. immediate = -8 in 16-bit two's complement: 8 = `0000000000001000`; invert: `1111111111110111`; add 1: `1111111111111000` = `0xFFF8`.
4. Concatenate: `101011 11110 01010 1111111111111000` = `1010 1111 1100 1010 1111 1111 1111 1000` = `0xAFCAFFF8`.

</details>

## Common Pitfalls

- **rd vs. rt:** the destination is the rd field for R types but the rt field for I types, and in assembly it is always written first, so its machine-code position *moves* depending on the format.
- **Register names vs. numbers:** `$s0` is register 16 and `$t0` is register 8; never encode the digit in the name.
- **Sign extension:** immediates for `addi`, `lw`, `sw`, `beq`, and `bne` are sign-extended 16-bit two's complement values; `0xFFF8` means -8. `andi`/`ori` zero-extend instead.
- **Width discipline:** pad every field to its exact width (5 or 6 or 16 bits) before concatenating; the total must be exactly 32 bits.
- **Loads/stores read the offset in bytes:** `lw $s0, 4($sp)` means 4 *bytes* past `$sp`, which is only one word away.

# Branch and Jump Address Calculation

## Problem 1: A Forward Branch

A `beq $t0, $t1, done` sits at address `0x00400020`, and `done` is at `0x00400034`. What immediate is stored?

<details><summary>Solution</summary>

1. PC + 4 = `0x00400024`.
2. byte offset = `0x00400034` - `0x00400024` = `0x10` = 16 bytes.
3. word offset = 16 / 4 = 4 words.
4. immediate = `0x0004`.

</details>

## Problem 2: A Backward Branch

A `bne $t0, $zero, loop` sits at `0x0040004C`, and `loop` is at `0x00400038`. What immediate is stored?

<details><summary>Solution</summary>

1. PC + 4 = `0x00400050`.
2. byte offset = `0x00400038` - `0x00400050` = `-0x18` = -24 bytes.
3. word offset = -24 / 4 = -6 words.
4. -6 in 16-bit two's complement: 6 = `0000000000000110`; invert: `1111111111111001`; add 1: `1111111111111010` = `0xFFFA`.

</details>

## Problem 3: Decode an Offset

A branch instruction at address `0x00400008` has immediate `0x000A`. Where does it branch to if taken?

<details><summary>Solution</summary>

1. immediate = `0x000A` = 10 words = 40 bytes.
2. PC + 4 = `0x0040000C`.
3. target = `0x0040000C` + 40 = `0x0040000C` + `0x28` = `0x00400034`.

</details>

## Problem 4: Encode a Jump

Encode `j` to the target `0x00403100` (assume the PC is nearby in the same region).

<details><summary>Solution</summary>

1. Drop the bottom two bits: `0x00403100` / 4 = `0x00100C40`.
2. Opcode for `j` is 2: word = (2 << 26) + `0x00100C40` = `0x08000000` + `0x00100C40` = `0x08100C40`.

</details>

## Problem 5: Decode a Jump

Decode `0x0C100020`, assuming the upper 4 bits of PC + 4 are `0000`. What does the instruction do?

<details><summary>Solution</summary>

1. Binary: `0000 1100 0001 0000 0000 0000 0010 0000`; opcode = `000011` = 3 = `jal`.
2. address field = the low 26 bits = `0x0100020`.
3. target = field × 4 = `0x0400080`; prepend PC's top 4 bits (0000): `0x00400080`.
4. So this is `jal 0x00400080`: it sets `$ra` to PC + 4 and jumps to `0x00400080`, a procedure call.

</details>

**Exit question (in your notebook):** Which of these problems took you the longest, and which step slowed you down?
