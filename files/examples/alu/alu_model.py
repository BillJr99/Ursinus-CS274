#!/usr/bin/env python3
"""A worked model of the CS274 ALU, in Python.

Companion to the "MIPS Processor Design: The ALU" activity.  It builds the same
circuits the VHDL labs build -- full adder, multiplexor, 1-bit ALU, ripple-carry
ALU, status bits, carry lookahead -- but in Python, and runs them on a
different set of inputs.  Every code block in the tutorial page is this file.
Run it with:  python3 alu_model.py
"""

# --- 1. the 1-bit full adder ----------------------------------------------

def full_adder(a, b, carry_in):
    """sum = (a XOR b) XOR carry_in; carry_out = ((a XOR b) AND carry_in) OR (a AND b)."""
    axb = a ^ b
    return (axb ^ carry_in), ((axb & carry_in) | (a & b))

print("1-bit full adder truth table")
print(" A  B  Cin | Sum  Cout")
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            s, co = full_adder(a, b, c)
            print(f" {a}  {b}   {c}  |  {s}    {co}")

# --- 2. multiplexors -------------------------------------------------------

def mux2(a, b, sel):
    """select 0 passes a, select 1 passes b."""
    return b if sel else a

def mux4(i0, i1, i2, i3, sel):
    return (i0, i1, i2, i3)[sel]

print()
print("4-to-1 multiplexor: sel picks I0..I3")
for s in range(4):
    print(f" sel={s} -> {mux4(10, 11, 12, 13, s)}")

# --- 3. the 1-bit ALU ------------------------------------------------------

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

print()
print("1-bit ALU: op 00=AND, 01=OR, 10=ADD")
for op, name in ((0, "AND"), (1, "OR"), (2, "ADD")):
    for a in (0, 1):
        for b in (0, 1):
            z, co = alu1(a, b, 0, 0, op)
            print(f" {name:3} {a} {b} -> z={z} cout={co}")

# --- 4. a ripple-carry ALU of any width ------------------------------------

def alu(a, b, op, b_invert=0, carry_in=0, width=32):
    """Ripple-carry ALU.  Returns (result, zero, overflow, less, carry_out).

    result is width bits; less is the sign bit; overflow is carry-into-MSB xor
    carry-out-of-MSB; carry_out is the adder's final carry.
    """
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

def show(label, *args, **kw):
    r, z, ov, less, co = alu(*args, **kw)
    print(f" {label:22} result={r:>12}  zero={z} overflow={ov} less={less} carry_out={co}")

print()
print("4-bit ALU, one operation per line")
show("AND 1100 1010", 0b1100, 0b1010, 0, width=4)
show("OR  1100 1010", 0b1100, 0b1010, 1, width=4)
show("ADD 0111 0001 (7+1)", 0b0111, 0b0001, 2, width=4)
show("ADD 1111 0001 (15+1)", 0b1111, 0b0001, 2, width=4)
show("SUB 0011 0101 (3-5)", 0b0011, 0b0101, 2, b_invert=1, carry_in=1, width=4)
show("SUB 0101 0101 (5-5)", 0b0101, 0b0101, 2, b_invert=1, carry_in=1, width=4)

print()
print("32-bit ALU, the same operations on wider operands")
show("ADD 25 + 19", 25, 19, 2)
show("SUB 25 - 19", 25, 19, 2, b_invert=1, carry_in=1)
show("ADD 2147483647 + 1", 2147483647, 1, 2)
show("SUB 0 - 1", 0, 1, 2, b_invert=1, carry_in=1)

# --- 5. carry lookahead ----------------------------------------------------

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

print()
print("4-bit carry lookahead, worked")
for a, b in ((5, 3), (15, 1), (10, 6)):
    s, co, g, p, c = cla4(a, b)
    print(f" {a:2} + {b:2}: generate={g} propagate={p} carries={c} sum={s} carry_out={co}")

print()
print("the same three additions through the ripple-carry ALU")
for a, b in ((5, 3), (15, 1), (10, 6)):
    show(f"ADD {a} + {b}", a, b, 2, width=4)
