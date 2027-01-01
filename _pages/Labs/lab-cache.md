---
layout: assignment
permalink: /Labs/Cache
title: "CS274: Computer Architecture - Cache"


info:
  purpose: "Before you simulate a cache in code, you draw one. This lab has you sketch three real cache designs and trace a list of addresses through each. Splitting an address into tag, index and offset by hand is the skill that the cache simulator assignment builds on."
  tilt:
    task: "Sketch three caches (direct mapped, 4-way and 8-way set associative), label their fields, and map eight addresses through each, marking hits, misses, replaced blocks and the words moved."
    criteria: "I look for correct block sizes, set counts and field widths in each sketch, and a correct row for every address in each table. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To design and manipulate a memory cache

  readings:
    - rlink: ../Activities/Cache
      rtitle: Cache Activity
  rubric:
    - weight: 12
      description: "Sketch of the 64 KB direct mapped cache"
      preemerging: "No sketch is provided"
      beginning: "The sketch shows a cache but not the field breakdown"
      progressing: "The sketch is correct but one field width is wrong"
      proficient: "The sketch shows the DEC Station 3100 cache with one word per block, write-through, and the correct tag, index, and byte offset field widths"
    - weight: 12
      description: "Sketch of the 1 MB 4-way set associative cache"
      preemerging: "No sketch is provided"
      beginning: "The sketch shows blocks but the associativity is wrong"
      progressing: "The sketch is correct but one field or the set count is wrong"
      proficient: "The sketch shows 8 words per block, the number of sets, and the tag, index, and offset widths with four ways"
    - weight: 12
      description: "Sketch of the 4 MB 8-way set associative cache"
      preemerging: "No sketch is provided"
      beginning: "The sketch shows blocks but the associativity is wrong"
      progressing: "The sketch is correct but one field or the set count is wrong"
      proficient: "The sketch shows 32 words per block, the number of sets, and the tag, index, and offset widths with eight ways"
    - weight: 14
      description: "Address mapping for the direct mapped cache"
      preemerging: "Fewer than three are correct or the mapping is missing"
      beginning: "Three to five are correct, or hit and miss labels are missing"
      progressing: "Six or seven addresses are correct"
      proficient: "Each of 317, 67, 25, 8, 64, 256, 512, and 78 is mapped to its block, labeled hit or miss, and shows the block replaced and the words moved"
    - weight: 12
      description: "Address mapping for the 4-way cache"
      preemerging: "Fewer than three are correct or the mapping is missing"
      beginning: "Three to five are correct"
      progressing: "Six or seven addresses are correct"
      proficient: "The same addresses are mapped to sets and ways with correct hits, misses, replacements, and words moved"
    - weight: 12
      description: "Address mapping for the 8-way cache"
      preemerging: "Fewer than three are correct or the mapping is missing"
      beginning: "Three to five are correct"
      progressing: "Six or seven addresses are correct"
      proficient: "The same addresses are mapped to sets and ways with correct hits, misses, replacements, and words moved"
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
      proficient: "Submitted once in Canvas, with an image, PDF, or document that opens without extra software; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the sketch labels and the mapping work mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the sketch labels and the mapping work), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each sketch is labeled with block size, number of sets, and the tag, index, and offset fields, and each mapping shows the arithmetic you used; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the three cache sketches and the address mapping tables for all three caches"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no scratch work, duplicate sketches, unrelated files, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Each cache has its sketch followed by its address table, in the order given in the lab"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

tags:
  - cache

---

## What to Do

Review the [Cache activity](../Activities/Cache) first. Plan on one to two hours.

<div align="center">
<img src="https://i.stack.imgur.com/bRqNc.png" alt="Direct Mapped Cache">
</div>

For each cache below, first work out the fields, then draw it:

1. A 64 KB direct mapped cache from the DEC Station 3100, with one word per block and a write-through policy.
2. A 1 MB 4-way set associative cache with 8 words per block.
3. A 4 MB 8-way set associative cache with 32 words per block.

To find the fields:

- The **offset** picks a byte within a block, so its size is the number of bits that count the bytes in a block.
- The **number of sets** is the cache size divided by (block size x number of ways).
- The **index** has enough bits to pick one set.
- The **tag** is whatever address bits remain.

Write the block size, the number of sets and the tag, index and offset widths on each sketch. For the first cache, check your work: with one word per block, the offset is the 2 bits that pick a byte in a word.

Then trace these addresses through each cache, starting from an empty cache and going left to right:

`317, 67, 25, 8, 64, 256, 512, 78`

For each address, record in a table: its tag, index and offset, whether it is a hit or a miss, which block (if any) is replaced, and which words move into the block. Say whether you treat the addresses as byte addresses or word addresses, and use the same choice for all three caches.

## Quick Check

There is no script for this lab. Before you hand in, check:

- [ ] Each sketch labels the block size, the number of sets, and the tag, index and offset widths.
- [ ] The tag, index and offset widths add up to the address width.
- [ ] Every one of the eight addresses has a row in every table, and the first access to any block is a miss.
- [ ] In the direct mapped cache, when two addresses share an index, the second replaces the first.
- [ ] You say whether the addresses are byte addresses or word addresses, and use the same choice for all three caches.

## What to Turn In

Upload one submission to Canvas, as an image, a PDF or a document that opens without extra software, with:

- the three sketches, each labeled with block size, number of sets and the tag, index and offset fields
- the address table for each cache, with your arithmetic

Put each sketch before its table, in the order above, and name your files clearly with one convention. Leave out scratch work, duplicate sketches, unrelated files and old copies.

## How It Is Graded

The rubric at the bottom of this page has a row for each sketch and each address table, plus rows for turning the work in on time, documenting it, including every part, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- The tag, index and offset widths in each sketch add up to the address width.
- Every address has a row in every table, and the first access to any block is a miss.
- When two addresses have the same index in the direct mapped cache, the second replaces the first.
