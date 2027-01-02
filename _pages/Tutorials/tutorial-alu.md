---
layout: textbook
permalink: /Tutorials/ALU
title: "CS274: The ALU, Worked in Python"

info:
  coursenum: CS274
  eyebrow: "Tutorial"
  numbering: false
  objectives:
    - To build the full adder, multiplexor, 1-bit ALU, ripple-carry ALU, status bits, and carry lookahead as runnable Python
    - To read a truth table and a flag report the way the VHDL labs make you read a waveform
    - To see why the same circuit gives a carry-out and an overflow that can disagree

readings:
  - rtitle: "MIPS Processor Design: The ALU activity"
    rlink: Activities/liascript-alu.md
    liapage: true
  - rtitle: "1 Bit ALU Design lab"
    rlink: ../Labs/ALU1Bit
  - rtitle: "4 Bit ALU lab"
    rlink: ../Labs/ALU4Bit

tags:
  - alu
  - computer-architecture
  - python
  - digital-logic
---

This is the worked companion to the [MIPS Processor Design: The ALU activity]({{ site.lia_viewer_url }}{{ site.raw_pages_url }}Activities/liascript-alu.md). The activity asks you to draw the circuits; the labs ask you to write VHDL for them. This page does neither. It builds the same circuits in Python, runs them, and reads the output, so you can watch every gate decision before you commit it to hardware.

The circuits are the same ones you draw in class: a full adder, a multiplexor, a 1-bit ALU, a ripple-carry ALU, the status bits, and a carry-lookahead adder. The data is different from the labs on purpose, so nothing here is a graded answer. Every code block below is one file, [`alu_model.py`]({{ site.baseurl }}/files/examples/alu/alu_model.py), and every output block is what that file prints. Run it yourself:

```bash
python3 alu_model.py
```

The operation encoding is the activity's: `00` is AND, `01` is OR, `10` is ADD. The labs use the same codes.

---

## 1. The 1-bit full adder

The sum takes two XOR gates. The carry reuses the first of them and adds two AND gates and one OR gate. The formulas are the ones on the activity's review slide.

```python
def full_adder(a, b, carry_in):
    """sum = (a XOR b) XOR carry_in; carry_out = ((a XOR b) AND carry_in) OR (a AND b)."""
    axb = a ^ b
    return (axb ^ carry_in), ((axb & carry_in) | (a & b))
```

Run all eight input combinations. The table is the activity's review table, produced rather than copied:

```text
 A  B  Cin | Sum  Cout
 0  0   0  |  0    0
 0  0   1  |  1    0
 0  1   0  |  1    0
 0  1   1  |  0    1
 1  0   0  |  1    0
 1  0   1  |  0    1
 1  1   0  |  0    1
 1  1   1  |  1    1
```

Read the last row aloud: `1 + 1 + 1` is `11` in binary, so the sum bit is `1` and the carry is `1`. Every adder you build, from one bit to thirty-two, is this function applied once per bit.

---

## 2. The multiplexor

A multiplexor is a switch: the select line picks which input reaches the output. The 2-to-1 is one line; the 4-to-1 is two lines, and it is the switch at the front of the ALU.

```python
def mux2(a, b, sel):
    """select 0 passes a, select 1 passes b."""
    return b if sel else a

def mux4(i0, i1, i2, i3, sel):
    return (i0, i1, i2, i3)[sel]
```

Run the 4-to-1 with four distinct values so you can see the select line route each one:

```text
4-to-1 multiplexor: sel picks I0..I3
 sel=0 -> 10
 sel=1 -> 11
 sel=2 -> 12
 sel=3 -> 13
```

The ALU's operation select is this switch with AND, OR and ADD wired to `I0`, `I1` and `I2`. The 1-bit ALU here leaves `I3` unused. The rest of the ALU computes all of them at once and lets the mux throw away the ones you did not ask for.

---

## 3. The 1-bit ALU

The 1-bit ALU computes AND, OR, and the adder's sum in parallel, then the mux picks one. The `b_invert` input is the subtraction switch: it feeds `b` or `not b` into the adder.

```python
def alu1(a, b, carry_in, b_invert, op):
    """op 00 = AND, 01 = OR, 10 = ADD.  b_invert feeds the two's complement."""
    bsel = b ^ b_invert
    axb = a ^ bsel
    add_sum = axb ^ carry_in
    add_cout = (axb & carry_in) | (a & bsel)
    if op == 0:
        return a & bsel, 0
    if op == 1:
        return a | bsel, 0
    return add_sum, add_cout
```

Run the three operations on both input pairs. For AND and OR the carry out is `0`, because no adder ran:

```text
1-bit ALU: op 00=AND, 01=OR, 10=ADD
 AND 0 0 -> z=0 cout=0
 AND 0 1 -> z=0 cout=0
 AND 1 0 -> z=0 cout=0
 AND 1 1 -> z=1 cout=0
 OR  0 0 -> z=0 cout=0
 OR  0 1 -> z=1 cout=0
 OR  1 0 -> z=1 cout=0
 OR  1 1 -> z=1 cout=0
 ADD 0 0 -> z=0 cout=0
 ADD 0 1 -> z=1 cout=0
 ADD 1 0 -> z=1 cout=0
 ADD 1 1 -> z=0 cout=1
```

The ADD rows are the full adder's table with `carry_in = 0`. The AND and OR rows are the gates by themselves. One circuit gives three operations, chosen by the two select bits.

---

## 4. The ripple-carry ALU

A 32-bit ALU is 32 of those 1-bit ALUs in a row. Each carry out feeds the next bit's carry in, and all 32 share the same operation select. This is the slow part of the design: the carry has to walk from bit 0 to bit 31 one step at a time.

```python
def alu(a, b, op, b_invert=0, carry_in=0, width=32):
    """Ripple-carry ALU.  Returns (result, zero, overflow, less, carry_out)."""
    mask = (1 << width) - 1
    a &= mask
    b &= mask
    result = 0
    carry = carry_in
    carry_in_msb = 0
    for i in range(width):
        if i == width - 1:
            carry_in_msb = carry
        bit, carry = alu1((a >> i) & 1, (b >> i) & 1, carry, b_invert, op)
        result |= bit << i
    carry_out = carry
    overflow = carry_in_msb ^ carry_out
    zero = 1 if result == 0 else 0
    less = (result >> (width - 1)) & 1
    return result, zero, overflow, less, carry_out
```

Start with four bits so the flags fit on one line. `width=4` turns the same function into the 4-bit ALU from the lab:

```text
4-bit ALU, one operation per line
 AND 1100 1010          result=           8  zero=0 overflow=0 less=1 carry_out=0
 OR  1100 1010          result=          14  zero=0 overflow=0 less=1 carry_out=0
 ADD 0111 0001 (7+1)    result=           8  zero=0 overflow=1 less=1 carry_out=0
 ADD 1111 0001 (15+1)   result=           0  zero=1 overflow=0 less=0 carry_out=1
 SUB 0011 0101 (3-5)    result=          14  zero=0 overflow=0 less=1 carry_out=0
 SUB 0101 0101 (5-5)    result=           0  zero=1 overflow=0 less=0 carry_out=1
```

Two lines deserve a second look. `ADD 0111 0001` is `7 + 1`, which is `8`, and in four bits `8` is `1000`, which reads as `-8` in two's complement: the sign bit got corrupted, so `overflow=1`. `ADD 1111 0001` is `15 + 1`, which is `16`, and in four bits `16` is `0000`: the answer wrapped to zero, so `zero=1` and `carry_out=1`, but `overflow=0`, because signed `-1 + 1 = 0` is exactly right. Carry out and overflow are different questions.

Now the same function at 32 bits, on operands the labs do not use:

```text
32-bit ALU, the same operations on wider operands
 ADD 25 + 19            result=          44  zero=0 overflow=0 less=0 carry_out=0
 SUB 25 - 19            result=           6  zero=0 overflow=0 less=0 carry_out=1
 ADD 2147483647 + 1     result=  2147483648  zero=0 overflow=1 less=1 carry_out=0
 SUB 0 - 1              result=  4294967295  zero=0 overflow=0 less=1 carry_out=0
```

`SUB 25 - 19` prints `6` and `carry_out=1`. The carry out is the adder's carry, not a borrow: `25 + (two's complement of 19)` carries out of the top bit, which is how you know the subtraction did not need to borrow. `SUB 0 - 1` prints `4294967295`, which is `-1` in 32-bit two's complement; the sign bit is set, so `less=1`.

---

## 5. Subtraction and the status bits

Subtraction is addition with two switches: `b_invert=1` turns `b` into `not b`, and `carry_in=1` adds the final `1` of the two's complement. The same adder does all of it.

The three status flags come from three small circuits:

- **zero** is a NOR of every result bit: `1` only when the whole result is `0`.
- **less** is the sign bit of the result: `1` when the answer is negative.
- **overflow** is `carry_in` to the sign bit XOR `carry_out` of the sign bit: `1` when the sign bit was corrupted.

Go back to the 4-bit report. Read `ADD 0111 0001` and `ADD 1111 0001` side by side and say why one has `overflow=1` and the other has `carry_out=1`. Then read `SUB 0011 0101` and say which flag tells you `3 < 5`.

---

## 6. The carry-lookahead adder

The ripple-carry adder is slow because each bit waits for the carry from the bit below. The carry-lookahead adder computes the carries in parallel. For each bit it computes two signals:

- **generate** `g = a AND b`: this bit produces a carry on its own.
- **propagate** `p = a XOR b`: this bit passes a carry from below through to the next bit.

Then each carry is `c[i+1] = g[i] OR (p[i] AND c[i])`, and the sum bit is `p[i] XOR c[i]`.

```python
def cla4(a, b, carry_in=0):
    """4-bit carry-lookahead adder.  Returns (sum, carry_out, generate, propagate, carries)."""
    a_bits = [(a >> i) & 1 for i in range(4)]
    b_bits = [(b >> i) & 1 for i in range(4)]
    g = [a_bits[i] & b_bits[i] for i in range(4)]
    p = [a_bits[i] ^ b_bits[i] for i in range(4)]
    c = [carry_in]
    for i in range(4):
        c.append(g[i] | (p[i] & c[i]))
    s = [p[i] ^ c[i] for i in range(4)]
    return sum(s[i] << i for i in range(4)), c[4], g, p, c[1:]
```

Run three additions and read the generate and propagate vectors:

```text
4-bit carry lookahead, worked
  5 +  3: generate=[1, 0, 0, 0] propagate=[0, 1, 1, 0] carries=[1, 1, 1, 0] sum=8 carry_out=0
 15 +  1: generate=[1, 0, 0, 0] propagate=[0, 1, 1, 1] carries=[1, 1, 1, 1] sum=0 carry_out=1
 10 +  6: generate=[0, 1, 0, 0] propagate=[0, 0, 1, 1] carries=[0, 1, 1, 1] sum=0 carry_out=1
```

Take `5 + 3`. `5` is `0101` and `3` is `0011`, so bit 0 is the only position where both bits are `1`: `generate=[1,0,0,0]`. Bits 1 and 2 propagate, so that carry passes through both and reaches bit 3, giving `sum=8` and `carry_out=0`. Now `15 + 1`: `15` is `1111`, so bit 0 generates a carry and every bit above it propagates, giving `carries=[1,1,1,1]` and `carry_out=1`: the answer is `16`, which does not fit in four bits.

The ripple-carry ALU gives the same answers, one bit at a time:

```text
the same three additions through the ripple-carry ALU
 ADD 5 + 3              result=           8  zero=0 overflow=1 less=1 carry_out=0
 ADD 15 + 1             result=           0  zero=1 overflow=0 less=0 carry_out=1
 ADD 10 + 6             result=           0  zero=1 overflow=0 less=0 carry_out=1
```

The results agree. The difference is delay. The Python loop still visits one bit at a time, but in hardware each carry formula can be expanded until it uses only the `g` and `p` bits and the first carry in, so all the carries are ready at about the same time. The price is more and wider gates.

---

## 7. Try it on new data

Change the operands and predict the output before you run:

1. `ADD 4 + 4` in 4 bits. Which flags are set, and what signed answer does the bit pattern read as?
2. `ADD 100 + 28` in 8 bits. Does it overflow? Does it carry out?
3. `SUB 0000 0001` in 4 bits. What is the result, and which flag tells you it is negative?
4. `ADD 0xFF + 0x01` in 8 bits. What are `zero`, `overflow`, and `carry_out`?
5. A carry-lookahead adder for `9 + 7`. Write the `generate` and `propagate` vectors first, then the carries, then the sum.

The model is short enough to extend: add a `mux` stage in front of the adder for the subtract switch, or replace the ripple loop with the lookahead carries and compare the answers on the same inputs.
