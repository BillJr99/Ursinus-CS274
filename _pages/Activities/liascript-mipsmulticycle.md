<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsmulticycle.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The MIPS Multi Cycle Design

The single cycle design makes every instruction wait for the slowest one. Today we break each instruction into short steps, one per clock cycle, and let each instruction use only the steps it needs.

**By the end of today you can:**

- Say why one ALU is enough in a multicycle datapath
- Describe the control unit as a finite state machine over the instruction steps
- Count the cycles each instruction takes
- Compute the average cycles per instruction (CPI) for a program

<details><summary>Speaker notes</summary>

Keep the single cycle datapath from last time open next to this one. Most of today is spotting what was merged, what was added, and why.

</details>

## A Multicycle Datapath

![An abstract block diagram for a multi cycle MIPS architecture](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/multicycle-abstract.svg)

**Discuss:** Notice the inputs to the ALU: there are several of them. What are they, and how can we choose between them?

**Do:** List each ALU input and the control signal that would select it.

<details><summary>Speaker notes</summary>

Have teams compare the number of ALU inputs here with the single cycle datapath. We are reusing hardware, so something has to pick the input.

</details>

## One ALU

![Consolidating the ALUs from the Single Cycle Datapath, since a single ALU can be used during each instruction step for a different purpose](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/multicycle-alu.svg)

**Discuss:** Why does the multicycle approach use only a single ALU? Why was this impossible with the single cycle design?

**Discuss:** How does an add instruction execute through this datapath? Hint: it requires multiple steps through the datapath now!

**Do:** Write the steps of `add` in order, and mark what the ALU does in each.

<details><summary>Speaker notes</summary>

Count how many things the single cycle datapath did with its ALU and adders in one cycle. Then ask what changes when the cycle is split.

</details>

## Control as a State Machine

![Block Diagram of a Finite State Machine](https://www.ece.lsu.edu/alex/EE3755/fall09/control_files/image006.gif)

| Fetch | Decode | ALU | Memory Access | Writeback |
|---|---|---|---|---|
| IR = Mem[PC] | A = Reg[rs] | lw/sw: ALUOut = A+immediate (IR[15:0]) | lw: MDR = Mem[ALUOut] | lw/sw: Reg[rt] = MDR |
| ALUOut = PC + 4 | B = Reg[rt] | R type: ALUOut = func | sw: Mem[ALUOut] = B | R-type: Reg[rd] = ALUOut |
| PC += 4 | ALUOut = immediate (IR[15:0]) << 2, sign extended to 32 bits | beq: ALUOut = A - B; if zero, PC = ALUOut | R-type: skip to writeback | |
| | | j: PC = jump target | | |

![Modifying the Control Unit to Output Specialized Control Signals at Each Instruction Stage](https://www.cise.ufl.edu/~mssz/CompOrg/Fig4.22-MIPS-FSC-Composite.gif)

**Discuss:** Describe the functionality of each control signal in this datapath, for each instruction cycle stage.

**Discuss:** How does the conditional and boolean logic of the multi-cycle control unit differ from that of the single cycle control? In other words, what additional input(s) are needed to the control unit to determine the output control bits, beyond merely the opcode and function code?

**Do:** Pick one instruction and follow its path through the state machine, naming the control signals that are on in each state.

<details><summary>Speaker notes</summary>

Start from the table. Each column is one state, and each row is something that happens in it. Then match the states to the circles on the flowchart.

</details>

## The Full Datapath

![The MIPS Multi Cycle Datapath](https://i.imgur.com/mWXHWpT.png)

**Do:** Trace an `add`, `beq`, and `j` instruction through this datapath.

**Do:** Add an instruction to the datapath and control finite state machine flowchart to support `blez`: branch if less than or equal to 0.

<details><summary>Speaker notes</summary>

Use a different color for each cycle as you trace. For `blez`, decide first which existing state it can share with `beq`.

</details>

## Cycles Per Instruction

| Opcode | Instruction Fetch | Register Read | ALU | Memory | Register Writeback | Total Time (ps) |
|---|---|---|---|---|---|---|
| R | 200 | 50 | 100 | 0 | 50 | 400 |
| lw | 200 | 50 | 100 | 200 | 50 | 600 |
| sw | 200 | 50 | 100 | 200 | 0 | 550 |
| beq | 200 | 50 | 100 | 0 | 0 | 350 |
| j | 200 | 0 | 0 | 0 | 0 | 200 |

**Discuss:** How many cycles are required for each instruction above? Hint: use the control unit finite state machine and count the length of each path.

**Discuss:** Suppose a program has 25% loads, 10% stores, 52% ALU instructions, 11% branches, and 2% jumps. What is the average number of cycles per instruction?

**Discuss:** The average cycles per instruction for the single cycle datapath is always 1. The multicycle design is not always faster, but its win is hardware reuse: one ALU instead of several. Why does that matter? Hint: consider the timing length of each cycle for single cycle and for multi cycle.

**Do:** Write the average CPI as a sum of (frequency × cycles), and compute it.

<details><summary>Speaker notes</summary>

Do the cycle counts as a class before the CPI sum. For the improvement question, ask each team to say what the clock period is in each design.

</details>

## Recap

Try to reproduce each row from memory before you look.

| Formula / Rule | Micro-example |
|---|---|
| Each instruction is broken into steps (fetch, decode, ALU, memory, writeback), one short clock cycle per step. | The clock only needs to fit the slowest *step* (e.g. 200 ps), not the slowest instruction |
| Different instructions take different numbers of cycles. | lw = 5, sw = 4, R type = 4, beq = 3, j = 3 |
| Average CPI = sum over instruction types of (frequency × cycles). | 25% × 5 + 10% × 4 + 52% × 4 + 11% × 3 + 2% × 3 = 1.25 + 0.40 + 2.08 + 0.33 + 0.06 = 4.12 |
| Execution time = instruction count × CPI × clock period. | 100 × 4.12 × 200 ps = 82,400 ps (vs. 100 × 1 × 600 ps = 60,000 ps single cycle). Multicycle is slower on this mix; its win is hardware reuse, not time. |
| Hardware is *reused* across cycles: one ALU serves PC + 4, address arithmetic, comparisons, and branch targets. | Cycle 1: ALU computes PC + 4; cycle 3: the same ALU adds base + offset for `lw` |
| Intermediate results must be latched in new registers between cycles. | IR (instruction), A and B (register reads), ALUOut, MDR (memory data) |
| Control becomes a finite state machine: the control outputs depend on the opcode *and* the current step. | State 0 (fetch) always reads memory; a later state asserts RegWrite only for lw/R types |

| Instruction | Fetch | Decode | ALU | Memory | Writeback | Total cycles |
|---|---|---|---|---|---|---|
| lw | 1 | 1 | 1 | 1 | 1 | 5 |
| sw | 1 | 1 | 1 | 1 | - | 4 |
| R type | 1 | 1 | 1 | - | 1 | 4 |
| beq | 1 | 1 | 1 | - | - | 3 |
| j | 1 | 1 | 1 | - | - | 3 |

| Term | One-line definition |
|---|---|
| Multicycle design | A datapath where each instruction takes several short clock cycles, one per step. |
| CPI | Cycles per instruction; a weighted average over the instruction mix in multicycle designs. |
| Finite state machine (FSM) | A controller that moves through states cycle by cycle, emitting different control signals in each. |
| Instruction register (IR) | Latches the fetched instruction so its fields remain available in later cycles. |
| MDR | Memory data register: latches data read from memory for use in the writeback cycle. |
| ALUOut | A register holding the ALU's result between cycles (e.g. a load's effective address). |
| A and B registers | Latches holding the values read from rs and rt during the decode cycle. |
| State | One step of the control FSM; the current state plus the opcode determines the next state. |

**Do:** Cover the right column of the first table and fill it in from memory.

<details><summary>Speaker notes</summary>

Next we overlap the steps of different instructions, which is pipelining. Keep the cycle counts handy.

</details>
