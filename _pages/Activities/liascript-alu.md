<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-alu.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# MIPS Processor Design: The ALU

The ALU is the part of the processor that does the arithmetic and logic. Today we grow it from the one-bit adder you already have into a full 32-bit unit.

**By the end of today you can:**

- Incorporate the design of a 1-bit adder into a 1-bit ALU
- Combine 1-bit ALUs into a 32-bit ALU design
- Support subtraction within a 32-bit adder
- Add status bits so the ALU can support the MIPS instruction set
- Optimize an ALU for performance using a carry lookahead adder

<details><summary>Speaker notes</summary>

This is the design you build in the ALU labs, so draw as you go and keep your drawings. Each slide adds one feature to the same circuit. The recap is the last slide, and it contains the answers, so leave it closed until then.

</details>

## Review: A 1-bit Adder

<a title="Inductiveload, public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Full-adder_logic_diagram.svg"><img width="512" alt="Circuit diagram of a full adder: two XOR gates make the sum, and two AND gates and an OR gate make the carry" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Full-adder_logic_diagram.svg"></a>

`sum = (A xor B) xor carryIn`

`carryOut = ((A xor B) and carryIn) or (A and B)`

| A | B | Sum | Carry |
|---|---|-----|-------|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

**Do:** Draw a 1-bit adder using these logic formulas.

A worked walkthrough of every circuit on this page, in Python with the code and its real output, is in [The ALU, Worked in Python](https://www.billmongan.com/Ursinus-CS274/Tutorials/ALU).

<details><summary>Speaker notes</summary>

You built this on the logic gates day, so this is a quick review. Compare your drawing with your neighbor's, and make sure both circuits compute the same formulas.

</details>

## A Multiplexor Circuit

![A 1-bit multiplexor](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/mux/mux.png)

| A | B | select | Z |
|---|---|--------|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

![Internals of a 1-bit multiplexor](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/mux/muxinternals.png)

The multiplexor (or "mux") takes two inputs and selects one of them. For example, `A` passes through if `select` is `0`, and `B` passes through if `select` is `1`.

**Do:** Draw a truth table and circuit for an ALU that selects between four options. You will need two select bits.

<details><summary>Speaker notes</summary>

Read two rows of the table aloud to show which input comes through. Look at the internals picture before you start.

</details>

## A 1-bit ALU

![1-bit Full Adder](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/alu-1bit.svg)

**Do:** Add the select line to this ALU such that the AND operation is select bits 00, the OR operation is select bits 01, and the adder is select bits 10. Call this select line `operation`.

<details><summary>Speaker notes</summary>

Keep the mux you just drew in front of you. Start from the picture and ask what has to leave the ALU for each pair of select bits.

</details>

## A 32-bit ALU

<a title="Lambtron, CC BY-SA 4.0 &lt;https://creativecommons.org/licenses/by-sa/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:ALU_block.gif"><img width="512" alt="ALU block" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/ALU_block.gif"></a>

**Do:** Suppose you had an 8-bit ALU. Connect each of the 8 bits of the inputs `A` and `B` to 8 individual ALUs. Where would you connect the select operation lines, and the carry inputs and outputs? Sketch your final result.

<details><summary>Speaker notes</summary>

Draw three of the eight and use dots for the rest, so the pattern shows. The 32-bit design is the same drawing, only longer.

</details>

## Subtraction

![A 1-bit ALU with subtraction support via a bInvert mux and a one's place carryIn to compute the two's complement of B](https://pbs.twimg.com/media/Ehp3i59XkAAUMDw?format=png&name=small)

**Do:**

1. Recall that binary subtraction involves adding the two's-complement inverse of `B` to `A`. Modify your 1-bit ALU design to invert `B`, and select either it or the original `B` value using a multiplexor. You can call your new select input `bInvert`.
2. You must also add 1 to the final answer to perform the two's complement. How can you use the existing 32-bit ALU design to add 1 in the one's place?

<details><summary>Speaker notes</summary>

You used two's complement for subtraction on the arithmetic day, and this is the hardware for it. Work the first question for one bit before you think about all 32.

</details>

## Overflow Detection

| | | | | | | | | |
|---|---|---|---|---|---|---|---|---|
| **MSB** | | | | | | | | |
| **carryIn** | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| **A** | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| **B** | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| **sum** | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
| **carryOut** | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
| **A sign?** | + | + | - | - | + | + | - | - |
| **B sign?** | + | - | + | - | + | - | + | - |
| **sum sign?** | + | - | - | + | - | + | + | - |
| **Overflow?** | No | No | No | **Yes** | **Yes** | No | No | No |

**Discuss:**

- Can overflow occur when adding values of different signs? Why or why not?
- For the cases where overflow occurs, what do their inputs and outputs have in common?
- Look again at the cases where overflow does not occur. How do the carry bits ultimately indicate whether overflow will or will not occur?

**Do:** Draw a truth table and circuit diagram using only the most significant carry in and out bits to indicate overflow detection.

<details><summary>Speaker notes</summary>

Read the table by columns, one case at a time. Mark the two Yes columns and compare their carryIn and carryOut rows with the others.

</details>

## Status Bits: Zero and Less

![Status bits of the ALU. The most significant bit's carry in and carry out feed an XOR that gives overflow. The sign bit of the result and overflow feed a second XOR that gives less, which goes to bit 0. A 32-input NOR of all result bits gives zero.](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/alu-status-bits.svg)

**Discuss:**

- If you are performing subtraction, what will you know about `B` compared to `A` if the result is negative?
- What does overflow do to the sign bit of the output? If overflow occurs, can we fix the less bit output, and how?

**Do:**

1. Add a status line called `less` to the output of the most significant bit ALU.
2. Draw a truth table with the less bit, overflow bit, and resulting "correct" less output. What circuit is this? Add it to your ALU.
3. What circuit can tell you if all 32 bits of the ALU result line are 0? Add an ALU output called `zero` that is set to 1 when this occurs. Hint: add a logic circuit that indicates if any of the bits is 1, and then negate it.

<details><summary>Speaker notes</summary>

These two bits are what let MIPS branch and set on less than. Ask which instructions need each one. Work the less bit first, because it depends on the overflow bit from the last slide.

</details>

## Parallelized Addition with the Carry Lookahead Adder

<a title="en:User:Cburnett, CC BY-SA 3.0 &lt;http://creativecommons.org/licenses/by-sa/3.0/&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:4-bit_carry_lookahead_adder.svg"><img width="256" alt="4-bit carry lookahead adder" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/4-bit_carry_lookahead_adder.svg"></a>

| A | B | Carry State | Logic formula |
|---|---|---|---|
| 0 | 0 | kill | A NOR B |
| 0 | 1 | propagate | A XOR B |
| 1 | 0 | propagate | A XOR B |
| 1 | 1 | generate | A AND B |

**Discuss:**

- What carry out bit is always generated if both `A` and `B` are 1?
- What carry out bit is always generated if both `A` and `B` are 0?
- What should the carry out bit be if `A` and `B` are different?

**Do:**

1. Write a logic formula for the carry out bit based on the carry in, generate, and propagate detection bits.
2. Sketch a "carry lookahead" circuit that outputs all 32 carry bits.
3. Design an ALU that adds all 32 bits in parallel using this carry lookahead circuit.

<details><summary>Speaker notes</summary>

Ask why the ripple design is slow, and where the waiting happens. Start the formula with one bit, then write it again for the next bit by substituting. The pattern appears after two bits.

</details>

## Recap

Try to reproduce each rule from memory before you read the example.

- **1-bit full adder:** `sum = (A XOR B) XOR carryIn`; `carryOut = ((A XOR B) AND carryIn) OR (A AND B)`. Example: `A=1, B=0, carryIn=1` gives `sum = 1 XOR 1 = 0`, `carryOut = (1 AND 1) OR 0 = 1`.
- **1-bit ALU:** compute `A AND B`, `A OR B`, and the adder's sum in parallel, and use a multiplexor with select lines (00 = AND, 01 = OR, 10 = add) to pick the operation's output.
- **32-bit ALU:** chain 32 one-bit ALUs. Each carryOut feeds the next bit's carryIn, and all bits share the operation select lines.
- **Subtraction:** `A - B = A + ~B + 1`. Set `bInvert = 1` to select the inverted B input, and set the ones-place `carryIn = 1` to supply the "+1" of the two's complement for free.
- **Overflow:** `overflow = carryIn XOR carryOut` at the most significant bit.
- **Zero status bit:** `zero = NOT(result31 OR result30 OR ... OR result0)`. OR every result bit and negate (a NOR of all 32 bits).
- **Less / set-on-less-than:** subtract `B` from `A`. The sign bit of the result feeds the `less` output of bit 0. If overflow occurred, the sign bit is wrong, so correct it: `less = sign XOR overflow`.
- **Carry lookahead:** define `g = A AND B` (generate) and `p = A XOR B` (propagate). Then `carryOut_i+1 = g_i OR (p_i AND carryIn_i)`. Expanding lets all carries be computed in parallel instead of rippling. Example: `c1 = g0 + p0*c0`; `c2 = g1 + p1*g0 + p1*p0*c0`.

```
1-bit ALU (bit i):
            bInvert     operation (2 bits)
               |            |
  A_i ====+==[AND]==+
          |  [OR ]==+==[ MUX ]== result_i
  B_i =[inv?]=+==[ADD]==+
                   |  |
            carryIn_i  carryOut_i --> to bit i+1
```

| Term | Meaning |
|---|---|
| ALU | Arithmetic Logic Unit: computes AND, OR, add, subtract, and comparisons |
| Multiplexor (mux) | A selector circuit: select bits choose which input passes through |
| bInvert | Control line that swaps B for its bitwise inverse (for subtraction) |
| Status bits | Extra ALU outputs (zero, less, overflow) that the instruction set uses for branches and slt |
| Zero bit | 1 when all result bits are 0; used by beq/bne |
| Less bit | 1 when A < B, taken from the (overflow-corrected) sign of A - B |
| Ripple-carry adder | Adder whose carries pass sequentially from bit to bit (slow: 32 stages) |
| Generate (g) | A AND B: this column produces a carry no matter what comes in |
| Propagate (p) | A XOR B: this column passes an incoming carry along |
| Carry lookahead adder | Adder computing all carries in parallel from g and p terms |

**Exit question (in your notebook):** Without looking, write the settings of `bInvert`, `carryIn` and `operation` needed to compute `A - B`, and the formula for the overflow bit.

<details><summary>Speaker notes</summary>

Collect the exit question on the way out. The ALU labs build exactly this circuit, one feature at a time, so keep your drawings.

</details>
