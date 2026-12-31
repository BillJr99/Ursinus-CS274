---
layout: assignment
permalink: /Labs/ALUDesign
title: "CS274: Computer Architecture - ALU Design"
excerpt: "CS274: Computer Architecture - ALU Design"

info:
  purpose: "This is the original combined ALU design lab, kept as an end-to-end practice exercise. If you can work through it from an empty folder without looking at your earlier submissions, you have the VHDL design workflow down. It is also good review before the 4 Bit ALU lab."
  tilt:
    task: "Write and test VHDL for a 2-bit AND, a 2-bit OR, a full adder, a 3-bit AND and a 4-to-1 multiplexor, then wire a 1 bit ALU from them. Use both structural and behavioral descriptions."
    criteria: "I look for working components with testbenches, a structural ALU, a clear compile, run and waveform procedure in your readme, and answers to the lab's questions. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To design an ALU using logic gates
    - To implement an ALU design using both a structural and behavioral approach using VHDL

  rubric:
    - weight: 8
      description: "2-bit and gate and 2-bit or gate"
      preemerging: "Neither gate works"
      beginning: "One gate is correct and the other is wrong or missing"
      progressing: "Both gates are correct but one testbench misses a pair"
      proficient: "Both gates compile, and their testbenches cover all four input pairs with passing asserts"
    - weight: 12
      description: "Full adder"
      preemerging: "There is no full adder"
      beginning: "The full adder compiles but several outputs are wrong"
      progressing: "The full adder is correct for seven of eight combinations"
      proficient: "The full adder accepts a, b, and carryIn, gives the right sum and carryOut for all eight combinations, and is tested"
    - weight: 8
      description: "3-input and gate"
      preemerging: "There is no 3-input and gate"
      beginning: "The gate compiles but fails some inputs"
      progressing: "The gate is correct for most inputs"
      proficient: "The 3-input and gate gives the right output for all eight inputs and is tested"
    - weight: 14
      description: "4-to-1 multiplexor"
      preemerging: "There is no mux"
      beginning: "The mux compiles but works for only some inputs"
      progressing: "The mux is correct for three select values"
      proficient: "The mux passes the right input for each of the four select values, with internal signals and a test of each"
    - weight: 18
      description: "Structural ALU wiring gates, adder, and mux"
      preemerging: "There is no ALU"
      beginning: "The ALU compiles but the wiring gives wrong results for most operations"
      progressing: "The ALU works for two of three operations"
      proficient: "The ALU instantiates the and gate, the or gate, and the full adder, selects them with the mux, and gives correct results for and, or, and add"
    - weight: 8
      description: "Structural and behavioral approaches"
      preemerging: "The lab's two approaches are not shown"
      beginning: "Only one approach is used"
      progressing: "Both approaches appear but are not compared"
      proficient: "At least one component is written both structurally and behaviorally, and the readme compares the two"
    - weight: 6
      description: "Compile, run, and waveform"
      preemerging: "No simulation evidence is included"
      beginning: "Only partial evidence is shown"
      progressing: "The commands are shown but the waveform is missing"
      proficient: "The readme shows the ghdl commands and a gtkwave waveform that matches the tests"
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
      proficient: "Each entity is commented, and the readme shows how to compile, run, and view the waveform and answers the lab's questions; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: a .vhd file and testbench for each component, the ALU, and the readme"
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
      proficient: "Components are in separate files, built from gates up to the ALU, and the readme follows the same order"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: https://lauri.xn--vsandi-pxa.com/hdl/ghdl.html
      rtitle: Using ghdl
    - rlink: https://lauri.xn--vsandi-pxa.com/hdl/gtkwave.html
      rtitle: Producing and viewing ghdl waveforms with GtkWave
    - rlink: ../Activities/ALU
      rtitle: ALU Activity
    - rlink: ../Labs/AdderDesign
      rtitle: Adder Design Lab
    - rlink: ../Labs/ALU1Bit
      rtitle: 1 Bit ALU Lab

tags:
  - alu
  - vhdl

---

## What to Do

This lab has since been split into the [Adder Design](../Labs/AdderDesign) and [1 Bit ALU](../Labs/ALU1Bit) labs. It stays here as practice: do it after those two, and before the [4 Bit ALU](../Labs/ALU4Bit).

This lab uses [`ghdl`](http://ghdl.free.fr/download.html) and `gtkwave`. Install and check them with [Installing the Tools](../Labs/AdderDesign#installing-the-tools) in the Adder Design lab. On macOS, `brew install --cask ghdl gtkwave` installs both. On Linux, run `sudo apt-get install ghdl gtkwave`.

### Background: VHDL

The [Adder Design lab](../Labs/AdderDesign#background-vhdl) explains this circuit and its testbench line by line. In short, `and2` has two input pins and one output pin, and `z <= a and b after 2 ns` adds a 2 ns propagation delay.

<!-- run: id=cs274-lab-aludesign-1 viz=wave -->
```vhdl
library ieee;
use ieee.std_logic_1164.all;

entity and2 is
    port (
        a  : in  std_logic;
        b  : in  std_logic;
        z : out std_logic);
end and2;

architecture behavioral of and2 is
begin
    z <= a and b after 2 ns;
end;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-aludesign-1) <!-- code-viz link -->

The testbench has no pins of its own. It creates signals for the pins of the circuit under test, imports `and2`, and runs a process that applies each set of values and asserts the output.

<!-- run: id=cs274-lab-aludesign-2 viz=wave setup=cs274-lab-aludesign-1 -->
```vhdl
library ieee;
use ieee.std_logic_1164.all;

entity and2_tb is
end and2_tb;

architecture behavior of and2_tb is
    component and2 is
    port (
        a  : in  std_logic;
        b  : in  std_logic;
        z : out std_logic);    
    end component;
    
    signal input  : std_logic_vector(1 downto 0);
    signal output : std_logic;
begin
    test1: and2 port map (
        a => input(0),
        b => input(1),
        z => output
    );

    tb_proc: process
    begin
        input <= "00"; wait for 30 ns; assert output = '0' report "0&0 failed";
        input <= "01"; wait for 30 ns; assert output = '0' report "0&1 failed";
        input <= "10"; wait for 30 ns; assert output = '0' report "1&0 failed";
        input <= "11"; wait for 30 ns; assert output = '1' report "1&1 failed";
        report "Testbench finished";
        wait;
    end process;
end;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-aludesign-2) <!-- code-viz link -->

#### Structural Circuit Definitions

VHDL lets you import other components and wire them directly, instead of writing everything as one boolean formula. If you have the `and` gate above and a similar `xor` gate, you can wire them as a **structural** definition of a half adder:

```vhdl
library IEEE;
use IEEE.std_logic_1164.all;

entity half_adder is
	port (
		a: in STD_LOGIC;
		b: in STD_LOGIC;
		sum: out STD_LOGIC;
		carry: out STD_LOGIC
	);
end half_adder;
  
architecture structural of half_adder is	

  component xor_2
	  port(a,b : in std_logic;
	       c   : out std_logic);
  end component;
  
  component and_2
	  port(a,b : in std_logic;
	  c   : out std_logic);
  end component;
  
begin
	X1 : xor_2 port map(a => a, b => b, c => sum);
	A1 : and_2 port map(a => a, b => b, c => carry);
end structural;
```

### Using ghdl

The workflow and common errors are in [Using ghdl](../Labs/AdderDesign#using-ghdl). Compile each file, then simulate the testbench:

```
ghdl -a and2.vhd
ghdl -a and2_tb.vhd
ghdl -e and2_tb
ghdl -r and2_tb --vcd=waveform.vcd # on some systems, the command may be: ./and2_tb --vcd=waveform.vcd
```

This prints the testbench's `report` messages and writes a waveform. View it with `gtkwave` (see [Reading the Waveform](../Labs/AdderDesign#reading-the-waveform-in-gtkwave)):

```
gtkwave waveform.vcd
```


### The Steps

Test each component with a testbench before you go on.

1. Create and test a 2-bit and gate.
2. Create and test a 2-bit or gate.
3. Create and test a full adder that accepts `a`, `b` and `carryIn`, and outputs `sum` and `carryOut`, either behaviorally or structurally.
4. Create and test a 3-bit and gate.
5. Create and test a 4-to-1 multiplexor according to this design:
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer.jpg" alt="4-1 multiplexor">
<br>
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer_circuit_diagram.jpg" alt="Circuit design for the 4-1 multiplexor">
6. Create a structural ALU component that wires together a 2-bit and gate, a 2-bit or gate and a full adder, and then multiplexes them together according to a select input, as shown in this design:
<img src="../images/diagrams/alu-1bit.svg" alt="1 bit ALU">

You can run the [GHDL quick checks](../Labs/AdderDesign#quick-checks-with-ghdl) on your AND gate and full adder before wiring them into your ALU.

## What to Turn In

Upload one zip file to Canvas with:

- a `.vhd` file and a testbench file for each component and for the ALU
- a readme (text, PDF or Markdown) that shows how to compile, run and view the waveform, and answers the lab's questions

Name the files clearly and use one convention throughout. Leave out ghdl work libraries (`work-obj93.cf`), compiled executables, `.vcd` waveform dumps, editor or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each component, the structural and behavioral approaches and the compile and waveform steps, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Every testbench ends with "Testbench finished" and no failed assertions.
- The ALU's select input picks the AND, OR or add result, and you tested all three.
- You can rebuild everything from your readme in a fresh folder.
