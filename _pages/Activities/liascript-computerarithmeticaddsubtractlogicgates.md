<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-computerarithmeticaddsubtractlogicgates.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Addition and Subtraction with Logic Gates

Last time we added binary numbers on paper. Today we build the circuit that does it, and the circuit that notices when the answer does not fit.

**By the end of today you can:**

- Design truth tables and a circuit for addition
- Design a truth table and a circuit for overflow detection
- Detect overflow using only the carry bits

<details><summary>Speaker notes</summary>

This is the bridge from arithmetic on paper to hardware. You will use the one-bit adder you design here in the adder and ALU labs. Have the truth tables from the circuits and number systems days nearby.

</details>

## Logic Gates for Adding

Here is the addition of two one-bit values, A and B.

| A | B | Sum | Carry |
|---|---|-----|-------|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

**Discuss:** Which gate does the Sum column match, and which gate does the Carry column match?

**Do:**

1. Draw a truth table for addition for both sum and carry outputs.
2. Draw a circuit representing the sum and carry when adding two one-bit values.

<details><summary>Speaker notes</summary>

Read the table one row at a time, and ask the team to name the gate by comparing a column with the gates they know. Then they draw the circuit from the table.

</details>

## Overflow Detection

<a title="Hellbus, Public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Odometer_rollover.jpg"><img width="512" alt="Odometer rollover" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Odometer_rollover.jpg"></a>

Overflow occurs when the sign bit of the sum differs from the sign bit of the two inputs.

**Discuss:**

- What is the effect of declaring a variable as an `unsigned int` as opposed to an `int`?
- What do the carry bits of your examples have in common in the most significant bit?

**Do:**

1. Generate examples of overflow when adding values of like signs together (both positive and negative). Generate examples of non-overflow (for both positive and negative). Finally, generate an example adding a positive and negative value together.
2. Generalize how you can detect overflow by using only the carry in and carry out bits in the most significant digit. Write this down in a truth table and draw a circuit for overflow detection.

<details><summary>Speaker notes</summary>

Use the odometer to make the point that a counter that runs out of digits wraps around. Four-bit examples are small enough to check by hand, so ask teams to use them. Have them mark the carry in and carry out of the top column on every example, and then compare.

</details>

## Recap

Try to reproduce each rule from memory before you read the example.

- **Half adder (no carry in):** `sum = A XOR B`; `carry = A AND B`. Example: `A=1, B=1` gives `sum = 1 XOR 1 = 0`, `carry = 1 AND 1 = 1`. That is `1 + 1 = 10` in binary.
- **Full adder (with carry in):** `sum = (A XOR B) XOR carryIn`; `carryOut = ((A XOR B) AND carryIn) OR (A AND B)`. Example: `A=1, B=1, carryIn=1` gives `sum = (1 XOR 1) XOR 1 = 1` and `carryOut = (0 AND 1) OR (1 AND 1) = 1`. That is `1 + 1 + 1 = 11` in binary.
- **Overflow by signs:** overflow occurs when the sign bit of the sum differs from the (shared) sign bit of the two inputs. Adding opposite-sign values never overflows.
- **Overflow by carries:** `overflow = carryIn XOR carryOut` at the most significant bit. Example (4 bits): `0101 + 0110`. The MSB column receives carry in 1 but produces carry out 0, and `1 XOR 0 = 1`: overflow.
- **Unsigned values:** an `unsigned int` reinterprets the same n bits as 0..2^n - 1. The hardware adds identically, and only the overflow interpretation changes. Unsigned "rollover" is like an odometer wrapping from 999999 to 000000.

Full adder truth table:

```
carryIn  A  B | sum  carryOut
   0     0  0 |  0      0
   0     0  1 |  1      0
   0     1  0 |  1      0
   0     1  1 |  0      1
   1     0  0 |  1      0
   1     0  1 |  0      1
   1     1  0 |  0      1
   1     1  1 |  1      1
```

| Term | Meaning |
|---|---|
| Truth table | A table listing a circuit's output for every combination of inputs |
| Logic gate | A circuit computing a boolean function (AND, OR, XOR, NOT, ...) |
| XOR | "Exclusive or": 1 exactly when the inputs differ |
| Half adder | Adds two 1-bit inputs, producing sum and carry |
| Full adder | Adds two 1-bit inputs plus a carry in, producing sum and carry out |
| Ripple-carry adder | A chain of full adders where each carry out feeds the next carry in |
| Overflow | A signed result that does not fit; detected as carryIn XOR carryOut at the MSB |
| Rollover | Unsigned wraparound past the maximum value, like an odometer |

**Exit question (in your notebook):** Without looking, write the full adder's sum and carryOut formulas, then verify them against the truth table row where all three inputs are 1.

<details><summary>Speaker notes</summary>

Collect the exit question on the way out. The adder design lab uses this circuit directly, so keep your drawing.

</details>

## Further Reading

- [The Year 2038 Problem](https://en.wikipedia.org/wiki/Year_2038_problem)
- [To keep a Boeing Dreamliner flying, reboot once every 248 days by Engadget](https://www.engadget.com/2015-05-01-boeing-787-dreamliner-software-bug.html)

<details><summary>Speaker notes</summary>

Both are real overflow failures. Read them when you have time, and notice how small the underlying mistake is.

</details>
