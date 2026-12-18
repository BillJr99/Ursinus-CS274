<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-computerarithmeticaddsubtract.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Computer Arithmetic: Addition and Subtraction

The hardware has no subtract operation of its own. It negates a value and adds, and it can tell when the answer no longer fits. Today we do both by hand.

**By the end of today you can:**

- Add binary numbers, including the carry
- Identify overflow
- Use two's complement to negate and subtract values

<details><summary>Speaker notes</summary>

You added binary values in the number systems lab, so we start from there. Keep the place value table from that day in front of you. The recap is the last slide, and it contains the answers, so leave it closed until then.

</details>

## Addition in Binary

Add column by column, right to left, and write any carry above the next column to the left. In this example, A = 5 and B = 6 are written in 5 bits.

| | | | | | | |
|---|---|---|---|---|---|---|
| **Carry** | 0 | 0 | 1 | 0 | 0 | |
| **A = 5** | | 0 | 0 | 1 | 0 | 1 |
| **B = 6** | | 0 | 0 | 1 | 1 | 0 |
| **Sum = 11** | X | 0 | 1 | 0 | 1 | 1 |

**Discuss:**

- What should happen if you encounter 1 + 1 in terms of the carry bit? What should be done with the carry bit?
- What is 1 + 1 + 1?

**Do:**

1. What is 0 + 0 in binary? How about 0 + 1, 1 + 0, and 1 + 1?
2. With a partner, choose two arbitrary values and ask the other to add them together in binary. Check your partner's work.

<details><summary>Speaker notes</summary>

Trace the table above one column at a time, starting at the right, and say where each carry came from. Then ask for the four single-bit sums out loud before anyone writes. The partner exercise is where the practice happens, so give it real time.

</details>

## Two's Complement and Subtraction

The two's complement of a value is the inverse of its bits, plus one. Notice that doing it twice gets you back to where you started.

| | | | | | | |
|---|---|---|---|---|---|---|
| **A = 2** | 0 | 0 | 0 | 0 | 1 | 0 |
| **One's Complement of A** | 1 | 1 | 1 | 1 | 0 | 1 |
| **B = Two's Complement of A** | 1 | 1 | 1 | 1 | 1 | 0 |
| **One's Complement of B** | 0 | 0 | 0 | 0 | 0 | 1 |
| **A = Two's Complement of B** | 0 | 0 | 0 | 0 | 1 | 0 |

**Discuss:**

- Why not use the one's complement to negate a value? That is, what if we simply flipped the bits and did not add one to the result?
- What is the most significant bit of a negative number using this system? A positive number?
- Why not simply set the most significant bit to 1 for negative numbers, and not bother flipping the bits?

**Do:** Subtract `6 - 4` by converting 4 to its two's complement value, and then adding them together.

<details><summary>Speaker notes</summary>

Walk down the table row by row so everyone sees that the last row matches the first. The first discuss question is easier if teams try 2 plus its one's complement and look at the result. Ask for the subtraction in four bits, and tell them to ignore any carry out of the top bit.

</details>

## Overflow

Here we add two positive numbers. In 5 bits, A = 5 and B = 14.

| | | | | | | |
|---|---|---|---|---|---|---|
| **Carry** | 0 | 1 | 1 | 0 | 0 | |
| **A = 5** | | 0 | 0 | 1 | 0 | 1 |
| **B = 14** | | 0 | 1 | 1 | 1 | 0 |
| **Sum =** | X | 1 | 0 | 0 | 1 | 1 |

**Discuss:**

- Given that the most significant bit of the sum is 1, this is a negative number. Why is the result negative when we added two positive numbers together?
- In your own words, how can you tell that overflow occurred?

**Do:**

1. Using two's complement, determine this value's magnitude. Is it correct?
2. How can you obtain overflow when subtracting two values? Provide an example.
3. What is the largest 4 bit signed positive value that you can represent, and what is the smallest?
4. What is the largest 32 bit signed positive value that you can represent, and what is the smallest?

<details><summary>Speaker notes</summary>

Give teams a minute to read the sum as a negative number before we talk. For the largest and smallest values, have them list all sixteen 4-bit patterns in order, and then count. The 32-bit case follows the same pattern, so do not list it.

</details>

## Recap

Try to reproduce each rule from memory before you read the example.

- **Single-bit addition facts:** `0+0=0`; `0+1=1+0=1`; `1+1=0` carry 1; `1+1+1=1` carry 1.
- **Two's complement negation = invert the bits, then add 1.** Example (4 bits): `2 = 0010`; invert to get `1101`; add 1 to get `1110 = -2`. Negating again: invert `1110` to `0001`, add 1 to get `0010 = 2`.
- **Subtraction is addition:** `A - B = A + (~B + 1)`. Example (4 bits): `6 - 4 = 0110 + 1100 = (1)0010 = 2`, discarding the carry out of the top bit.
- **Sign bit:** the most significant bit is 1 for negative values, 0 for non-negative values.
- **Range of an n-bit signed value:** `-2^(n-1)` to `2^(n-1) - 1`. Example: 4 bits hold -8..7; 32 bits hold -2147483648..2147483647. The range is asymmetric because zero uses one of the "positive" patterns.
- **Overflow detection rules:** adding two positives that yields a "negative" sum, or adding two negatives that yields a "positive" sum, is overflow. Adding values of opposite signs can never overflow. Example (4 bits): `5 + 6 = 0101 + 0110 = 1011`, which reads as -5: overflow.
- **Overflow in subtraction:** `A - B` overflows exactly when `A + (-B)` overflows. Example (4 bits): `7 - (-2) = 7 + 2 = 9 > 7`: overflow.

```
Carry:    0 1 1 0 0
A = 5:      0 1 0 1
B = 6:      0 1 1 0
          =========
Sum:        1 0 1 1   <-- sign bit is 1 but we added two positives: overflow!
```

| Term | Meaning |
|---|---|
| Carry (in/out) | The extra 1 passed to the next column when a column's sum exceeds 1 |
| One's complement | The value with every bit inverted |
| Two's complement | One's complement plus 1; the standard encoding of negative integers |
| Sign bit (MSB) | The most significant bit; 1 means negative in two's complement |
| Overflow | A result too large or too small to fit in the available bits, indicated by an impossible sign |
| Magnitude | The absolute value of a number; for a negative two's complement value, take the two's complement to read it |
| Signed vs. unsigned | Whether the bit pattern is interpreted with a sign (range -2^(n-1)..2^(n-1)-1) or without (0..2^n - 1) |

**Exit question (in your notebook):** Without looking, negate 5 in 4-bit two's complement, then compute 3 - 5 by addition and verify the answer is -2.

<details><summary>Speaker notes</summary>

Collect the exit question on the way out. Next time we build the adder and the overflow detector out of logic gates, so keep your answers to the overflow slide.

</details>
