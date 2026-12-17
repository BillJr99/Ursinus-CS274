---
layout: assignment
permalink: /Labs/ALUDesign
title: "CS274: Computer Architecture - ALU Design"
excerpt: "CS274: Computer Architecture - ALU Design"

info:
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
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, or not submitted at all (the deliverable closes 10 days after its due date, and nothing is accepted in finals week)"
      beginning: "Submitted 3 to 5 days late (a 30% to 50% late penalty)"
      progressing: "Submitted 1 or 2 days late (a 10% to 20% late penalty at 10% per day)"
      proficient: "Submitted on or before the due date and time, with no late penalty"
    - weight: 3
      description: "Submission logistics"
      preemerging: "Not submitted where the assignment says (for example, emailed or shared through a link nobody can open), or the submission cannot be opened"
      beginning: "Submitted in the right place, but several details are off, or the grader had to ask for a file or a link to be fixed"
      progressing: "Submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a second duplicate submission, or a missing team member name"
      proficient: "Submitted as a single submission in Canvas, using the .vhd files and a readme (text, PDF, or Markdown); every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each entity is commented, and the readme shows how to compile, run, and view the waveform and answers the lab's questions; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: a .vhd file and testbench for each component, the ALU, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no ghdl work libraries (work-obj93.cf), compiled executables, .vcd waveform dumps, editor or OS files, or old copies of the VHDL, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Components are in separate files, built from gates up to the ALU, and the readme follows the same order"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide, and files cannot be told apart by name"
      beginning: "Many names are vague (x, temp, file1, final2) or ignore a convention the assignment or style guide sets"
      progressing: "Names are mostly meaningful and follow the required conventions, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Entity, component, signal, and file names say what they are (for example, and2, and2_tb, alu1bit), each file is named for its entity, and testbench files end in _tb"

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

**Note**: This is the original combined ALU design lab, which has since been split into the [Adder Design](../Labs/AdderDesign) and [1 Bit ALU](../Labs/ALU1Bit) labs.  It is provided here as an end-to-end practice exercise: if you can work through this page from a blank directory without referring back to your prior submissions, you have mastered the VHDL design workflow for the ALU.  It also makes a good review before designing the [4 Bit ALU](../Labs/ALU4Bit).

In this lab, you will use a tool called [ghdl](http://ghdl.free.fr/download.html) to compile Virtual Hardware Description Language (VHDL) code that describes circuit wirings for various logic components.  On Mac OS systems, you can install ghdl using [homebrew](https://brew.sh/) via this command: `brew install --cask ghdl gtkwave`, and on Linux, you can install using this command: `sudo apt-get install ghdl gtkwave` (these will also install the gtkwave system that Windows users will download later in this lab).

### Background: VHDL

A basic circuit can be expressed using the VHDL language as follows:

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

This `and` gate features two input pins and a single output pin.  Its behavior is defined using the logic formula `a and b` with an optional 2 ns delay (to simulate propagation delay).

To test a circuit, you can create a `testbench` that actuates the circuit with values you can specify:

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

This testbench has no pins of its own, but rather creates signals for the pins of the circuit it is testing (`input` and `output`).  It imports the `and2` circuit, and starts a process to test each set of values and assert their output.

#### Structural Circuit Definitions

An important feature of VHDL is that it allows you to import other components and wire them directly, rather than having to define everything behaviorally through potentially complex boolean logic formulas.

For example, suppose you've created the `and` gate above and a similar `xor` gate.  You could combine them by simulating the wiring using a structural definition to create a half adder:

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

You can compile and run your vhdl program by compiling each vhdl file, and simulating the testbench:

```
ghdl -a and2.vhd
ghdl -a and2_tb.vhd
ghdl -e and2_tb
ghdl -r and2_tb --vcd=waveform.vcd # on some systems, the command may be: ./and2_tb --vcd=waveform.vcd
```
This will output the report statements within the testbench and output a waveform timeline that you can view in `gtkwave`.

You can view the waveform by downloading a tool called [gtkwave](https://sourceforge.net/projects/gtkwave/), and running:

```
gtkwave waveform.vcd
```

You may need to zoom in and out of the gtk window to see the whole waveform.

### What to Do

1. Create and test a 2-bit and gate
2. Create and test a 2-bit or gate
3. Create and test a full adder that accepts `a`, `b`, and `carryIn`, and outputs `sum` and `carryOut`, either behaviorally or structurally.
4. Create and test a 3-bit and gate
5. Create and test a 4-to-1 multiplexor according to this design:
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer.jpg" alt="4-1 multiplexor">
<br>
<img src="https://www.tutorialspoint.com/digital_circuits/images/4_1_multiplexer_circuit_diagram.jpg" alt="Circuit design for the 4-1 multiplexor">
6. Create a structural ALU component that wires together a 2-bit and gate, a 2-bit or gate, and a full adder, and then multiplexes them together according to a select input, as shown in this design:
<img src="https://max.cs.kzoo.edu/cs230/Resources/ALU/SimpleALU.png" alt="1 bit ALU">

## What to Turn In

- **Files:** a `.vhd` file and a testbench file for each component and for the ALU, and a readme that shows how to compile, run, and view the waveform and answers the lab's questions.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, PDF, or Markdown.
- **Naming:** Name the file `aludesign-<lastname>.zip`. The page does not set a name, so use the `<assignment>-<lastname>` pattern (for example, `aludesign-smith.zip`). Name each `.vhd` file for its entity (for example, `and2.vhd`), and end each testbench file name with `_tb` (for example, `and2_tb.vhd`).
- **Leave out:** ghdl work libraries (`work-obj93.cf`), compiled executables, `.vcd` waveform dumps, editor or OS files, and old copies of your VHDL, and no secrets, passwords, or personal data.
