<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipssinglecycle.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The MIPS Single Cycle Design

We have a MIPS instruction set and we have logic circuits. Now we connect them: one datapath that runs a whole instruction in a single clock cycle, and a control unit that steers it.

**By the end of today you can:**

- Name the five steps of the datapath and the hardware in each
- Say what each control signal does, and set them for `add`, `lw`, `sw` and `beq`
- Compute branch and jump encodings, and trace them through the datapath
- Explain why a single cycle design wastes time

<details><summary>Speaker notes</summary>

Today builds on the ALU and the MIPS labs. Have your ALU design from lab nearby, and a pencil: we will add parts to the diagrams as we go.

</details>

## The Abstract Datapath

![The abstract MIPS Single Cycle Datapath](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/mips-abs.svg)

**Discuss:** There are five basic steps in this abstract datapath. In your own words, describe each one.

**Discuss:** Notice that the new Program Counter takes in two inputs: `PC+4` and the result of adding an immediate constant to `PC+4`. What do each of these choices represent, and what logic circuit will enable us to choose between them?

**Do:** Add that logic circuit to the diagram.

<details><summary>Speaker notes</summary>

Start with the five steps in words before anyone touches the diagram. The word to listen for in the second question is "choose": a circuit that chooses is something we built in the logic labs.

</details>

## More Multiplexors

**Discuss:** Where else do you see data lines merge together in this way? What choice is being made for each?

**Discuss:** The register unit accepts three registers (`rs`, `rt`, and `rd`). However, sometimes `rd` is the write register (for R type instructions), and sometimes `rt` is the write register (for I type instructions). How can we select the correct register?

**Do:** Add the multiplexors, and label each with the choice it makes.

<details><summary>Speaker notes</summary>

Walk the room and look for merging lines. The register question is easier if teams write one R type and one I type instruction next to the diagram and ask which field names the destination.

</details>

## Control Signals

![Control Signals for the MIPS Single Cycle Components](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/mips-basic.svg)

![Description of the Control Signals](https://i.imgur.com/VFBxSlq.png)

**Discuss:** In your own words, describe the function of each control line.

**Do:** Name an instruction that would cause each possible control value, and say what that value would be.

<details><summary>Speaker notes</summary>

Split the control lines among the teams, and have each team teach theirs to the room. Keep the second picture open: it is the reference for what each line means.

</details>

## From Opcode to ALU Control

![Single Cycle Datapath with Control Signals](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/mips-all.svg)

| Opcode | Function Code (R Type) | ALU Action | ALU bInvert | ALU select operation |
|---|---|---|---|---|
| lw | | add | 0 | 10 |
| sw | | add | 0 | 10 |
| beq | | subtract | 1 | 10 |
| R (add) | 100000 | add | 0 | 10 |
| R (sub) | 100010 | subtract | 1 | 10 |
| R (and) | 100100 | and | 0 | 00 |
| R (or) | 100101 | or | 0 | 01 |
| R (slt) | 101010 | slt | 1 | 11 |

**Do:** Sketch a logic circuit that accepts the opcode and function code, and outputs the appropriate control lines.

<details><summary>Speaker notes</summary>

Notice which rows ignore the function code. Those rows are why the control unit needs the opcode first and the function code only for R type instructions.

</details>

## Setting the Control Signals

| Opcode | RegDst | ALUSrc | MemToReg | RegWrite | MemRead | MemWrite | Branch | ALUOp |
|---|---|---|---|---|---|---|---|---|
| R | 1 | 0 | 0 | 1 | 0 | 0 | 0 | See Function Code Table |
| lw | 0 | 1 | 1 | 1 | 1 | 0 | 0 | Add |
| sw | X | 1 | X | 0 | 0 | 1 | 0 | Add |
| beq | X | 0 | X | 0 | 0 | 0 | 1 | Subtract |

![The complete Single Cycle MIPS Datapath and Control with support for lw, sw, add, sub, and, or, slt, beq, and j instructions](https://i.stack.imgur.com/Lo6zT.png)

**Discuss:** What is the purpose of the sign extend, shift left, and top right adder on this datapath?

**Do:** Trace the execution of the following instructions through the datapath, including their control values: `add`, `lw`, and `beq`.

<details><summary>Speaker notes</summary>

Trace one instruction as a whole class first, then let teams do the other two. An X means the value does not matter for that instruction.

</details>

## Branches in Hardware

**Discuss:** What ALU operation occurs on a branch instruction, and what status output line is used?

**Discuss:** What happens to the PC if a `beq` instruction is specified but the ALU result is not 0?

**Do:** Write an `if` statement that outputs one of the control signals above. Then, write a boolean logic formula (and draw the circuit) using the opcode and, if needed, the function code bits as inputs.

<details><summary>Speaker notes</summary>

Keep the full datapath picture on the previous slide in view. For the formula, have each team pick a different control signal so we can compare circuits.

</details>

## Adding a Jump

![The MIPS Single Cycle Datapath with Jump Support](https://i.stack.imgur.com/vCvw1.png)

**Discuss:** In your own words, describe what components have been added to this datapath.

**Do:** Trace the execution of a jump instruction.

**Do:** Add an instruction to the datapath to support `blez`: branch if less than or equal to 0.

<details><summary>Speaker notes</summary>

Compare this picture with the one before it and name every new line. For `blez`, ask first what the ALU has to do, then what the control unit has to say.

</details>

## Branch Arithmetic

Let's connect the branch and jump arithmetic to the hardware you just studied. On the single cycle datapath, three pieces of hardware team up on every `beq`:

- The **sign extend** unit stretches the 16-bit immediate into a 32-bit signed value.
- The **shift-left-2** unit multiplies that word offset by 4, turning it back into a byte offset.
- The **dedicated adder** at the top right adds the byte offset to PC + 4 to form the branch target. At the same time, the main ALU subtracts the two registers and raises its `Zero` output if they are equal. The `PCSrc` multiplexor picks the branch target only when `Branch AND Zero` is true.

So the assembler must store the offset as `immediate = (target - (PC + 4)) / 4`, in 16-bit two's complement. The hardware then undoes the "/ 4" with shift-left-2 and undoes the "- (PC + 4)" with the adder.

**Worked example (forward branch):** a `beq` at address `0x00400040` targets `0x00400060`.

1. PC + 4 = `0x00400044`. (The PC+4 adder at the top left computes this during the same cycle.)
2. byte offset = `0x00400060` - `0x00400044` = `0x1C` = 28 bytes.
3. word offset = 28 / 4 = 7 words, so the immediate is `0x0007`.
4. In hardware: sign extend turns `0x0007` into `0x00000007`; shift-left-2 makes `0x0000001C`; the branch adder computes `0x00400044` + `0x1C` = `0x00400060`. We recovered the target!

**Do:** Follow each step on the datapath picture.

<details><summary>Speaker notes</summary>

Point at each unit as its step comes up. The point is that the assembler and the hardware undo each other.

</details>

## Backward Branches

The same `beq` at `0x00400040` instead targets `0x00400028`.

1. byte offset = `0x00400028` - `0x00400044` = `-0x1C` = -28 bytes.
2. word offset = -28 / 4 = -7 words.
3. -7 in 16-bit two's complement: 7 = `0000000000000111`; invert: `1111111111111000`; add 1: `1111111111111001` = `0xFFF9`.
4. Sign extension is what makes this work in hardware: `0xFFF9` becomes `0xFFFFFFF9` (still -7), and shifting left by 2 gives `0xFFFFFFE4` (-28), so the adder *subtracts* 28 from PC + 4.

**Do:** Follow each step on the datapath picture, as you did for the forward branch.

<details><summary>Speaker notes</summary>

Have teams predict the target before we reveal it. Tie the two's complement steps back to the number systems lab.

</details>

## Jumps

A `j` at `0x00400044` targets `0x00400010`. On the jump-augmented datapath, the 26-bit field is shifted left 2 and concatenated with the top 4 bits of PC + 4. No adder is needed at all.

1. field = target / 4 = `0x00400010` / 4 = `0x00100004`.
2. machine word = (2 << 26) + `0x00100004` = `0x08000000` + `0x00100004` = `0x08100004`.
3. In hardware: shift-left-2 of the field restores `0x00400010`'s low 28 bits; bits [31:28] come from PC + 4 = `0x00400048`, which are `0000`. A second multiplexor (controlled by the `Jump` signal) selects this address into the PC.

**Do:** Write the 32-bit binary for the machine word `0x08100004`, and mark the opcode and the 26-bit field.

<details><summary>Speaker notes</summary>

The opcode for `j` is 2. Check that every team marks six bits of opcode and twenty-six bits of field.

</details>

## Practice: Branches

**Problem 1 (forward branch):** a `beq` at `0x00400008` targets `0x00400020`. What immediate does the assembler store?

<details><summary>Solution</summary>

1. PC + 4 = `0x0040000C`.
2. byte offset = `0x00400020` - `0x0040000C` = `0x14` = 20 bytes.
3. word offset = 20 / 4 = 5; immediate = `0x0005`.

</details>

**Problem 2 (backward branch):** a `bne` at `0x00400030` targets a loop at `0x00400014`. What immediate is stored?

<details><summary>Solution</summary>

1. PC + 4 = `0x00400034`.
2. byte offset = `0x00400014` - `0x00400034` = `-0x20` = -32 bytes.
3. word offset = -32 / 4 = -8.
4. -8 in 16 bits: 8 = `0000000000001000`; invert: `1111111111110111`; add 1: `1111111111111000` = `0xFFF8`.

</details>

**Problem 3 (decode an offset):** a branch at `0x00400024` carries immediate `0xFFFD`. What is the target if the branch is taken?

<details><summary>Solution</summary>

1. `0xFFFD` sign-extends to -3 words = -12 bytes.
2. PC + 4 = `0x00400028`.
3. target = `0x00400028` - 12 = `0x00400028` - `0xC` = `0x0040001C`.

</details>

**Do:** Solve each problem on paper before you open its solution.

<details><summary>Speaker notes</summary>

Circulate and check the first step of each problem: PC + 4, not PC.

</details>

## Practice: Jumps and the Datapath

**Problem 4 (jump encode):** encode `j 0x00400100`.

<details><summary>Solution</summary>

1. field = `0x00400100` / 4 = `0x00100040`.
2. word = `0x08000000` + `0x00100040` = `0x08100040`.

</details>

**Problem 5 (datapath tie-in):** during the single cycle in which `beq $t0, $t1, L` executes, what is the main ALU doing, what is the branch adder doing, and what decides which value enters the PC?

<details><summary>Solution</summary>

1. The main ALU subtracts `$t1` from `$t0` (ALUOp = subtract) and asserts `Zero` if the result is 0.
2. Simultaneously, the branch adder computes PC + 4 + (sign-extended immediate << 2). The target is ready whether or not we need it.
3. The `PCSrc` multiplexor selects the branch adder's output when `Branch AND Zero` = 1; otherwise it selects PC + 4. Nothing stalls: both candidate next-PC values were computed in parallel within the one cycle.

</details>

**Discuss:** Why can the branch target adder run in parallel with the ALU's register comparison, rather than waiting for it?

**Discuss:** The jump needs no adder at all. What does that suggest about the relative cycle-time cost of `j` versus `beq` on this datapath?

<details><summary>Speaker notes</summary>

Let teams argue the two Discuss questions before the timing slide, which gives the numbers.

</details>

## Timing Limitations

| Opcode | Instruction Fetch | Register Read | ALU | Memory | Register Writeback | Total Time (ps) |
|---|---|---|---|---|---|---|
| R | 200 | 50 | 100 | 0 | 50 | 400 |
| lw | 200 | 50 | 100 | 200 | 50 | 600 |
| sw | 200 | 50 | 100 | 200 | 0 | 550 |
| beq | 200 | 50 | 100 | 0 | 0 | 350 |
| j | 200 | 0 | 0 | 0 | 0 | 200 |

**Discuss:** Suppose you have a program with 20% load instructions, 20% store instructions, 50% R type instructions, 5% branch instructions, and 5% jump instructions. How long would this program take on a single cycle model in which every instruction takes the same amount of time (the length of the longest instruction)?

**Discuss:** How much faster would this program execute if the instructions could "finish early" and use the timings given above?

**Do:** Compute both times for 100 instructions, and show your arithmetic.

<details><summary>Speaker notes</summary>

Ask what "the length of the longest instruction" sets: it sets the clock for everyone. That idea leads straight into the multicycle design in the next deck.

</details>

## Recap

Try to reproduce each row from memory before you look.

| Formula / Rule | Micro-example |
|---|---|
| Every instruction completes in exactly one clock cycle, so CPI = 1. | 1,000,000 instructions take 1,000,000 cycles |
| The clock period must fit the *slowest* instruction (the critical path). | If `lw` takes 600 ps, the clock is 600 ps, even for a 200 ps `j` |
| Execution time = instruction count × CPI × clock period. | 100 instructions × 1 × 600 ps = 60,000 ps |
| Next PC = PC + 4, or PC + 4 + (sign-ext(imm) << 2) on a taken branch, or {PC+4[31:28], field, 00} on a jump. | immediate `0xFFF9` = -7 words moves the PC back 28 bytes |
| Wherever two data lines merge, a multiplexor plus a control signal chooses between them. | `RegDst` picks rd (R type) vs. rt (I type) as the write register |

| Signal | What a 1 means | R | lw | sw | beq |
|---|---|---|---|---|---|
| RegDst | Write register comes from rd (0 = from rt) | 1 | 0 | X | X |
| ALUSrc | ALU's second input is the sign-extended immediate (0 = register rt) | 0 | 1 | 1 | 0 |
| MemToReg | Value written to the register file comes from memory (0 = from the ALU) | 0 | 1 | X | X |
| RegWrite | A register is written this cycle | 1 | 1 | 0 | 0 |
| MemRead | Data memory is read | 0 | 1 | 0 | 0 |
| MemWrite | Data memory is written | 0 | 0 | 1 | 0 |
| Branch | Taken branch target may enter the PC (ANDed with the ALU's Zero output) | 0 | 0 | 0 | 1 |
| ALUOp | Which ALU operation family (R types defer to the funct field) | funct | add | add | sub |

| Term | One-line definition |
|---|---|
| Datapath | The chain of hardware (PC, memories, register file, ALU, adders, muxes) that data flows through to execute an instruction. |
| Control unit | Combinational logic that reads the opcode (and funct) and sets every control signal. |
| Multiplexor (mux) | A hardware chooser: a select signal picks which of several inputs passes through. |
| Register file | The block holding all 32 registers, with two read ports and one write port. |
| Sign extend | Stretches a 16-bit immediate to 32 bits by copying its top bit. |
| Zero output | ALU status line that is 1 when the result is 0; used to decide `beq`. |
| Critical path | The longest delay through the datapath; it sets the clock period. |
| CPI | Cycles per instruction; exactly 1 in the single cycle design, at the cost of a slow clock. |
| Don't care (X) | A control value that has no effect this instruction, so either 0 or 1 works. |

**Do:** Cover the right column of the first table and fill it in from memory.

<details><summary>Speaker notes</summary>

Collect the questions that are still open on the way out. A few meetings later we remove the single cycle's biggest cost, the slowest-instruction clock, with a multicycle design.

</details>
