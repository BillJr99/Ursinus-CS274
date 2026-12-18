<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-circuits.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# From Circuits to Systems: the 555 Timer

Every instruction a computer runs is built from switches. Today we start with one switch, a transistor, and build up to a circuit that keeps time for the whole machine.

**By the end of today you can:**

- Build basic logic gates from transistors
- Say how circuits combine into the components a computer is made of
- Explain what the 555 timer does and why a computer needs a clock

<details><summary>Speaker notes</summary>

This is the first day of real content, and nobody needs prior electronics. We go one gate at a time, and each slide uses the one before it. If a team is stuck, ask them what the current does when the transistor is on, and then when it is off.

</details>

## A Transistor as a Switch

<a title="Pradana Aumars (talk · contribs), CC0, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Simplified_NOT_gate_circuit_using_transistor.svg"><img width="256" alt="Simplified NOT gate circuit using transistor" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Simplified_NOT_gate_circuit_using_transistor.svg"></a>

Current flows from the source through the 10 kilo-ohm resistor (R_1) at the top. If current is applied to the transistor (T) at point A, the gate closes and the current passes to ground. Otherwise, the gate is open and the current is forced to flow to the output (S).

Use this table to record what you find:

| A | S |
|---|---|
| low | |
| high | |

**Discuss:** If you were to give this gate a name, what would you call it?

**Do:** If A is high, what is the output on S? What is the output on S if A is low?

<details><summary>Speaker notes</summary>

Trace the current out loud for one row before teams start. Then let them fill in the other row on their own. Hold the name until they have both rows.

</details>

## The OR Gate

<a title="EBatlleP, CC BY-SA 3.0 &lt;https://creativecommons.org/licenses/by-sa/3.0/&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Transistor_OR_Gate.png"><img width="256" alt="Transistor OR Gate" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Transistor_OR_Gate.png"></a>

| A | B | Out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

**Discuss:** Describe the current behavior in this gate, in terms of the two inputs A and B.

**Do:**

1. Fill in the truth table above.
2. Modify the NOT gate to act as a NAND gate. This gate outputs low if both A and B are high, and outputs high otherwise. That is, it is the opposite of an AND gate (hence "NOT AND"). Hint: this gate looks nearly identical to the NOT gate, but has an additional input B that drives an additional transistor between T and ground.

<details><summary>Speaker notes</summary>

Ask each team to say the rule in one sentence before they fill in the table. The NAND is the one to spend time on, because the next slide builds on it.

</details>

## NAND Is Enough

**Discuss:** What is the result of an input NAND itself? What might you call this gate?

**Do:** The AND of two inputs is the NOT of the NAND. Use the NAND-based NOT gate above to create an AND gate. Draw it.

<details><summary>Speaker notes</summary>

Start from the NAND you drew on the last slide, and connect both of its inputs to the same wire. We will use this idea again with DeMorgan's law, so keep your drawings.

</details>

## The SR Latch

<a title="Napalm Llama, CC BY-SA 3.0 &lt;http://creativecommons.org/licenses/by-sa/3.0/&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:R-S_mk2.gif"><img width="256" alt="R-S mk2" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/R-S_mk2.gif"></a>

The purpose of S is to set the output (Q) to high. R is a reset, and sets Q to low. Q bar is the opposite of Q.

**Discuss:**

- If S sets Q high, why does Q stay high after we turn off the current to S? As a hint, you do not yet know the output of the NOR gate following the R input. But since S must be 1, you do know the output of the other gate. Use that to trace the rest of the circuit.
- What do you think is the purpose of an SR Latch?

**Do:** How can we make an SR Latch set when a series of conditions occur? For example, unlock our door when it is warm and not raining outside. Sketch the gates you would put in front of S.

<details><summary>Speaker notes</summary>

This is the first circuit that remembers something. Let teams trace it with a finger and a pencil before anyone answers. The door example is only there to make a condition feel like a gate.

</details>

## The 555 Timer

<a title="Own work based on:NE555 astable.png, CC BY-SA 3.0 &lt;http://creativecommons.org/licenses/by-sa/3.0/&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:555_esquema.png"><img width="512" alt="555 esquema" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/555_esquema.png"></a>

!?[Eater: Astable 555 Timer](https://www.youtube.com/watch?v=kRlSFm519Bo)

**Discuss:**

- How often does the Q state of the SR Latch oscillate, and what controls the oscillation?
- How might one determine the frequency of the timer? That is, what should the period of a timer or clock be when used inside a computer? Could you make the timer as fast as you want? Why or why not?

**Do:**

1. After watching, say when the SR Latch gets set to high, and when it gets set to low.
2. Name the elements of the 555 timer you would adjust to make the SR Latch oscillate faster or slower.

<details><summary>Speaker notes</summary>

Play the video once through, and then once more while teams point at the schematic. The clock is what lets one part of the machine wait for another, and we come back to it when we build the datapath.

</details>

## DeMorgan's Law

A AND B = NOT (NOT A OR NOT B)

A OR B = NOT (NOT A AND NOT B) = (NOT A NAND NOT B) = (A NAND A) NAND (B NAND B)

| A | B | A AND B | NOT (NOT A OR NOT B) | A OR B | NOT (NOT A AND NOT B) | (A NAND A) NAND (B NAND B) |
|---|---|---|---|---|---|---|
| 0 | 0 | | | | | |
| 0 | 1 | | | | | |
| 1 | 0 | | | | | |
| 1 | 1 | | | | | |

**Discuss:** What do you notice about the columns?

**Do:** Fill in the truth table for the formulas above.

<details><summary>Speaker notes</summary>

Fill the table one column at a time, working left to right, and let each team compare its columns with the one beside it. This is why a chip maker can build everything from NAND gates alone.

</details>
