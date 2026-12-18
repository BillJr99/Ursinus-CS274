<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-computerarithmeticmultiplydivide.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Computer Arithmetic: Multiplication and Division

Multiplication and division are loops built from shifts, adds and subtracts. We start with the plain algorithm, and then see how the hardware can be trimmed.

**By the end of today you can:**

- Multiply and divide integers using a basic algorithm
- Optimize those algorithms for speed

<details><summary>Speaker notes</summary>

Everything today is built from the adder you designed, plus shifting. Keep the MIPS reference sheet open for the instruction questions. The recap is the last slide, so leave it closed until then.

</details>

## Multiplication with a Simple Algorithm

![Multiplication with a Simple Algorithm](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/muldiv/mul1.png)

**Discuss:**

- Multiply 0010 by 0011 using this algorithm. What does it remind you of?
- Why does this algorithm require double the number of bits required for the input values to store the answer? In other words, why does 4-bit multiplication require an 8-bit result, and why does 32-bit multiplication require a 64-bit result?
- How might the MIPS architecture handle this 64-bit requirement, given that it only uses 32-bit registers?
- How might the MIPS architecture perform these additions, given that it uses a 32-bit adder? Hint: do you ever add more than 4 bits at a time in the example above?

**Do:** Using only shift and add instructions, multiply a value in a register `$t0` by 3.

<details><summary>Speaker notes</summary>

Do the 0010 by 0011 multiplication together on the board, one loop pass at a time. The step table in the recap is a template for the layout, so do not open it yet. Then let teams work out the MIPS questions in pairs.

</details>

## An Improved Multiplication Algorithm Using a 32-bit ALU

![Multiplication using a 32-bit ALU](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/muldiv/mul2.png)

**Discuss:** How does this algorithm take advantage of unused hardware to simplify the hardware requirements?

**Do:** Draw the updated flow chart and hardware diagram for this algorithm.

<details><summary>Speaker notes</summary>

Ask them to compare this diagram with the last one, piece by piece. The width of each register is the thing to watch.

</details>

## Reduced Hardware

![Multiplication using a 32-bit ALU and Reduced Hardware](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/muldiv/mul3.png)

**Discuss:** What components are consolidated, and were they previously unused?

**Do:** Draw the updated hardware diagram for this algorithm.

<details><summary>Speaker notes</summary>

This is the version real hardware resembles. Spend your time on the drawing, because redrawing it is how you notice what changed.

</details>

## Division

![Division with a Simple Algorithm](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/muldiv/div1.png)

**Discuss:**

- Where do you initialize the divisor and dividend for this algorithm?
- The quotient and remainder are each 4-bit values (or 32-bit values for 32-bit division). Where does MIPS store these results?

**Do:**

1. Draw the hardware diagram and flowchart for this algorithm.
2. Divide 0110 by 0011 using this algorithm.
3. What MIPS instructions support multiplication and division?
4. What MIPS instructions support manipulating the low and high register components?

<details><summary>Speaker notes</summary>

Division is the multiplication loop run backward, so ask teams to point out each step it shares. Check the last two questions against the green sheet, not from memory.

</details>

## Improved Division

![Division using a 32-bit ALU and Reduced Hardware](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/muldiv/div2.png)

![Hardware for a Binary Division Circuit](https://i.imgur.com/FQ9dQnU.png)

![Algorithm Flowchart for a Binary Division Circuit](https://i.imgur.com/BzcDA9q.png)

**Discuss:** How do these improvements compare to those you saw with the multiplier circuit and algorithm?

**Do:** Draw the updated hardware diagram for this algorithm.

<details><summary>Speaker notes</summary>

Lay the multiplier diagram next to the divider diagram and let teams find the parallels. We will use the hardware in the single cycle lab.

</details>

## Recap

Try to reproduce each rule from memory before you read the example.

- **Result sizes:** multiplying two n-bit values needs up to 2n bits (for example `1111 * 1111 = 15 * 15 = 225 = 1110 0001`, 8 bits). Division of n-bit values yields an n-bit quotient and an n-bit remainder. MIPS holds these 64 bits in the `hi`/`lo` register pair.
- **Shift-and-add multiplication:** for each bit of the multiplier from LSB to MSB: (1) if the bit is 1, add the multiplicand to the product; (2) shift the multiplicand left (or, in the improved version, shift the product right); (3) shift the multiplier right. Repeat n times.
- **Multiply and divide by powers of two with shifts:** `x << k` = `x * 2^k` and `x >> k` = `x / 2^k`. Example: `x * 3 = (x << 1) + x`.
- **Restoring division:** repeatedly subtract the divisor from the remainder. If the result is negative, add the divisor back (restore) and shift a 0 into the quotient. Otherwise shift in a 1. Shift the divisor right (or the remainder left) and repeat.
- **Division sanity check:** `dividend = quotient * divisor + remainder`, with `0 <= remainder < divisor`. Example: `0110 / 0011`: 6 = 2 * 3 + 0, so quotient `0010`, remainder `0000`.
- **Hardware improvement idea:** a 32-bit ALU suffices for 64-bit products because each step only ever adds 32 bits. Shifting the product register right lets the multiplier share the product register's unused half.
- **MIPS instructions:** `mult`/`multu` and `div`/`divu` compute into `hi` (upper product bits or remainder) and `lo` (lower product bits or quotient). `mfhi`/`mflo` move the results into general-purpose registers, and `sll`/`srl` shift.

Worked step table: 0010 x 0011 (2 x 3) by shift-and-add.

```
Step | Multiplier | Multiplicand | Action                  | Product
 0   |    0011    |  0000 0010   | initialize              | 0000 0000
 1   |    0011    |  0000 0010   | LSB=1: add multiplicand | 0000 0010
     |    0001    |  0000 0100   | shift both              |
 2   |    0001    |  0000 0100   | LSB=1: add multiplicand | 0000 0110
     |    0000    |  0000 1000   | shift both              |
 3-4 |    0000    |     ...      | LSB=0: shift only       | 0000 0110
Result: 0000 0110 = 6.  Correct: 2 x 3 = 6!
```

| Term | Meaning |
|---|---|
| Multiplicand | The value being multiplied (added repeatedly) |
| Multiplier | The value whose bits decide whether to add at each step |
| Product | The result register, up to 2n bits wide |
| Dividend | The value being divided |
| Divisor | The value divided by |
| Quotient / Remainder | The whole-number result and what is left over |
| Restoring division | Division that adds the divisor back after a subtraction goes negative |
| hi / lo | MIPS registers holding the upper/lower product halves, or remainder/quotient |
| Booth's algorithm | A signed multiplication algorithm that recodes runs of 1s (see further reading) |

**Exit question (in your notebook):** Without looking, multiply 0011 by 0101 with the step table method, then check your answer in decimal (3 x 5 = 15).

<details><summary>Speaker notes</summary>

Collect the exit question on the way out. The next session adds floating point, which reuses the shift and add ideas.

</details>

## Further Reading and Practice

- [Booth's Multiplication Algorithm for Signed Values](https://en.wikipedia.org/wiki/Booth%27s_multiplication_algorithm)
- [MIPS Reference Data Sheet](https://checkoway.net/teaching/cs210/2021-fall/MIPS_Green_Sheet.pdf)
- [Multiplying Binary Numbers](https://www.math-drills.com/multiplication2/multiplying_base_system_02_binary_001.php)
- [Dividing Binary Numbers](https://www.math-drills.com/division/dividing_base_system_02_binary_001.php)
- [Multiplication and Division Examples](https://www.cs.colostate.edu/~cs470/s08/multi_div.pdf)

<details><summary>Speaker notes</summary>

The first two are reference, and the last three are extra practice if you want more.

</details>
