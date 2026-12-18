<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipspipelinehazards.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Pipelining: Data and Control Hazards

A pipeline only runs at full speed when the next instruction can start on time. Today we find the cases where it cannot, and fix them in hardware.

**By the end of today you can:**

- Name the three types of pipeline hazard
- Say where each one shows up in the MIPS pipeline
- Use forwarding and stalls to fix data hazards
- Compute the average stall cycles per instruction

<details><summary>Speaker notes</summary>

This follows the pipeline deck, so keep the pipelined datapath with its pipeline registers in front of you. Every fix today is a new wire or a new unit on that picture.

</details>

## Three Kinds of Hazard

- **Structural hazards:** not enough hardware to execute each pipeline stage independently
- **Control hazards:** we need to execute an instruction to determine the location or control of the next instruction
- **Data hazards:** an instruction needs to read data being calculated by a prior instruction

**Discuss:** Where, if anywhere, do each of these hazards exist in the MIPS architecture?

**Discuss:** What are some strategies to mitigate each of these hazards?

**Do:** Write one example instruction sequence for each type of hazard.

<details><summary>Speaker notes</summary>

Start with the names. We will spend most of the hour on data and control hazards, so do not let the structural one run long.

</details>

## Control Hazards

![Timeline diagram showing a stall while the branch instruction is resolved in order to determine the next instruction to execute.](https://i.imgur.com/HmQkGry.png)

![Predicting branch not taken, and then bubbling the instruction before it finishes upon determining that the branch should be taken.](https://i.imgur.com/r0YCf45.png)

**Discuss:** Notice that if a branch occurs, we must stall one cycle until the ALU stage so that we can compare the registers and determine if a branch should be taken or not. Here, the branch is taken. If the branch was not taken, what could we have done during that stalled time instead?

**Discuss:** How might we cancel an instruction already in progress? Do we have time to do this before it writes to any registers or memory? If so, how many cycles do we have, and is this enough time to resolve a branch?

**Discuss:** Is it better to predict that a branch is taken or not taken, and why?

**Discuss:** Could the compiler help to avoid these stalls by changing the order of execution? What do you think a "branch delay slot" is?

<details><summary>Speaker notes</summary>

Work through the questions in order, and keep the two timeline pictures side by side. Ask for a vote on the third question before any reasoning.

</details>

## Data Hazards

![Timeline showing a two cycle data hazard on writeback.](https://i.imgur.com/zejkHki.png)

![Forwarding the register value prior to writeback for use in subsequent instructions without a stall.](https://i.imgur.com/IjEdbE9.png)

**Discuss:** Notice the `and` and `or` instructions will receive stale data because the register writeback from the prior instruction hasn't completed by the time they decode. At what point is this data actually available, and how might it be used to override the register decode values?

**Discuss:** What would happen if two consecutive instructions write to the same register, and the next instruction reads that register? Which pipeline stage forward should take priority and why?

**Discuss:** Will this work for a load instruction? Why or why not? Hint: when is that value available, and from what stage can it be forwarded?

**Do:** Modify our strategy to allow forwards from load instructions using a stall cycle.

<details><summary>Speaker notes</summary>

Let teams mark on the first picture the cycle where each value first exists. Then use the second picture to check their wires.

</details>

## Forwarding Detection

![Forwarding Detection](https://i.imgur.com/fQFpbRN.png)

![Forwarding Control](https://i.imgur.com/uk38lxA.png)

![Pipelined Datapath and Control with Forwarding](https://i.imgur.com/8PtYa15.png)

```
if EX/MEM.RegWrite == 1 && EX/MEM.rd == ID/EX.rs && EX/MEM.rd != 0 then ForwardA = 0b10
elif MEM/WB.RegWrite == 1 && MEM/WB.rd == ID/EX.rs && MEM/WB.rd != 0 then ForwardA = 0b01
if EX/MEM.RegWrite == 1 && EX/MEM.rd == ID/EX.rt && EX/MEM.rd != 0 then ForwardB = 0b10
elif MEM/WB.RegWrite == 1 && MEM/WB.rd == ID/EX.rt && MEM/WB.rd != 0 then ForwardB = 0b01
```

**Discuss:** Why is the `else if` critical here to ensure that an `EX/MEM` forwarding hazard doesn't also exist when checking for a `MEM/WB` forwarding hazard?

**Do:** For `add $s0, $t0, $t1` followed by `sub $t2, $s0, $t3`, say which condition fires and what `ForwardA` and `ForwardB` become.

<details><summary>Speaker notes</summary>

Read the pseudocode line by line as a class, translating each comparison into plain words. The register `$0` check is worth a moment: ask why register zero is special.

</details>

## Stalling for Loads

![Example load hazard requiring a stall followed by a forward from the writeback stage](https://i.imgur.com/LFrSwm5.png)

![Pipelined Datapath and Control with Hazard Detection](https://i.imgur.com/416Zt0q.png)

```
if ID/EX.MemRead && (ID/EX.rt == IF/ID.rs || ID/EX.rt == IF/ID.rt) then stall by overriding ID/EX control to 0, PCWrite to 0, and IF/ID to flush
```

**Discuss:** How does this unit work in tandem with the forwarding unit for load data hazards?

**Discuss:** How does this approach ensure we do not skip the currently executing instruction (but instead re-issue it with a no-op feeding into the execute stage)?

**Do:** Draw the pipeline timeline for `lw $t0, 0($s1)` followed by `add $t2, $t0, $t3`, and mark the stall.

<details><summary>Speaker notes</summary>

Keep the first picture up while teams draw. Ask what the stalled instruction is doing while it waits.

</details>

## Pipeline Performance

- 25% load instructions, 10% of which result in hazards
- 50% R-type instructions, 20% of which require forwarding
- 25% branch instructions, 50% of which are taken

**Discuss:** How many penalty cycles result from stalling the pipeline, on average, per instruction?

**Do:** Write each instruction type's contribution as frequency × hazard rate × penalty, and add them up.

<details><summary>Speaker notes</summary>

Decide first which of the three cases cost a cycle with forwarding in place, and what each costs. Then do the sum together.

</details>

## Recap

Try to reproduce each row from memory before you look.

| Hazard | Cause | Micro-example | Mitigations |
|---|---|---|---|
| Structural | Two instructions need the same hardware in the same cycle | One memory for both fetch and data access | Duplicate hardware (separate instruction and data memories) |
| Data | An instruction reads a register a prior in-flight instruction hasn't written yet | `add $s0, ...` immediately followed by `and $t0, $s0, ...` | Forwarding from EX/MEM or MEM/WB; a one-cycle stall for load-use |
| Control | The next PC isn't known until a branch resolves | `beq` resolved in EX while two younger instructions are already fetched | Predict not taken and squash on a taken branch; early branch resolution; branch delay slot |

| Rule / Formula | Micro-example |
|---|---|
| Forward from EX/MEM when EX/MEM.RegWrite = 1, EX/MEM.rd = ID/EX.rs (or rt), and EX/MEM.rd ≠ 0; otherwise check MEM/WB the same way. EX/MEM (the newer value) wins ties. | Back-to-back `add $s0,...` then `sub ..., $s0, ...`: ForwardA = 10 |
| Load-use rule: a value loaded by `lw` is not available until after MEM, so a dependent instruction in the very next slot always costs one stall cycle (then forward). | `lw $t0, 0($s1)` then `add $t2, $t0, $t3`: 1 bubble |
| Stall detection: stall if ID/EX.MemRead = 1 and ID/EX.rt matches IF/ID.rs or IF/ID.rt (zero the ID/EX control bits, freeze PC and IF/ID). | The `lw`/`add` pair above trips this test in the `add`'s decode cycle |
| Average stall cycles per instruction = sum of (frequency × hazard rate × penalty). | 25% loads × 10% hazards × 1 cycle = 0.025 cycles/instruction from loads |
| Real CPI = 1 + average stall cycles per instruction. | 1 + 0.025 (loads) + 0.25 × 50% × penalty (branches) + ... |
| Forwarding fixes most data hazards with zero cost; stalls and squashes are the fallback when the value literally does not exist yet. | R-type-to-R-type dependences never stall with forwarding |

A load-use stall, pictured:

```
cycle:              1    2    3    4    5    6    7
lw  $t0, 0($s1)     IF   ID   EX   MEM  WB
add $t2, $t0, $t3        IF   ID   **   EX   MEM  WB
                                   stall, then forward MEM/WB -> EX
```

| Term | One-line definition |
|---|---|
| Forwarding (bypassing) | Routing a result from a pipeline register straight to the ALU input, skipping the register file. |
| Stall | Holding an instruction in place for a cycle by freezing the PC and IF/ID and inserting a bubble. |
| Bubble (no-op) | A pipeline slot whose control signals are all zeroed so it changes no state. |
| Squash (flush) | Canceling already-fetched instructions after a taken branch, before they write anything. |
| Load-use hazard | A data hazard where the very next instruction needs a value still being loaded from memory. |
| Branch prediction | Guessing a branch's outcome (e.g. "not taken") so fetching can continue; wrong guesses are squashed. |
| Branch delay slot | An instruction slot after a branch that executes regardless; the compiler tries to fill it with useful work. |
| Hazard detection unit | Logic in ID that spots load-use hazards and triggers the stall. |
| Forwarding unit | Logic in EX that compares register numbers across pipeline registers and steers the ALU input muxes. |

**Do:** Cover the right column of the first table and fill it in from memory.

<details><summary>Speaker notes</summary>

That is the end of the datapath unit. The cache is next, and it attacks the other half of the memory stall problem.

</details>
