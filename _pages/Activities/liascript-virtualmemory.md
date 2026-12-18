<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-virtualmemory.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Virtual Memory: The Address Space

Every program thinks it owns all of memory. This series shows how that works, and it starts with the layout every MIPS program shares.

**By the end of today you can:**

- Say where a MIPS program's code, data, heap and stack live
- Explain why the stack and heap grow toward each other
- Say what a logical address is, and what turns it into a physical one

<details><summary>Speaker notes</summary>

This is the warm-up for the virtual memory series. The next decks use a record player, a MIPS program and a C program to build the idea up. The recap at the end is a preview of where we are headed, so treat it as a map and not as something to memorize today.

</details>

## Warmup: MIPS Addresses

![The MIPS address space includes a stack that begins at the top of the address space and grows downward, while the heap is in the lower region of the address space and grows upward.](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/activity-virtualmemory/mips-address-space.png)

**Discuss:** Which region contains the translated machine code for your program?

**Discuss:** Which address above is the starting address for a MIPS program?

**Do:** Point to the code, the heap and the stack on the picture, and say which way each one grows.

<details><summary>Speaker notes</summary>

You saw this map in the MIPS intro lab. Have teams answer from the picture before anyone looks at their notes.

</details>

## Key Ideas

A quick-reference recap of the key ideas from this series (and a preview of where it is headed). Try to reproduce each one from memory before peeking.

- **Memory segments**: a program's address space contains its machine code (the text segment, where a MIPS program starts at `0x00400000`), global/static data, the heap (dynamic allocations), and the stack (function frames).
- **Stack and heap grow toward each other**: the stack starts at the top of the address space and grows downward; the heap sits above the data segment and grows upward. This lets each use as much of the free middle region as it needs, without deciding a fixed boundary in advance.
- **Logical (virtual) addressing**: every program is compiled as if it owns the whole address space; the hardware translates each virtual address to a physical one, so multiple programs can coexist safely without knowing where they really live in RAM.
- **Page number / offset split**: a virtual address divides into a virtual page number and a page offset, with offset bits = `log2(page size)`. Micro-example with 4 KB pages: (1) `log2(4096) = 12` offset bits; (2) for the 32-bit address `0x00003ABC`, the offset is the low 12 bits, `0xABC`, and the virtual page number is `0x00003ABC >> 12 = 0x3`.
- **Translation**: the page table maps virtual page number to physical frame number; physical address = `frame number * page size + offset`. Micro-example: if virtual page 3 maps to frame 7, then (1) `7 * 4096 = 28672 = 0x7000`; (2) `0x7000 + 0xABC = 0x7ABC`. The offset is never translated; only the page number changes.
- **TLB**: the Translation Lookaside Buffer is a small cache of recent page-number-to-frame translations, so most translations do not require an extra memory access to walk the page table.

```
High addresses  +==================+  <-- stack starts here,
                |      stack       |      grows DOWN
                |        |         |
                |        v         |
                |   (free space)   |
                |        ^         |
                |        |         |
                |      heap        |      grows UP
                +==================+
                |   static data    |
                +==================+
                |  text (code)     |  <-- program starts here
Low addresses   +==================+

Virtual address (4 KB pages):
| virtual page number (bits 31..12) | offset (bits 11..0) |
             translated                   copied as-is
```

**Do:** Cover this list and write each idea in your own words.

<details><summary>Speaker notes</summary>

Read the list once, then close it. We return to each idea in the next decks, and by the last one every term here should have a picture behind it.

</details>

## Glossary

| Term | Meaning |
|---|---|
| Text segment | The region holding the program's machine code |
| Stack | Function-call frames (locals, return addresses); grows downward from high addresses |
| Heap | Dynamically allocated memory; grows upward toward the stack |
| Virtual (logical) address | The address a program uses, translated by hardware before reaching RAM |
| Physical address | The actual location in RAM after translation |
| Page / Frame | A fixed-size chunk of virtual memory / the physical slot that holds one page |
| Page offset | The low `log2(page size)` address bits, identical in virtual and physical addresses |
| Page table | The per-process map from virtual page numbers to physical frame numbers |
| TLB | A small cache of recent translations that makes virtual memory fast |
| Multitasking | Running several programs at once, each with its own address space |

**Discuss:** Without looking, split the virtual address `0x00005F10` into its page number and offset assuming 4 KB pages, and explain which half the TLB helps translate.

<details><summary>Speaker notes</summary>

Have teams do the split on paper first. The 4 KB page size sets how many low bits are the offset.

</details>
