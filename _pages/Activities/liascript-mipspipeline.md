<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipspipeline.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Pipelining

While one instruction is in the ALU, the instruction fetch hardware sits idle. Pipelining puts it to work on the next instruction, like an assembly line.

**By the end of today you can:**

- Name the five pipeline stages and the hardware in each
- Explain why a pipeline needs registers between the stages
- Say which pipeline register feeds each control line
- Compute branch and jump encodings, and say what a pipelined branch costs

<details><summary>Speaker notes</summary>

We start from the single cycle datapath you know. Have its diagram open: most of today is redrawing it with a few new parts.

</details>

## Five Stages

![A timeline of four instructions overlapping in a five-stage pipeline: fetch, decode, execute, memory, and write back](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/pipeline-timeline.svg)

![The complete Single Cycle MIPS Datapath and Control with support for lw, sw, add, sub, and, or, slt, beq, and j instructions](https://i.stack.imgur.com/Lo6zT.png)

**Discuss:** What five execution stages do you see in the MIPS datapath? Which components and control lines belong to each?

**Discuss:** What is happening with most of the rest of the datapath while each stage is executing?

**Do:** Draw four vertical lines on the datapath to mark the five stages, and label each.

<details><summary>Speaker notes</summary>

Let teams draw their own stage boundaries first, then compare them with the timeline picture. The second question is the whole motivation for the lesson.

</details>

## Backwards Lines

![Pipelined Datapath and Control Stages](https://i.stack.imgur.com/4YGm9.png)

**Discuss:** Notice the backwards lines. Are these feasible in this design? What can we do to enable them?

**Discuss:** These data and control lines can now be associated with one of up to five different instructions. How can we keep them separated, while at the same time ensure we do not lose them as the instruction propagates from stage to stage?

**Do:** Circle every line on the diagram that runs backwards.

<details><summary>Speaker notes</summary>

Ask what the writeback stage is doing while the decode stage reads. Both use the register file, but for different instructions.

</details>

## Pipeline Registers

![Pipelined Datapath and Control with Pipeline Registers](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/pipeline-registers.svg)

![Animation of instructions executing through the pipeline from Patterson and Hennessy Computer Organization and Design](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/pipeline/pipeline-animation.gif)

**Discuss:** What instructions cross stage boundaries during their stage execution? How does this compare to the former "backwards lines" we saw in the datapath?

**Do:** Watch the animation and say what each pipeline register holds in each cycle.

<details><summary>Speaker notes</summary>

Pause the animation at a cycle where all five stages are busy, and ask which instruction is in each stage.

</details>

## Control Lines and the Writeback Stage

![The full pipelined datapath](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/pipeline-registers.svg)

**Discuss:** From which pipeline register should the `RegWrite` and `RegDst` control lines be fed, and why?

**Discuss:** From which pipeline register should the `PCSrc` control line be fed, and why?

**Do:** Redraw those control lines so loads can write back correctly.

<details><summary>Speaker notes</summary>

Ask when the write register number is needed, and which instruction owns it at that moment.

</details>

## Branch Arithmetic in a Pipeline

Branch and jump arithmetic doesn't change when we pipeline, but *when* and *where* it happens does. That timing is exactly why control hazards exist. Recall the recipe: `immediate = (target - (PC + 4)) / 4`, stored as 16-bit two's complement, and the hardware recovers the target as `PC + 4 + (sign-ext(immediate) << 2)`.

In the pipeline, the PC + 4 value that the branch needs is captured in the IF/ID pipeline register when the branch is fetched, and rides along with the instruction into ID/EX. The sign extend happens in ID, the shift-left-2 and target adder do their work in EX, and meanwhile the fetch stage has kept charging ahead, fetching the next instructions at PC + 4 and PC + 8.

**Worked example (backward branch):** a `beq` at `0x00401000` targets a loop header at `0x00400FF0`.

1. PC + 4 = `0x00401004`. This value is latched into IF/ID during the branch's fetch cycle.
2. byte offset = `0x00400FF0` - `0x00401004` = `-0x14` = -20 bytes.
3. word offset = -20 / 4 = -5 words.
4. -5 in 16-bit two's complement: 5 = `0000000000000101`; invert: `1111111111111010`; add 1: `1111111111111011` = `0xFFFB`.
5. Pipeline timing check: by the cycle the branch reaches EX and its adder computes `0x00401004` - 20 = `0x00400FF0`, the instructions at `0x00401004` (now in ID) and `0x00401008` (now in IF) have already entered the pipeline. If the branch is taken, they must be squashed. That is the control hazard you will study next.

**Do:** Check each step of the arithmetic, then find step 5 on the pipeline diagram.

<details><summary>Speaker notes</summary>

Spend the time on step 5. The arithmetic is review, but the timing is new.

</details>

## Jumps in a Pipeline

A `j` at `0x00401008` targets `0x00401040`.

1. field = `0x00401040` / 4 = `0x00100410`.
2. machine word = (2 << 26) + `0x00100410` = `0x08000000` + `0x00100410` = `0x08100410`.
3. Target reconstruction: {(PC+4)[31:28] = `0000`, field, `00`} = `0x00401040`. No adder is needed, so a jump can redirect the PC as early as the decode stage. It only costs us the one instruction already fetched behind it.

**Do:** Check the arithmetic, and say why the jump costs one instruction while the branch cost two.

<details><summary>Speaker notes</summary>

Compare which stage knows the target in each case.

</details>

## Practice: Branches and Jumps

**Problem 1 (forward branch):** a `beq` at `0x00400100` skips ahead to `0x00400110`. What immediate is stored?

<details><summary>Solution</summary>

1. PC + 4 = `0x00400104`.
2. byte offset = `0x00400110` - `0x00400104` = `0xC` = 12 bytes.
3. word offset = 12 / 4 = 3; immediate = `0x0003`.

</details>

**Problem 2 (backward branch):** a `bne` at `0x00400128` loops back to `0x00400118`. What immediate is stored?

<details><summary>Solution</summary>

1. PC + 4 = `0x0040012C`.
2. byte offset = `0x00400118` - `0x0040012C` = `-0x14` = -20 bytes.
3. word offset = -20 / 4 = -5; in 16-bit two's complement, -5 = `0xFFFB`.

</details>

**Problem 3 (decode an offset):** a branch at `0x00400200` carries immediate `0x0008`. What is the taken target?

<details><summary>Solution</summary>

1. immediate = 8 words = 32 bytes = `0x20`.
2. PC + 4 = `0x00400204`.
3. target = `0x00400204` + `0x20` = `0x00400224`.

</details>

**Problem 4 (jump decode):** decode `0x08100415`, assuming the top 4 bits of PC + 4 are `0000`.

<details><summary>Solution</summary>

1. opcode = top 6 bits = `000010` = `j`.
2. field = low 26 bits = `0x0100415`.
3. target = field × 4 = `0x0401054`; with top bits 0000, this is `j 0x00401054`.

</details>

**Do:** Solve each problem on paper before you open its solution.

<details><summary>Speaker notes</summary>

Circulate and check the first step of each problem: PC + 4, not PC.

</details>

## Practice: Pipeline Bookkeeping

**Problem 5 (pipeline PC bookkeeping):** the `beq` from Problem 1 (at `0x00400100`) is in its EX stage. What are the addresses of the instructions currently in ID and IF? If the branch resolves as taken, what happens to them, and what address is fetched next?

<details><summary>Solution</summary>

1. The pipeline fetched sequentially behind the branch: the instruction in ID is from `0x00400104`, and the one in IF is from `0x00400108`.
2. The EX-stage adder computes the target `0x00400104` + 12 = `0x00400110`, and the ALU's Zero output says "taken."
3. The two younger instructions are squashed (turned into bubbles) before they can write anything, and the next fetch comes from `0x00400110`. Two fetch slots were wasted, which is the price of resolving branches in EX.

</details>

**Discuss:** Which pipeline register must carry PC + 4 so that the EX stage can compute the branch target?

**Discuss:** If we moved the comparison and target adder up into the ID stage, how many fetched instructions would a taken branch squash instead of two?

<details><summary>Speaker notes</summary>

Draw the pipeline as a table with one row per instruction before anyone answers. It is much easier to see what is in IF and ID that way.

</details>

## Recap

Try to reproduce each row from memory before you look.

| Stage | Name | What happens | Main hardware |
|---|---|---|---|
| IF | Instruction Fetch | Read the instruction at PC; compute PC + 4 | Instruction memory, PC + 4 adder |
| ID | Instruction Decode | Read rs and rt from the register file; sign-extend the immediate; generate control | Register file (read), control unit, sign extend |
| EX | Execute | ALU operation or address arithmetic; branch target = PC + 4 + (imm << 2) | ALU, shift-left-2, branch adder |
| MEM | Memory | Load or store data; taken-branch decision applied to the PC | Data memory |
| WB | Writeback | Write the ALU result or loaded value back to the register file | Register file (write) |

One new instruction enters each cycle, so five are in flight at once:

```
cycle:        1    2    3    4    5    6    7    8
lw  $s0, ...  IF   ID   EX   MEM  WB
add $t0, ...       IF   ID   EX   MEM  WB
sub $t1, ...            IF   ID   EX   MEM  WB
sw  $t2, ...                 IF   ID   EX   MEM  WB
```

| Formula / Rule | Micro-example |
|---|---|
| Clock period = the slowest *stage* (plus register overhead), not the slowest instruction. | Stages of 200/100/200/200/100 ps → 200 ps clock, vs. 800 ps single cycle |
| Ideal speedup ≈ number of stages, for long instruction streams. | 5 stages → up to 5x throughput |
| Time for n instructions ≈ (n + stages - 1) × clock period. | 4 instructions, 5 stages: 4 + 4 = 8 cycles (see diagram above) |
| Pipelining improves *throughput*; each individual instruction's latency does not shrink. | Each instruction still takes 5 stages, but one finishes every cycle |
| Pipeline registers (IF/ID, ID/EX, EX/MEM, MEM/WB) carry each instruction's data *and* control bits between stages. | The write register number travels all the way to MEM/WB for use in WB |

| Term | One-line definition |
|---|---|
| Pipelining | Overlapping the execution of instructions like an assembly line, one per stage. |
| Pipeline register | A latch between stages (e.g. IF/ID) that holds one instruction's data and control until the next cycle. |
| Throughput | Instructions completed per unit time; the quantity pipelining improves. |
| Latency | Time for one instruction to travel from fetch to writeback; unchanged (or slightly worse) with pipelining. |
| Stage | One of IF, ID, EX, MEM, WB: a slice of the datapath doing one step of every instruction. |
| Bubble | A do-nothing slot inserted into the pipeline, e.g. when squashing a wrongly fetched instruction. |
| Hazard | Anything that prevents the next instruction from starting on schedule (structural, data, or control). |
| In flight | An instruction that has been fetched but has not yet written back; up to five at once here. |

**Do:** Cover the right column of the first table and fill it in from memory.

<details><summary>Speaker notes</summary>

Next time we look at the three kinds of hazard, starting from the control hazard we just saw in the branch example.

</details>
