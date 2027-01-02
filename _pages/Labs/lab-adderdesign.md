---
layout: assignment
permalink: /Labs/AdderDesign
title: "CS274: Computer Architecture - Adder Design"


info:
  purpose: "An adder is the first circuit that does arithmetic, and VHDL lets you describe it as text and watch it work. In this lab you learn the whole VHDL workflow on small gates: write a component, write a testbench, simulate it and read the waveform. Then you wire gates together into a half adder and a full adder, the way hardware reuses parts."
  tilt:
    task: "Install ghdl and gtkwave, then write and test a 2-bit AND, XOR and OR gate and a full adder built from two half adders. Show your commands and a waveform in your readme."
    criteria: "I look for working gates and adders with testbenches, a full adder wired from two half adders, a readme with your ghdl commands and a waveform, and answers to the bolded questions. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To design an adder using logic gates
    - To implement an adder design using both a structural and behavioral approach using VHDL

  rubric:
    - weight: 8
      description: "2-bit and gate with a testbench"
      preemerging: "There is no and gate"
      beginning: "The gate compiles but is not tested, or has a wrong output for one pair"
      progressing: "The gate is correct but the testbench misses one input pair or has no asserts"
      proficient: "The and2 entity compiles with ghdl, and its testbench covers all four input pairs with assert statements that pass"
    - weight: 8
      description: "2-bit xor gate with a testbench"
      preemerging: "There is no xor gate"
      beginning: "The gate compiles but is not tested, or has a wrong output"
      progressing: "The gate is correct but the testbench misses a pair or has no asserts"
      proficient: "The xor2 entity compiles, and its testbench covers all four input pairs with passing asserts"
    - weight: 8
      description: "2-bit or gate with a testbench"
      preemerging: "There is no or gate"
      beginning: "The gate compiles but is not tested, or has a wrong output"
      progressing: "The gate is correct but the testbench misses a pair or has no asserts"
      proficient: "The or2 entity compiles, and its testbench covers all four input pairs with passing asserts"
    - weight: 12
      description: "Half adder built structurally"
      preemerging: "There is no half adder"
      beginning: "The half adder compiles but gives a wrong carry or sum for one input"
      progressing: "The half adder works but is built behaviorally or tested for fewer than four inputs"
      proficient: "The half adder wires an xor and an and gate with port maps, produces the right sum and carry for all four inputs, and is tested"
    - weight: 17
      description: "Full adder from two half adders and an or gate"
      preemerging: "There is no full adder"
      beginning: "The full adder is built from gates and not from the half adders, or has several wrong outputs"
      progressing: "The full adder is correct for most combinations, but one combination (for example, 1, 1, 1) is wrong"
      proficient: "The full adder instantiates two half adders and an or gate as the schematic shows, and gives the correct sum and carryOut for all eight a, b, carryIn combinations"
    - weight: 10
      description: "Testbench with assert statements for the full adder"
      preemerging: "There is no testbench for the full adder"
      beginning: "The testbench has stimulus but no asserts, so passing is not checked"
      progressing: "The testbench covers most combinations or asserts only the sum"
      proficient: "The testbench drives all eight input combinations, waits for propagation delay, and asserts the sum and carryOut for each"
    - weight: 10
      description: "Compiling, running, and reading the waveform"
      preemerging: "No simulation evidence is included"
      beginning: "Only some of the steps or a waveform without explanation is given"
      progressing: "The steps are shown but the waveform is missing or unexplained"
      proficient: "The readme shows the ghdl -a, -e, and -r steps you ran, and a waveform screenshot or description from gtkwave that matches the expected timing"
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
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Each entity has a comment saying what it computes, the readme shows the ghdl commands and a waveform, and it answers the bolded questions in the lab; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: a .vhd file and a testbench file for each gate, the half adder, and the full adder, and the readme"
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
      proficient: "Each component and its testbench are in separate files, built in order from the gates up to the full adder, and the readme follows the same order"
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
    - rlink: https://www.tutorialspoint.com/vlsi_design/vlsi_design_vhdl_introduction.htm
      rtitle: VHDL Tutorial
    - rlink: ../Activities/ALU
      rtitle: ALU Activity

tags:
  - alu
  - vhdl

---

## What to Do

Plan on one to two hours, mostly for installing and learning the workflow. You use [`ghdl`](http://ghdl.free.fr/download.html) to compile and simulate VHDL, which describes circuit wiring in text, and `gtkwave` to show the waveform file the simulation produces. If you have trouble installing them, use the [online editor](#online-vhdl-editor) at the bottom of this page, or run this in your browser:

<iframe title="VHDL Example" height="500px" width="100%" src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS274%2Fgh-pages%2Ffiles%2Freplit%2FVHDLExample.zip&title=VHDL%20Example" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

### Installing the Tools

**Windows**

1. Download the latest GHDL release for Windows from the [GHDL releases page](https://github.com/ghdl/ghdl/releases). Look for a `.zip` or installer ending in `mingw64` or `ucrt64` under "Assets".
2. Extract or install it, and add the `bin` folder (the one with `ghdl.exe`) to your system `PATH`. Search the Start menu for "Edit the system environment variables", click "Environment Variables...", and append the folder to `Path`.
3. Download and install GTKWave from the [GTKWave SourceForge page](https://sourceforge.net/projects/gtkwave/), and add its `bin` folder to your `PATH` as well.
4. Alternatively, if you use [MSYS2](https://www.msys2.org/), install both from an MSYS2 terminal with `pacman -S mingw-w64-x86_64-ghdl-llvm mingw-w64-x86_64-gtkwave`.

**macOS**

1. Install [homebrew](https://brew.sh/) if you do not have it.
2. Run `brew install ghdl` in a Terminal window.
3. Run `brew install --cask gtkwave`. (`brew install --cask ghdl gtkwave` also works.)
4. On Apple Silicon Macs, the first time you open GTKWave, macOS may warn that the app is from an unidentified developer. Right-click (or Control-click) the app in your Applications folder and choose "Open". You only need to do this once.

**Linux**

1. Run `sudo apt-get install ghdl gtkwave` (Debian and Ubuntu; use your distribution's package manager otherwise).

**Verify.** In a fresh terminal window, run:

```
ghdl --version
gtkwave --version
```

If both print a version number, you are ready. If you get "command not found", the tool is not on your `PATH` yet. Revisit the steps above, and on Windows open a *new* command prompt after you edit the `PATH`.

### Background: VHDL

A basic circuit looks like this:

<!-- run: id=cs274-lab-adderdesign-1 viz=wave -->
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
    -- This is a comment: set z to a and b with a 2ns delay
    z <= a and b after 2 ns;
end;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-adderdesign-1) <!-- code-viz link -->

This `and` gate has two input pins and one output pin. Its behavior is the formula `a and b` with an optional 2 ns delay to simulate propagation delay.

To test a circuit, write a `testbench` that applies values you choose:

<!-- run: id=cs274-lab-adderdesign-2 viz=wave setup=cs274-lab-adderdesign-1 -->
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
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-adderdesign-2) <!-- code-viz link -->

The testbench has no pins of its own. It creates signals for the pins of the circuit under test (`input` and `output`), imports the `and2` circuit, and starts a process that tests each set of values and asserts the output.

### Using ghdl

Compile each vhdl file, then simulate the testbench:

```
ghdl -a and2.vhd
ghdl -a and2_tb.vhd
ghdl -e and2_tb
ghdl -r and2_tb --vcd=waveform.vcd # on some systems, this command may be: ./and2_tb --vcd=waveform.vcd
```

You will run this same workflow in every VHDL lab. Here is what each command does:

1. `ghdl -a and2.vhd` **analyzes** the file: it checks the syntax and adds the compiled entity to a *work library* (a file such as `work-obj93.cf` appears in your folder). **Order matters.** Analyze a component before any file that uses it: gates first, then the parts built from them, then the testbench last.
2. `ghdl -a and2_tb.vhd` analyzes the testbench the same way. Since `and2` is in the work library, the testbench's `component and2` declaration can be matched to it.
3. `ghdl -e and2_tb` **elaborates** the design: it takes the top-level entity (the testbench) and links everything it needs into a runnable simulation. Pass the **entity name**, with no `.vhd` extension. It must match the `entity and2_tb is` line.
4. `ghdl -r and2_tb --vcd=waveform.vcd` **runs** the simulation. GHDL prints any `report` or failed `assert` messages, and the `--vcd` flag records every signal change, with its time, in `waveform.vcd` (a "Value Change Dump").

Common errors:

- **"cannot find entity" or "unit ... not found":** you analyzed files out of order, or skipped one. Rerun the `ghdl -a` commands, lowest-level component first.
- **Entity name mismatch:** `ghdl -e and2tb` fails if the entity is `and2_tb`. The names must match exactly.
- **On some systems** (the mcode or LLVM backends on Windows, or older Linux installs), `ghdl -e` makes an executable, and you run `./and2_tb --vcd=waveform.vcd` instead of `ghdl -r`.
- **Stale results:** after you edit a `.vhd` file, rerun all three steps (`-a`, `-e`, `-r`). Otherwise you run your old code.

### Reading the Waveform in GTKWave

```
gtkwave waveform.vcd
```

The wave display starts out empty. Everyone is surprised by this once. You choose the signals to show:

1. Open the file with `gtkwave waveform.vcd` (or launch GTKWave and use `File > Open New Tab`).
2. In the upper-left Signal Search Tree (SST), expand the top module. It is named after your testbench, such as `and2_tb`.
3. Click the module name so its signals (`input`, `output`) appear in the list below.
4. Select the signals you want (Ctrl-click or Shift-click for several) and click **Append** or **Insert**. They now appear on the right.
5. Choose `Time > Zoom > Zoom Fit` (or press `Ctrl+Alt+F`) to fit the whole simulation in the window. Then zoom in around an interesting change.
6. Click in the wave pane to drop the **primary marker**. The value of every signal at that exact time shows in the Signals column, and the marker's time shows at the top of the window.

### What You Should See

The `and2` testbench changes the inputs every 30 ns:

| Time range | `a`, `b` (i.e. `input`) | `z` (i.e. `output`) |
|:---|:---:|:---:|
| 0 - 30 ns | `0 0` | `0` |
| 30 - 60 ns | `0 1` (input = "01") | `0` |
| 60 - 90 ns | `1 0` (input = "10") | `0` |
| 90 - 120 ns | `1 1` (input = "11") | `1` (rises at about 92 ns) |

An AND gate outputs 1 only when both inputs are 1, so `z` is a flat 0 until 90 ns. It does not rise at exactly 90 ns, but at 92 ns, because we wrote `z <= a and b after 2 ns;`. **Zoom in around 90 ns and put the marker on the change. Seeing that 2 ns gap between the input change and the output change is the payoff of this exercise.** At the very start you may also see `U` ("uninitialized"), shown in red. That is normal.

Common pitfalls:

- **No waveform file?** You probably left out `--vcd=waveform.vcd`.
- **Waveform unchanged after you edited the code?** GTKWave shows the file as it was when the simulation ran. Rerun `ghdl -a`, `-e` and `-r`, then choose `File > Reload Waveform` (`Shift+Ctrl+R`).
- **One solid block, or nothing?** That is a zoom problem. Use `Time > Zoom > Zoom Fit` first. Signals also do not appear until you Append them from the SST panel.

### A Half Adder, Wired from Gates

VHDL lets you import components and wire them directly, instead of writing complex boolean formulas. If you have the `and` gate above and a similar `xor` gate, you can combine them with a **structural** definition to make a half adder:

```vhdl
library IEEE;
use IEEE.std_logic_1164.all;

entity half_adder is
	port (
		a: in std_logic;
		b: in std_logic;
		sum: out std_logic;
		carry: out std_logic
	);
end half_adder;
  
architecture structural of half_adder is	

  component xor2
	  port(a,b : in std_logic;
	       z   : out std_logic);
  end component;
  
  component and2
	  port(a,b : in std_logic;
	  z   : out std_logic);
  end component;
  
begin
	X1 : xor2 port map(a => a, b => b, z => sum);
	A1 : and2 port map(a => a, b => b, z => carry);
end structural;
```

Here is a testbench for it:

```vhdl
library ieee;
use ieee.std_logic_1164.all;

entity tb is
end tb;

architecture behavior of tb is
    component half_adder is
	port (
		a: in std_logic;
		b: in std_logic;
		sum: out std_logic;
		carry: out std_logic
	);  
    end component;
    
	signal input  : std_logic_vector(1 downto 0);
	signal output : std_logic_vector(1 downto 0);

begin
    test1: half_adder port map (
        a => input(0),
        b => input(1),
      	sum => output(0),
      	carry => output(1)
    );

    tb_proc: process
    begin
        input <= "00"; wait for 30 ns; assert output = "00" report "0&0 failed";
        input <= "01"; wait for 30 ns; assert output = "01" report "0&1 failed";
        input <= "10"; wait for 30 ns; assert output = "01" report "1&0 failed";
        input <= "11"; wait for 30 ns; assert output = "10" report "1&1 failed";    
        report "Testbench finished";
        wait;
    end process;
end;
```

### Wiring Components Together: a Full Adder

A signal, like the ones in your testbench, can be an internal wire in a component. Port map the output of one component to a signal, then port map that signal to the input of the next. For example, to connect the output of one xor gate to the input of another, add a signal:

```vhdl
signal x : std_logic;
```

and use it in the port maps:

```vhdl
X1 : xor2 port map(a => a1, b => b1, z => x);
X2 : xor2 port map(a => x, b => b2, z => z);
```

`x` is the output of `X1` and an input of `X2`, which connects the two gates.

To test the full adder, reuse the `and2` testbench. You now have three inputs (a, b and carry in), so the input signal becomes 3 bits:

```vhdl
signal input  : std_logic_vector(2 downto 0);
```

Set it to `"000"` instead of `"00"`, and so on. You also have two outputs, the sum and the carry out.

### The Steps

1. Create and test a 2-bit and gate.
2. Create and test a 2-bit xor gate.
3. Create and test a 2-bit or gate.
4. Create and test a full adder that accepts `a`, `b` and `carryIn`, and outputs `sum` and `carryOut`, using the half adder above. Two half adders in your full adder mean far fewer components in the synthesized circuit than building it from and, or and xor gates. It is like reusing a function in software. Add other gates, such as an or gate, if you need them.

Here is the schematic you are building:

![Full Adder Schematic from Two Half Adders](https://media.geeksforgeeks.org/wp-content/uploads/20240228175355/Untitled-Diagram---2024-02-28T175346210.webp)

### Online VHDL Editor

The [EDA Playground](https://edaplayground.com/) is an online VHDL editor and compiler. On its left menu, choose VHDL as the `Testbench and Design`, and type the name of your testbench in the `Top entity` box. Under `Tools & Simulators`, choose `GHDL`, and press `Run`. You can also select the `EPWave` tool for a waveform like gtkwave's.

Here is an example: a 3-input and gate that wires two 2-input and gates together.

<!-- run: id=cs274-lab-adderdesign-3 viz=wave -->
```vhdl
library ieee;
use ieee.std_logic_1164.all;

entity and3 is
    port (
        a  : in  std_logic;
        b  : in  std_logic;
        c  : in std_logic;
        z : out std_logic);
end and3;

architecture structural of and3 is

  component and2
	  port(a,b : in std_logic;
	  z   : out std_logic);
  end component;
  
  signal sig : std_logic;
begin

	A1 : and2 port map(a => a, b => b, z => sig);
	A2 : and2 port map(a => c, b => sig, z => z);
    
end;

-- This section could go into its own file instead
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
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-adderdesign-3) <!-- code-viz link -->

And its testbench:

<!-- run: id=cs274-lab-adderdesign-4 viz=wave setup=cs274-lab-adderdesign-3 -->
```vhdl
library ieee;
use ieee.std_logic_1164.all;

entity and3_tb is
end and3_tb;

architecture behavior of and3_tb is
    component and3 is
    port (
        a  : in  std_logic;
        b  : in  std_logic;
        c  : in std_logic;
        z : out std_logic);    
    end component;
    
    signal input  : std_logic_vector(2 downto 0);
    signal output : std_logic;
begin
    test1: and3 port map (
        a => input(0),
        b => input(1),
        c => input(2),
        z => output
    );

    tb_proc: process
    begin
        input <= "000"; wait for 30 ns; assert output = '0' report "0&0&0 failed";
        input <= "001"; wait for 30 ns; assert output = '0' report "0&0&1 failed";
        input <= "010"; wait for 30 ns; assert output = '0' report "0&1&0 failed";
        input <= "011"; wait for 30 ns; assert output = '0' report "0&1&1 failed";
        input <= "100"; wait for 30 ns; assert output = '0' report "0&0&1 failed";
        input <= "101"; wait for 30 ns; assert output = '0' report "1&0&1 failed";
        input <= "110"; wait for 30 ns; assert output = '0' report "0&1&1 failed";
        input <= "111"; wait for 30 ns; assert output = '1' report "1&1&1 failed";
        report "Testbench finished";
        wait;
    end process;
end;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-adderdesign-4) <!-- code-viz link -->

### Quick checks with GHDL

Save [and2_smoke.vhd]({{ site.baseurl }}/files/vhdl/and2_smoke.vhd) beside `and2.vhd`. Each quick check tries two cases. You still need your own testbench for the remaining inputs.

If you have Docker, open a terminal in that folder and run this command in Bash or PowerShell. Docker mounts your files read-only. GHDL writes its work library inside the container.

```sh
docker run --rm -v "${PWD}:/src:ro" -w /tmp ghdl/ghdl:6.1.0-mcode-ubuntu-24.04 sh -c 'ghdl -a --std=08 /src/and2.vhd /src/and2_smoke.vhd && ghdl -e --std=08 and2_smoke && ghdl -r --std=08 and2_smoke --assert-level=error'
```

Look for `and2 smoke test passed`. If an assertion fails, compare the reported inputs and expected output with your waveform at that time.

For the [full adder check]({{ site.baseurl }}/files/vhdl/adder_smoke.vhd), replace `/src/and2.vhd` with your design files in order (gates, half adder, full adder), each starting with `/src/`. Replace all three occurrences of `and2_smoke` with `adder_smoke`. The check assumes you named your entity `full_adder`. If you chose another name, change `work.full_adder` in the check to match.

## What to Turn In

Upload one zip file to Canvas with:

- a `.vhd` file and a testbench file for each gate, the half adder and the full adder
- a readme (text, PDF or Markdown) with your `ghdl` commands, a waveform, and answers to the bolded questions in the lab

Name the files clearly and use one convention throughout. Leave out ghdl work libraries (`work-obj93.cf`), compiled executables, `.vcd` waveform dumps, editor or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Each testbench prints "Testbench finished" and no failed assertions.
- The full adder passes all eight input combinations.
- Your full adder instantiates the half adder twice.
- Your readme shows the commands in order and a waveform with the 2 ns delay visible.
