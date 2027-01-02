---
layout: assignment
permalink: /Labs/ALU4Bit
title: "CS274: Computer Architecture - 4 Bit ALU Design"


info:
  purpose: "A 4 bit ALU is four 1 bit ALUs chained so each carry out feeds the next carry in. In this lab you draw the circuit, build it in VHDL, and add subtraction, overflow and less-than. The same ripple idea scales to any word size."
  tilt:
    task: "Draw a 4 bit ALU from four 1 bit ALUs, build it in structural VHDL with a testbench, and add subtraction, an overflow flag and a less-than flag. The zero flag is extra credit."
    criteria: "I look for a labeled circuit diagram, a structural design with the carry chained correctly, the three flag modifications, a testbench that checks results and flags, and a readme. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To connect individual ALU designs into a multi-bit ALU

  rubric:
    - weight: 10
      description: "Circuit diagram for the 4-bit ALU"
      preemerging: "No schematic is included"
      beginning: "The schematic shows the slices but not how they connect"
      progressing: "The schematic is correct but one connection (for example, carry chain or shared Op) is missing"
      proficient: "The schematic shows four chained 1-bit ALUs, the 4-bit a and b inputs, the shared Op and bInvert, and the carry chain from each carryout to the next carryin"
    - weight: 17
      description: "Structural ALU4 with four slices"
      preemerging: "There is no ALU4"
      beginning: "The design compiles but the carries or a bits are mis-wired"
      progressing: "The slices are wired, but one slice or one operation gives wrong results"
      proficient: "Four alu1bit instances (written out or in a for...generate loop) take a(i), b(i), and the shared control inputs, and write results(i), and the 4-bit result is correct for and, or, and add"
    - weight: 10
      description: "Carry chain"
      preemerging: "There is no carry chain"
      beginning: "The chain is partial, so results are wrong when a carry crosses a slice"
      progressing: "The chain works except for the first or last slice"
      proficient: "The carries vector links slice i's carryout to slice i+1's carryin, and carry(0) is wired to the carry-in or bInvert as the lab says"
    - weight: 10
      description: "Subtraction modification"
      preemerging: "Subtraction is not implemented"
      beginning: "bInvert is wired but carry(0) is not, so results are off by one"
      progressing: "Subtraction works except for one input pair"
      proficient: "bInvert is wired to all slices and to carry(0), and a - b gives the right answer for several pairs"
    - weight: 10
      description: "Overflow detection"
      preemerging: "Overflow is not implemented"
      beginning: "overflow is wired to the wrong carries"
      progressing: "The formula is right but one example gives the wrong value"
      proficient: "ovf is carry(3) xor carry(4), is exposed on an overflow pin, and is correct for the 7 + 1 and 1111 + 0001 examples"
    - weight: 8
      description: "Less-than flag"
      preemerging: "The less flag is missing"
      beginning: "less is the sign bit only, so it is wrong when overflow happens"
      progressing: "The formula is right but tested on only one case"
      proficient: "less is the most significant result bit xor ovf, and is correct for 3 - 5 and for a case with overflow"
    - weight: 8
      description: "Testbench with 4-bit vectors"
      preemerging: "There is no testbench"
      beginning: "The testbench has stimulus but few asserts"
      progressing: "The testbench covers most operations or asserts only the result"
      proficient: "The testbench drives 4-bit vectors for every operation and asserts the result and flags, and all asserts pass"
    - weight: 5
      description: "Submitted on time"
      preemerging: "Not submitted before it closes, 10 days after the due date."
      beginning: "Submitted two or more days late, before it closes. The 10% per day late penalty also applies."
      progressing: "Submitted up to one day late. The 10% late penalty also applies."
      proficient: "Submitted on or before the due date and time."
    - weight: 3
      description: "Submission logistics"
      preemerging: "You did not submit where the assignment says (for example, you emailed it or shared a link nobody can open), or the submission cannot be opened"
      beginning: "You submitted in the right place, but several details are off, or the grader had to ask you to fix a file or a link"
      progressing: "You submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a duplicate submission, or a missing team member name"
      proficient: "Submitted once in Canvas, with the .vhd files and a readme (text, PDF, or Markdown); every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the diagram labels, comments, and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the diagram labels, comments, and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The diagram is labeled, each entity and generate loop is commented, and the readme explains the design and answers the lab's questions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the diagram, the .vhd files for the 1-bit ALU and the 4-bit ALU, the testbench, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no ghdl work libraries (work-obj93.cf), compiled executables, .vcd waveform dumps, editor or OS files, or old copies of the VHDL, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The diagram, the 1-bit ALU, the 4-bit ALU, and the testbench are separate files, and the readme explains how they connect"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Labs/ALU1Bit
      rtitle: "1-Bit ALU Lab"

tags:
  - alu
  - vhdl

---


### What to Do

#### Draw the Circuit Diagram for a 4-bit ALU

Draw a circuit diagram schematic for a 4-bit ALU using boolean logic gates and the below diagram of a 1-bit ALU.  Specifically, accept as inputs a 4-bit input `A` and a 4-bit input `B`, as well as an `Op` operation code, and connect the individual 1-bit ALU's to one another to produce a 4-bit output `result`, a 1-bit output `zero`, a 1-bit output `CarryOut`, and a 1-bit output `overflow`.

Recall the schematic of a 1-bit ALU, which you will chain together:

<img src="../images/diagrams/alu-1bit.svg" alt="1 bit ALU">

#### Synthesis of a 4-bit ALU in VHDL

In this lab, you will create and test a 4-bit ALU using a structural design in VHDL.  The port definition is provided for you:

```vhdl
entity ALU4 is
port(a,b             : in std_logic_vector (3 downto 0);
     ALUOp           : in std_logic_vector (1 downto 0);
     result          : out std_logic_vector (3 downto 0);
     CarryOut        : out std_logic;
     overflow        : out std_logic);
end ALU4;
```

You can write four port maps to 1-bit ALU components to do this, but you could also instantiate multiple structural wirings using a `for...generate` loop that you may wish to consider:

```vhdl
alugen: for i in 3 downto 0 generate
   alu: alu1 PORT MAP(x => a(i), ...);
end generate alugen;
```

I recommend creating a `std_logic_vector(3 downto 0)` signal called `results` that you wire each of your individual 1-bit ALU results to.  You can then add a behavioral line to connect the result to the `result` output pin:

```vhdl
result <= results;
```

Do the same for `carries` as a vector of `(4 downto 0)`, mapping each carryout bit to the next ALU carry in (for example, the first ALU takes `carries(0)` as its `carryin`, and `carryout` goes to `carries(1)`, and so on.  In your loop, this would involve reading `carryin` from `carries(i)` and writing `carryout` to `carries(i+1)`.  Just be sure to map `carries(0)` and `carries(4)` to the main ALU `carryin` and `carryout`, respectively.

For the 1-bit ALU port maps, you should wire:

1. Each bit of `a` and `b` to each 1-bit ALU
2. The `ALUOp` port to all of the 1-bit ALUs

### Wiring Signals Individually

Suppose your 1-bit ALU has the ports `a`, `b`, `carryin`, `bInvert`, `op`, `z`, `carryout`, `zero`, `less` and `overflow`. Declare the internal signals for the results and the ripple-carry chain:

```vhdl
signal results : std_logic_vector(3 downto 0);
signal carry   : std_logic_vector(4 downto 0);  -- carry(0) in, carry(4) out
```

The carry out of each slice is the carry in of the next, as in the full adder. Slice `i` reads `carry(i)` and writes `carry(i+1)`. Slices 0 and 1 are spelled out here, and slices 2 and 3 follow the same pattern:

```vhdl
slice0: alu1bit port map (
    a        => a(0),        -- bit 0 of the 4-bit input a
    b        => b(0),        -- bit 0 of the 4-bit input b
    carryin  => carry(0),    -- the ALU's overall carry-in enters the chain here
    bInvert  => bInvert,     -- one control wire fans out to every slice
    op       => ALUOp,       -- likewise: all slices perform the same operation
    z        => results(0),  -- this slice computes result bit 0
    carryout => carry(1)     -- ... and hands its carry to slice 1
);

slice1: alu1bit port map (
    a        => a(1),
    b        => b(1),
    carryin  => carry(1),    -- <-- the same signal slice0 wrote: this IS the ripple wire
    bInvert  => bInvert,
    op       => ALUOp,
    z        => results(1),
    carryout => carry(2)     -- ... on to slice 2
);
```

- In `a => a(0)`, the left side is the 1-bit ALU's port and the right side is bit 0 of the 4-bit input. VHDL keeps them apart because the left of `=>` is always the component's port.
- `carry(1)` is an output of slice 0 and an input of slice 1. That shared signal is the wire between the slices.
- `bInvert` and `op` are not per-bit, so the same wire fans out to all four slices.
- Map unused per-slice outputs (`zero`, `less`, `overflow` on the middle slices) to `open`, which leaves the pin disconnected, or to throwaway signals.

Connect the chain's ends to the outside: `carry(0)` from your ALU-level carry-in (after the subtraction modification below, from `bInvert`), then `CarryOut <= carry(4);` and `result <= results;`.

### Using for ... generate

The four port maps differ only in the index, which is what `for ... generate` is for:

```vhdl
gen_alu: for i in 0 to 3 generate
    slice: alu1bit port map (
        a        => a(i),
        b        => b(i),
        carryin  => carry(i),
        bInvert  => bInvert,
        op       => ALUOp,
        z        => results(i),
        carryout => carry(i+1)
    );
end generate;
```

1. The label `gen_alu:` is required on a generate statement.
2. This is not a runtime loop. The compiler evaluates `i` while elaborating and stamps out four copies of the `alu1bit` hardware, as if you had written the port maps by hand. All four slices exist and run in parallel. VHDL describes hardware, not a program that runs top to bottom.
3. Each copy is labelled `slice` plus its index, so GTKWave's SST panel shows `gen_alu(0).slice`, `gen_alu(1).slice`, and so on.
4. Only the vector indices change between copies. `carry(i+1)` is computed at compile time, so it is legal and costs nothing.
5. End with `end generate;` (or `end generate gen_alu;`).

Connect the boundary outside the loop with plain assignments, such as `carry(0) <= bInvert;` and `CarryOut <= carry(4);`. If the top slice needs different wiring, you can use the signals you need by index (compute overflow from `carry(3)` and `carry(4)`, since nothing requires you to use every slice's outputs), or put an `if i = 3 generate ... end generate;` block inside the loop. For this lab, indexing into `carry` is simpler.

### Modifications for ALU status flags

#### Modification 1: Subtraction
Add a `bInvert` pin, and wire it to the bInvert input of all of your 1-bit ALUs, and wire it to the least significant ALU `carryIn` bit (you can replace the `carrys(0)` input which is not used).  

#### Modification 2: Overflow Detection
Add an `ovf` overflow signal that is equal to the `carryIn xor carryOut` of the most significant ALU.  Add an `overflow` pin to your 4-bit ALU, and set `overflow` to `ovf` just like you did with the `result` signal above.

#### Modification 3: less than status bit
Add a `less` than output pin that is the most significant `results` bit `xor` the `ovf` detection signal.

### Extra Credit (20%): Zero Flag

Create a `zero` flag pin for your 4-bit ALU as follows:

```vhdl
zero : out std_logic;
```

Create and use a 4-bit `or` gate, and a `not` gate, to bitwise `or` together all four bits of your `results` signal, and invert that.  Your inverted output writes to the `zero` flag.

### Flag Formulas for the 4-Bit ALU

The [1-Bit ALU lab](../Labs/ALU1Bit) explains why each flag works, with a truth table for overflow. Here are the same four formulas in the `results` and `carry(4 downto 0)` naming from this page. Where the lab asks you to build a flag from gates, as with the extra-credit zero flag, the formula tells you which gates to wire.

**Zero:** OR all the bits and invert.

```vhdl
zero <= not (results(3) or results(2) or results(1) or results(0));
```

Check: `0101 - 0101` is `0101 + 1010 + 1`, so `results = "0000"` and `zero = 1`.

**Overflow:** the carry into the MSB slice xor the carry out of it.

```vhdl
overflow <= carry(3) xor carry(4);
```

Check: `0111 + 0001` gives `carry(3) = 1` and `carry(4) = 0`, so overflow is 1 (the result `1000` is -8, not 8).

**Negative (less):** the sign bit.

```vhdl
negative <= results(3);
```

Check: `0011 - 0101` gives `results = "1110"` (-2), so `results(3) = 1`. In this lab's `less` modification you xor this bit with `ovf`, so the answer stays correct when the subtraction itself overflows.

**Carry-out:** the top of the ripple chain.

```vhdl
CarryOut <= carry(4);
```

Check: `1111 + 0001` gives `results = "0000"` and `carry(4) = 1`, but overflow is 0 (`1 xor 1`), because signed -1 + 1 = 0 is correct.

### Testing the 4-Bit ALU

You don't need a new testbench design - reuse the 1-bit ALU testbench pattern from the previous lab, with two changes: the stimulus signals become `std_logic_vector(3 downto 0)` (so you assign string literals like `"0111"` instead of `'0'`/`'1'`), and you should assert the flag outputs alongside the result.  For example:

```vhdl
-- ADD 7 + 1: expect signed overflow
ta <= "0111"; tb <= "0001"; tbInvert <= '0'; tALUOp <= "10";
wait for 30 ns;
assert tresult = "1000" report "ADD 7+1 result failed";
assert toverflow = '1'  report "ADD 7+1 should overflow";

-- ADD 15 + 1: expect carry-out but no overflow
ta <= "1111"; tb <= "0001"; tbInvert <= '0'; tALUOp <= "10";
wait for 30 ns;
assert tresult = "0000"   report "ADD 15+1 result failed";
assert tCarryOut = '1'    report "ADD 15+1 should carry out";
assert toverflow = '0'    report "ADD 15+1 should not overflow";

-- SUB 5 - 5: expect a zero result (and the zero flag, if you did the extra credit)
ta <= "0101"; tb <= "0101"; tbInvert <= '1'; tALUOp <= "10";
wait for 30 ns;
assert tresult = "0000" report "SUB 5-5 result failed";
assert tzero = '1'      report "SUB 5-5 should set the zero flag";
```

(Adjust the `ALUOp` codes and signal names to match your own design - for instance, if your mux passes the adder on `"10"` as shown here, or on a different code, use yours.  As always, allow the full `wait for 30 ns` so the carry has time to ripple through all four slices' gate delays before you assert.)

Try [alu4_smoke.vhd]({{ site.baseurl }}/files/vhdl/alu4_smoke.vhd) with the [GHDL quick check instructions](../Labs/AdderDesign#quick-checks-with-ghdl). List the components, the 1-bit ALU and then `ALU4`. Use `alu4_smoke` as the testbench. It assumes you added `bInvert` and `less`. If you kept the 1-bit example's ADD code, change `ALUOp => "10"` to `ALUOp => "00"` in the check.

## What to Turn In

- **Files:** your labeled circuit diagram, the `.vhd` files for the 1-bit ALU and the 4-bit ALU, a testbench, and a readme that explains your design and answers the lab's questions. If you do the extra credit zero flag, include it in the 4-bit ALU and say so in the readme; it is optional.
- **Where and format:** Upload one zip file to Canvas. The readme can be text, PDF, or Markdown.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** ghdl work libraries (`work-obj93.cf`), compiled executables, `.vcd` waveform dumps, editor or OS files, and old copies of your VHDL. Never include secrets, passwords, or personal data.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Your diagram shows each slice's carry out feeding the next slice's carry in.
- `0111 + 0001` sets overflow, and `1111 + 0001` sets the carry out but not overflow.
- `0011 - 0101` gives `1110` with `less` set.
- Every flag is asserted in your testbench, not just the result.
- If you did the zero flag, `0101 - 0101` sets it.
