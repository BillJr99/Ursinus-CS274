<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-cache.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The Memory Hierarchy: Cache Design

Fast memory is small and slow memory is big. A cache keeps the data we are about to need in the small, fast place, and it works because programs reuse and neighbor their own data.

**By the end of today you can:**

- Point to temporal and spatial locality in a piece of code
- Split an address into tag, index and offset
- Fill in a direct mapped cache and count hits and misses
- Compare direct mapped, set associative and fully associative designs
- Compute the average cost of a memory access with one or two cache levels

<details><summary>Speaker notes</summary>

You will use this in the cache simulator assignment, so the address splitting on these slides is worth getting right. Have a calculator and some scratch paper for binary.

</details>

## The Principle of Locality

```c
int arr[N][M]; // assume this is initialized with dimensions N rows by M cols
sum = 0;
for(int i = 0; i < N; i++) {
    for(int j = 0; j < M; j++) {
        sum += arr[i][j];
    }
}
```

There are two principles of locality: **temporal locality** (referring to a variable or instruction repeatedly in a short period of time) and **spatial locality** (referring to nearby memory addresses following a particular access).

**Discuss:** Identify all the examples of each in the code example above.

**Discuss:** What would happen to our locality if we switched the two `for` loop lines? This is called switching from a row-major order to a column-major order.

**Discuss:** What would happen to our locality if `N` and `M` became very large?

**Do:** Mark each example of temporal locality in one color and each example of spatial locality in another.

<details><summary>Speaker notes</summary>

Do not forget the instructions: the loop body is fetched over and over. For the swapped loops, have teams draw the order in which the array elements are touched.

</details>

## The Memory Hierarchy

![The Memory Mountain from CS:APP by Bryant and O'Hallaron](https://i.stack.imgur.com/J5Jv5.jpg)

**Discuss:** What do you think processor registers are made of? Why might computer memory and disk be made of a different material?

**Discuss:** Since cache (and, for that matter, processor registers) is so much smaller than primary memory, how can we make efficient use of the space given the principle of locality? For example, should we randomly store data in cache, or take a more strategic approach?

**Discuss:** What do you think stride refers to?

**Do:** Point to the flat parts and the cliffs on the picture, and say what each is telling us.

<details><summary>Speaker notes</summary>

The picture is called a memory mountain. Read the axes together before anyone interprets it.

</details>

## The Direct Mapped Cache

![A Direct Mapped Single Word Block Cache](https://i.stack.imgur.com/uNH44.gif)

![Direct Mapped Cache Design with Address Bits](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/direct-mapped-cache.svg)

**Discuss:** Which address bits are used to determine which block a word maps to?

**Discuss:** Given a cache with 1024 entries, how many bits would determine the block number (a.k.a. row, or index)?

**Discuss:** What is the purpose of the tag bits? Why is it necessary to store them?

**Discuss:** Why do you think the last two bits of the address are ignored?

**Do:** Label the tag, index and byte offset on a 32-bit address for a 1024-entry cache.

<details><summary>Speaker notes</summary>

Go through the questions in order, drawing the address as a strip of boxes as we go. Everything on the next slide depends on this strip.

</details>

## Direct Mapped Cache Example

| Index | Valid | Tag | Data |
|---|---|---|---|
| 000 | | | |
| 001 | | | |
| 010 | | | |
| 011 | | | |
| 100 | | | |
| 101 | | | |
| 110 | | | |
| 111 | | | |

| Address | Binary | Cache Block | Hit/Miss? |
|---|---|---|---|
| 22 | 10110 | 110 | |
| 26 | 11010 | 010 | |
| 22 | 10110 | 110 | |
| 26 | 11010 | 010 | |
| 16 | 10000 | 000 | |
| 3 | 00011 | 011 | |
| 16 | 10000 | 000 | |
| 18 | 10010 | 010 | |

**Do:** Fill in the table above, assuming an 8-word direct mapped cache.

**Discuss:** How many hits and misses were there?

**Discuss:** Why were these cache replacements particularly unfortunate?

**Discuss:** How could we increase the duration of temporal locality in this cache? That is, what could we do to enable these words to remain in cache longer?

<details><summary>Speaker notes</summary>

Do the first two rows together, including the valid bit and the tag. Then let teams finish the rest on their own and compare counts.

</details>

## Write Policies

[![ComputerMemoryHierarchy](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/ComputerMemoryHierarchy.svg)](https://commons.wikimedia.org/wiki/File:ComputerMemoryHierarchy.svg)

*ComputerMemoryHierarchy.png: User:Danlash at en.wikipedia.org, Public domain, via Wikimedia Commons*

**Discuss:** What is the benefit and drawback of writing data to both cache and to main memory (and every layer in between) whenever a write occurs? This is known as a "write-through" strategy.

**Discuss:** What would need to change if a write-back strategy was used instead, in which data was only written to the top layer of cache? What would we need to do to ensure this data is not lost, and when would we need to copy it to the next lower layer?

**Do:** Write a three-line store sequence, and say what is in the cache and in memory after each line under each policy.

<details><summary>Speaker notes</summary>

Think of the picture as a stack of layers, and ask what a write has to touch in each policy.

</details>

## Spatial Locality: Multiword Blocks

![Multi-word cache](http://gavinchou.github.io/images/memory-ordering/cpu_cache_line_data_layout.jpg)

**Discuss:** What is different about this design? How does this approach enable spatial locality?

**Discuss:** To what block and index does address 67 map? What other words would be loaded into this block?

**Do:** Work out the block address and the index for address 67, and list the words that come in with it.

<details><summary>Speaker notes</summary>

Note that we ask for the block first and the index second. Say out loud which operation you use for each.

</details>

## Associative Caches

![A set associative cache](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/diagrams/set-associative.svg)

**Do:** Draw a 1 MB cache that is 4-way set associative, with 8 words per block.

**Do:** Map address 37 to this cache, and indicate which other addresses would be loaded. Show the tag and index for address 37.

**Discuss:** Does a fully associative cache need a block offset, an index, and/or a tag? Why or why not?

<details><summary>Speaker notes</summary>

Draw the address strip before the cache itself. The number of sets decides the index width, and the block size decides the offset width.

</details>

## Replacement Strategies

Draw a direct mapped, two-way set associative, and fully associative cache with 4 words total.

**Do:** Map these addresses and count the number of hits and misses: 0, 8, 0, 6, 8.

**Discuss:** How does your hit rate change for 8 or 16 word caches?

**Discuss:** When you must replace a block, how can you decide which set to replace? What is your rationale for doing so?

<details><summary>Speaker notes</summary>

Have a team run each of the three designs and report the hits and misses. We compare the three counts before any discussion of why.

</details>

## Multi-Level Caches

Suppose you have a base CPI of 1 (assuming L1 cache hits) and a 5 GHz CPU clock (0.2 ns per CPU cycle), 100 ns main memory access time, a 2% miss rate at L1, a 0.5% miss rate at L2.

**Discuss:** What is your CPI with and without your secondary cache?

**Do:** Convert the miss penalty from nanoseconds to CPU cycles first, then compute both CPIs.

<details><summary>Speaker notes</summary>

Read the numbers out slowly and have teams write down which one is a rate and which one is a time. The units are the usual trap.

</details>

## Recap

Try to reproduce each rule from memory before you look.

- **Address bit-splitting**: offset bits = `log2(block size)`; index bits = `log2(number of sets)`; tag bits = the rest of the address. For byte addresses with word-sized data, the lowest `log2(4) = 2` bits are the byte-within-word offset.
- **Number of sets**: `sets = cache size / (block size * associativity)`. A direct mapped cache has associativity 1 (sets = number of blocks); a fully associative cache has one set (0 index bits - only tag and offset).
- **Micro-example (direct mapped)**: 1024 one-word blocks, 32-bit byte address: (1) offset = 2 bits (bytes in a word); (2) index = `log2(1024) = 10` bits; (3) tag = `32 - 10 - 2 = 20` bits.
- **Micro-example (set associative)**: 4-way, 8-word (32-byte) blocks, 1 MB total: (1) block offset = `log2(32) = 5` bits; (2) sets = `2^20 / (32 * 4) = 8192`, so index = 13 bits; (3) tag = `32 - 13 - 5 = 14` bits.
- **Which block?** block address = `address / block size`; set number = `block address mod number of sets`. Micro-example: address 22 = `10110`, 8 one-word blocks: index = low 3 block bits = `110`, tag = `10`.
- **AMAT** (average memory access time) = `hit time + miss rate * miss penalty`. Micro-example: 0.2 ns hit, 2% miss rate, 100 ns penalty: (1) `0.02 * 100 = 2 ns`; (2) `AMAT = 0.2 + 2 = 2.2 ns`. A second-level cache replaces most of that 100 ns penalty with a much shorter L2 hit time.
- **Locality**: temporal (reuse the same address soon) is exploited by keeping recently used blocks; spatial (use neighboring addresses) is exploited by multiword blocks that load neighbors in with each miss.
- **Write policies**: write-through updates cache and memory on every write (simple, but slow writes); write-back writes only the cache, marks the block dirty, and copies it down when the block is evicted (fast writes, must track dirty blocks).

```
32-bit address, direct mapped, 1024 one-word blocks:

|        tag (20 bits)        | index (10) | byte offset (2) |
 31 ........................ 12 11 ...... 2  1 ............ 0

tag    --> compared against the tag stored in the indexed row
index  --> selects the cache row (set)
offset --> selects the byte/word within the block
```

| Term | Meaning |
|---|---|
| Hit / Miss | The requested word is / is not present in the cache |
| Block (line) | The unit of transfer between cache and memory (one or more words) |
| Index | Address bits selecting which set (row) a block maps to |
| Tag | The remaining upper address bits, stored to verify which block occupies a row |
| Valid bit | Marks whether a row actually holds data yet |
| Associativity | How many places (ways) a block may live within its set |
| Miss penalty | Extra time to fetch a block from the next lower level on a miss |
| LRU replacement | Evicting the least recently used block in a set, betting on temporal locality |
| Write-through / write-back | Writing to memory on every store vs. only when a dirty block is evicted |
| Stride | The distance between successive memory accesses (stride 1 maximizes spatial locality) |

**Discuss:** Without looking, split a 32-bit address for a direct mapped cache with 256 four-word (16-byte) blocks: how many offset, index, and tag bits?

**Discuss:** Compute the AMAT for a 1 ns hit time, 5% miss rate, and 80 ns miss penalty.

<details><summary>Speaker notes</summary>

Collect the answers on the board and compare the splits. Then point to the cache simulator assignment: it uses exactly these formulas.

</details>

## Further Reading

- [Cache Coherence Across Cores: False Cache Sharing](https://web.archive.org/web/20130323231119/http://www.drdobbs.com/parallel/eliminate-false-sharing/217500206)
- [The Principle of Locality](https://en.wikipedia.org/wiki/Locality_of_reference)
- [Cache Placement Policies](https://en.wikipedia.org/wiki/Cache_placement_policies)
