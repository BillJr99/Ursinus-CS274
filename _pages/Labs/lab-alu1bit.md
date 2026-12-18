---
layout: assignment
permalink: /Labs/ALU1Bit
title: "CS274: Computer Architecture - 1 Bit ALU Design"


info:
  purpose: "A 1 bit ALU is the building block of every processor's arithmetic unit. In this lab you build one from the adder you already have, add a multiplexor to pick the operation, and add subtraction and status flags. You also see why overflow, zero and less-than each come from one simple gate."
  tilt:
    task: "Write and test VHDL for a 3-input AND, a 4-input OR, a 4-to-1 and a 2-to-1 multiplexor, then wire them with your full adder into a 1 bit ALU with a subtraction input and a testbench."
    criteria: "I look for working components with testbenches, a structural ALU that selects among AND, OR and add, subtraction through a `bInvert` input, correct flag outputs, and a readme that explains how to compile and run. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To synthesize an adder and classic logic gates into a 1-bit ALU

  rubric:
    - weight: 8
      description: "3-input and gate and 4-input or gate"
      preemerging: "Neither gate is correct or tested"
      beginning: "One gate is correct and the other is wrong or missing"
      progressing: "Both gates are correct but one lacks complete tests"
      proficient: "Both gates compile and are tested for all input combinations with passing asserts"
    - weight: 12
      description: "4-to-1 multiplexor"
      preemerging: "There is no mux"
      beginning: "The mux works only for some inputs, or has no internal signals"
      progressing: "The mux is correct for three of four select values"
      proficient: "The mux has I0 to I3, a 2-bit select s, four internal signals, and an output, and passes the right input for each select value, with tests"
    - weight: 14
      description: "Structural 1-bit ALU"
      preemerging: "There is no ALU"
      beginning: "The ALU compiles but the mux wiring gives wrong results for most operations"
      progressing: "The ALU works for two of the three operations"
      proficient: "The ALU wires an and gate, an or gate, and the full adder into the mux selected by ALUOp, and gives the correct result for and, or, and add"
    - weight: 10
      description: "Subtraction with bInvert and a 2-to-1 mux"
      preemerging: "Subtraction is not implemented"
      beginning: "bInvert is added but is not wired to the b input"
      progressing: "The mux works but subtraction is wrong because carryIn is not set"
      proficient: "A 2-to-1 mux selects b or not b by bInvert, and with carryIn = 1 the ALU subtracts correctly"
    - weight: 12
      description: "Status flags: overflow, zero, less, carryout"
      preemerging: "No flags are provided"
      beginning: "Two flags are correct, or flags are defined but never tested"
      progressing: "Three of the four flags are correct"
      proficient: "overflow is carryIn xor carryOut, zero is the inverted or of the result, less is derived from the result and overflow, and carryout is passed through, each correct in tests"
    - weight: 10
      description: "Testbench with assertions on result and flags"
      preemerging: "There is no testbench"
      beginning: "The testbench has stimulus but few asserts, or asserts that fail"
      progressing: "The testbench asserts the result but only some flags"
      proficient: "The testbench drives all operations and asserts both the result and the flags, and all asserts pass in ghdl"
    - weight: 8
      description: "Bolded questions and flag explanations"
      preemerging: "The questions are not answered"
      beginning: "Answers are present but mostly restate the lab"
      progressing: "Answers are correct but brief for one flag"
      proficient: "The readme answers the bolded questions, including why overflow is carryIn xor carryOut and how zero and less work"
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before it locks (10 days after the due date)."
      beginning: "Submitted two or more days late, before it locks."
      progressing: "Submitted up to one day late."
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
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Each entity has a comment describing its ports and behavior, the readme shows how to compile and run the testbench, and it answers the bolded questions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: a .vhd file and testbench for each gate, the 4-to-1 mux, the 2-to-1 mux, and the 1-bit ALU, and the readme"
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
      proficient: "Gates, muxes, adder, and ALU are in separate files with testbenches, and the ALU's port map follows the order of the design diagram"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Labs/AdderDesign
      rtitle: Adder Design Lab

tags:
  - alu
  - vhdl

---


### What to Do

#### Create a 1-bit ALU

Using the adder circuit from the prior lab, create a 1-bit ALU by creating and wiring the following additional components:

1. Create and test a 3-bit and gate, and a 4-bit or gate
2. Create and test a 4-to-1 multiplexor according to the design below.  You will create four input pins (`I0`, `I1`, `I2`, and `I3`), one select input (`s`: a 2-bit `std_logic_vector`), and an output pin.  Create four internal signals (`sig1`, `sig2`, `sig3`, and `sig4`) to hold the intermediate values.  You can port map four and gates to signals like this:
```vhdl
signal not_s0, not_s1 : std_logic;
...
not_s0 <= not s(0);
not_s1 <= not s(1);
A1: and3 port map(w => I0, x => not_s0, y => not_s1, z => sig1);
```
Using these and gates, allow `I0` to pass when `s` is `10`, `I1` when `s` is `01`, and so on.  If a bit of `s` is `0`, invert it to produce a `1`.
Finally, You can `or` together the four internal signals, and wire that to the output pin, to complete the multiplexor.  Note that if you only need fewer than 4 inputs to your multiplexor (say, one for the adder, one for the `and` gate, and one for the `or` gate), you can simply wire `I0`, `I1`, and `I2` to those pins or signals, and then create a placeholder signal that you can wire to `I3`.  This will leave that pin essentially disconnected, or &quot;floating&quot;.  In other words, you can port map `I3` to `'0'`.
<br>
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer.jpg" alt="4-1 multiplexor">
<br>
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer_circuit_diagram.jpg" alt="Circuit design for the 4-1 multiplexor">
3. Create a structural ALU component that wires together a 2-bit and gate, a 2-bit or gate, and a full adder, and then multiplexes them together according to a select input, as shown in this design:
<br>
<img src="https://max.cs.kzoo.edu/cs230/Resources/ALU/SimpleALU.png" alt="1 bit ALU">
<br>
Your ALU will include an input called `ALUOp`, which is a `std_logic_vector(1 downto 0)`.  You will wire this to the select input of the mux to choose which operation your ALU will perform!

When finished with this base design, make the following modification.

#### Subtraction
1. Create and test a 2-to-1 multiplexor according to this design (note that your select input will only be 1 bit now!):
<br>
<img src="https://www.electronicshub.org/wp-content/uploads/2021/04/Logic-Circuit-of-2-to-1-MUX.jpg" alt="2-1 multiplexor">
2. Add a `bInvert` input bit to your design, and multiplex the input signal `b` with `not b` (using a 2-input mux), and use the resulting mux output as a signal to the remaining `b` inputs.

#### Testing

Here is an example testbench for the 1-bit ALU (you may need to change the labels to match the ones you used).  It's a good idea to also assert the values of the flag signals like `zero`, `less`, and `overflow`, which is left as an exercise for you.  One pitfall to know about before you name your own ports: `select` is a **reserved word** in VHDL (it's used by the `with ... select` statement), so you can't use it as a port name - that's why the operation-select port below is named `op` instead.  If you ever get a mysterious syntax error on a line that looks fine, check whether you've accidentally used a reserved word (`select`, `in`, `out`, `signal`, ...) as a name.

```
library ieee;
use ieee.std_logic_1164.all;

entity alu1bit_tb is
end alu1bit_tb;

architecture behavior of alu1bit_tb is
    component alu1bit
    port (
        a        : in  std_logic;
        b        : in  std_logic;
        carryin  : in  std_logic;
        bInvert  : in  std_logic;
        op       : in  std_logic_vector(1 downto 0);
        z        : out std_logic;
        carryout : out std_logic;
        zero     : out std_logic;
        less     : out std_logic;
        overflow : out std_logic
    );
    end component;

    signal ta, tb, tcarryin, tbInvert : std_logic;
    signal tselect : std_logic_vector(1 downto 0);
    signal tz, tcarryout, tzero, tless, toverflow : std_logic;
begin
    uut: alu1bit port map (
        a        => ta,
        b        => tb,
        carryin  => tcarryin,
        bInvert  => tbInvert,
        op       => tselect,
        z        => tz,
        carryout => tcarryout,
        zero     => tzero,
        less     => tless,
        overflow => toverflow
    );

    tb_proc: process
    begin
        -- Test ADD (select = "00", bInvert = '0')
        tselect <= "00"; tbInvert <= '0';
        
        ta <= '0'; tb <= '0'; tcarryin <= '0'; wait for 30 ns; assert tz = '0' report "ADD 0+0+0 failed";
        ta <= '0'; tb <= '0'; tcarryin <= '1'; wait for 30 ns; assert tz = '1' report "ADD 0+0+1 failed";
        ta <= '0'; tb <= '1'; tcarryin <= '0'; wait for 30 ns; assert tz = '1' report "ADD 0+1+0 failed";
        ta <= '0'; tb <= '1'; tcarryin <= '1'; wait for 30 ns; assert tz = '0' report "ADD 0+1+1 failed";
        ta <= '1'; tb <= '0'; tcarryin <= '0'; wait for 30 ns; assert tz = '1' report "ADD 1+0+0 failed";
        ta <= '1'; tb <= '0'; tcarryin <= '1'; wait for 30 ns; assert tz = '0' report "ADD 1+0+1 failed";
        ta <= '1'; tb <= '1'; tcarryin <= '0'; wait for 30 ns; assert tz = '0' report "ADD 1+1+0 failed";
        ta <= '1'; tb <= '1'; tcarryin <= '1'; wait for 30 ns; assert tz = '1' report "ADD 1+1+1 failed";

        -- Test SUBTRACT (select = "00", bInvert = '1')
        tselect <= "00"; tbInvert <= '1';
        
        ta <= '0'; tb <= '0'; tcarryin <= '1'; wait for 30 ns; assert tz = '0' report "SUB 0-0 failed";
        ta <= '0'; tb <= '1'; tcarryin <= '1'; wait for 30 ns; assert tz = '1' report "SUB 0-1 failed";
        ta <= '1'; tb <= '0'; tcarryin <= '1'; wait for 30 ns; assert tz = '1' report "SUB 1-0 failed";
        ta <= '1'; tb <= '1'; tcarryin <= '1'; wait for 30 ns; assert tz = '0' report "SUB 1-1 failed";

        -- Test AND (select = "01", bInvert irrelevant)
        tselect <= "01"; tbInvert <= '0';
        tcarryin <= '0'; -- carryin not used for AND
        
        ta <= '0'; tb <= '0'; wait for 30 ns; assert tz = '0' report "AND 0&0 failed";
        ta <= '0'; tb <= '1'; wait for 30 ns; assert tz = '0' report "AND 0&1 failed";
        ta <= '1'; tb <= '0'; wait for 30 ns; assert tz = '0' report "AND 1&0 failed";
        ta <= '1'; tb <= '1'; wait for 30 ns; assert tz = '1' report "AND 1&1 failed";

        -- Test OR (select = "10", bInvert irrelevant)
        tselect <= "10"; tbInvert <= '0';
        tcarryin <= '0'; -- carryin not used for OR
        
        ta <= '0'; tb <= '0'; wait for 30 ns; assert tz = '0' report "OR 0|0 failed";
        ta <= '0'; tb <= '1'; wait for 30 ns; assert tz = '1' report "OR 0|1 failed";
        ta <= '1'; tb <= '0'; wait for 30 ns; assert tz = '1' report "OR 1|0 failed";
        ta <= '1'; tb <= '1'; wait for 30 ns; assert tz = '1' report "OR 1|1 failed";

        report "Testbench finished successfully";
        wait;
    end process;
end behavior;
```

### Test Bench Walkthrough

The testbench follows the same recipe as the `and2` testbench in the adder lab, with more wires.

1. `entity alu1bit_tb is ... end alu1bit_tb;` has no ports. A testbench is the outside world that pokes at your circuit, so all of its wiring is internal.
2. `component alu1bit ... end component;` copies the port list of the circuit under test, like a function prototype in C. The names and types must match your `alu1bit` entity exactly, or elaboration fails.
3. Each `signal` is a wire. `ta`, `tb`, `tcarryin`, `tbInvert` and `tselect` drive the inputs. `tz`, `tcarryout`, `tzero`, `tless` and `toverflow` observe the outputs. You cannot assign to a port directly, only connect a wire to it. The `t` prefix means "test" and keeps these names apart from the port names.
4. `uut: alu1bit port map (a => ta, ...)` creates one copy of your ALU (`uut` is "unit under test"). This is named association: the left of each `=>` is the component's port, and the right is your wire. Because every connection is named, line order does not matter. Positional association, `port map (ta, tb, ...)`, is shorter, but one misordered signal wires your circuit wrong without any error. With ten ports, use names.
5. Each test line assigns the inputs, runs `wait for 30 ns`, and then `assert`s the output. The wait is longer than the total gate delay (2 ns per gate through the mux, adder and mux again). The `report` text prints only when the assertion fails, so silence means passing.
6. A process restarts from the top forever. The final bare `wait;` suspends it permanently, so the tests run once and the simulation ends.

### Deriving the Flag Outputs

Your ALU reports four status flags next to its result. The 4-bit ALU lab uses the same formulas, so this page explains them once.

#### Overflow: `carryIn xor carryOut` of the most-significant bit

In two's complement, overflow means the true result does not fit in the available bits, such as two positive numbers adding to a "negative" pattern. Overflow happens exactly when the carry into the sign bit differs from the carry out of it. A carry into the sign bit changes the apparent sign, and a carry out of it falls off the end. If both or neither happen, the sign is consistent with ordinary arithmetic. If exactly one happens, the sign bit is corrupted.

| carryIn (to MSB) | carryOut (of MSB) | overflow | Example at the MSB position |
|:---:|:---:|:---:|:---|
| 0 | 0 | 0 | `0 + 0 + 0 = 0`: no carry anywhere |
| 0 | 1 | 1 | `1 + 1 + 0 = 10`: carry out, none in |
| 1 | 0 | 1 | `0 + 0 + 1 = 1`: carry in, none out |
| 1 | 1 | 0 | `1 + 1 + 1 = 11`: carry in and out |

Worked 4-bit example: `0111 + 0001` (7 + 1). The carry into the MSB is 1, and `0 + 0 + 1 = 1` produces no carry out, so `1 xor 0 = 1`. The result `1000` reads as -8, so the flag is right to fire.

For the 1-bit ALU the only bit is the MSB, so `overflow <= carryin xor carryout`. Expose it as a pin now so the 4-bit lab can take it from the top slice.

#### Zero: NOR of all result bits

The result is zero exactly when no result bit is 1. OR the bits together and invert: `zero <= not (all result bits or'd together)`. For one bit this is `zero <= not z`. For four bits it is `not (r(3) or r(2) or r(1) or r(0))`.

| result (4-bit example) | OR of bits | zero |
|:---:|:---:|:---:|
| `0000` | 0 | 1 |
| `0001` | 1 | 0 |
| `1000` | 1 | 0 |

#### Negative / less: the MSB of the result

The MSB of a two's complement number is its sign bit, so the `less` flag (a - b < 0) is the MSB of the subtraction result. For one bit, `less <= z`. For example, `3 - 5` in 4 bits is `0011 + 1010 + 1 = 1110` (-2). The MSB is 1, so `less = 1`, and 3 < 5.

#### Carry-out: the adder's final carry

`carryout` is the carry output of the most significant full adder, passed to a pin. Carry-out says the result does not fit as an unsigned number. Overflow says it does not fit as a signed number. They can disagree in both directions:

* `1111 + 0001 = (1)0000`: carryout = 1 (unsigned 15 + 1 = 16 does not fit) but overflow = 0 (signed -1 + 1 = 0 is correct, and both carries are 1).
* `0111 + 0001 = 1000`: carryout = 0 but overflow = 1 (signed 7 + 1 is not -8).

#### Asserting the Flags in Your Testbench

Assert the flag outputs as well as `tz`. Add these after a `wait for 30 ns` so the flags have settled:

```vhdl
-- After SUB 1-1 (result should be 0): the zero flag should be set
ta <= '1'; tb <= '1'; tcarryin <= '1'; tbInvert <= '1'; tselect <= "00";
wait for 30 ns;
assert tzero = '1' report "zero flag not set for 1-1";

-- After SUB 0-1 (result is negative): the less flag should be set
ta <= '0'; tb <= '1'; tcarryin <= '1'; tbInvert <= '1'; tselect <= "00";
wait for 30 ns;
assert tless = '1' report "less flag not set for 0-1";

-- ADD 1+1: carry in (0) differs from carry out (1), so overflow should be set
ta <= '1'; tb <= '1'; tcarryin <= '0'; tbInvert <= '0'; tselect <= "00";
wait for 30 ns;
assert toverflow = '1' report "overflow flag not set for 1+1";
```

## What to Turn In

- **Files:** a `.vhd` file and a testbench file for each gate, the 4-to-1 mux, the 2-to-1 mux, and the 1-bit ALU, and a readme that explains how to compile and run the testbench and answers the bolded questions.
- **Where and format:** Upload one zip file to Canvas. The readme can be text, PDF, or Markdown.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** ghdl work libraries (`work-obj93.cf`), compiled executables, `.vcd` waveform dumps, editor or OS files, and old copies of your VHDL. Never include secrets, passwords, or personal data.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Every component passes its own testbench before you use it in the ALU.
- `ALUOp` selects AND, OR and add, and your testbench checks all three.
- With `bInvert` set and a carry in of 1, the ALU subtracts: `5 - 3` gives `2`.
- Your port is not named `select`, which is a reserved word in VHDL.
- The flag outputs (`zero`, `less`, `overflow`) are asserted in the testbench.
