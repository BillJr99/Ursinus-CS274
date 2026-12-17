---
layout: assignment
permalink: /Labs/Cache
title: "CS274: Computer Architecture - Cache"


info:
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
      proficient: "Submitted as a single submission in Canvas, using an image, PDF, or document that opens without extra software; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the sketch labels and the mapping work mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the sketch labels and the mapping work), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each sketch is labeled with block size, number of sets, and the tag, index, and offset fields, and each mapping shows the arithmetic you used; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the three cache sketches and the address mapping tables for all three caches"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no scratch work, duplicate sketches, unrelated files, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Each cache has its sketch followed by its address table, in the order given in the lab"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

tags:
  - cache

---

<div align="center">
<img src="https://i.stack.imgur.com/bRqNc.png" alt="Direct Mapped Cache">
</div>

### What to Do

Sketch the following cache designs:

1. A 64 kilobyte direct mapped cache from the DEC Station 3100, which uses one word per block and a write-through policy.
2. A 1 MB 4-way set associative cache with 8 words per block.
3. A 4 MB 8-way set associative cache with 32 words per block.

For each of these caches, map the following addresses.  Indicate whether it is a hit or a miss, which (if any) block is replaced, and what words are moved into that block.

317, 67, 25, 8, 64, 256, 512, 78

## What to Turn In

- **Files:** your three cache sketches (direct-mapped, 4-way, and 8-way), each labeled with block size, number of sets, and the tag, index, and offset fields, and the address mapping table for each cache showing your arithmetic.
- **Where and format:** Upload one submission in Canvas, as an image, PDF, or document that opens without extra software.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** scratch work, duplicate sketches, unrelated files, and old copies, and no secrets, passwords, or personal data.
