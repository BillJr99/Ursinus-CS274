---
layout: assignment
permalink: /Assignments/CacheSimulator
title: "CS274: Computer Architecture - Cache Simulator"


info:
  coursenum: CS274
  points: 100
  goals:
    - To simulate the effects of a computer cache
    
  rubric:
    - weight: 5
      description: "Reads and parses the trace file"
      preemerging: "The trace file is not read"
      beginning: "The program reads only a fixed file or only reads"
      progressing: "Parsing works for the sample file but fails on one format"
      proficient: "The program reads read and write lines with addresses and handles blank lines and a missing file with a clear message"
    - weight: 8
      description: "Address decomposition into tag, index, and offset"
      preemerging: "The address is not decomposed"
      beginning: "The fields are right only for the default configuration"
      progressing: "The fields are right except for one case (for example, the offset)"
      proficient: "The tag, set index, and block offset are computed from the configured sizes and are correct for several addresses"
    - weight: 8
      description: "L1, L2, and main memory probed in order"
      preemerging: "There is no hierarchy"
      beginning: "Only L1 is modeled well"
      progressing: "The order is right but one classification is wrong on the test traces"
      proficient: "Each access probes L1, then L2, then main memory, and hits and misses are classified correctly on the test traces"
    - weight: 6
      description: "Fill on miss into both levels"
      preemerging: "No fill is done"
      beginning: "The fill happens but into the wrong set"
      progressing: "The block is copied into only one level"
      proficient: "A missed block is copied into both L2 and L1"
    - weight: 8
      description: "True LRU replacement"
      preemerging: "There is no replacement policy"
      beginning: "Replacement is FIFO or random"
      progressing: "LRU updates on a miss only"
      proficient: "LRU is updated on every access (hit or miss) and the least recently used way is evicted"
    - weight: 8
      description: "Write-back with a dirty bit"
      preemerging: "Writes are not modeled"
      beginning: "Writes are handled but dirty blocks are dropped"
      progressing: "Dirty bits are tracked but clean blocks are also written"
      proficient: "A write sets the dirty bit, and an evicted block is written to the next level if and only if it is dirty"
    - weight: 8
      description: "User-supplied configuration"
      preemerging: "The configuration is hard-coded"
      beginning: "One parameter works"
      progressing: "Two of three parameters work"
      proficient: "Overall size, set associativity, and words per block come from the user and change the results correctly"
    - weight: 3
      description: "Makefile builds and runs"
      preemerging: "There is no Makefile"
      beginning: "The Makefile is incomplete"
      progressing: "The Makefile builds but needs a manual step"
      proficient: "The Makefile compiles and runs the simulator with a sample trace on a clean copy"
    - weight: 3
      description: "Unit tests or trace tests"
      preemerging: "There are no tests"
      beginning: "Tests cover one"
      progressing: "Tests cover two of the three"
      proficient: "Tests check address decomposition, LRU, and write-back, with expected hits and misses, and they pass"
    - weight: 4
      description: "Textbook questions 5.1 and 5.2"
      preemerging: "Not answered"
      beginning: "Both have errors"
      progressing: "One is correct, or both are correct but work is missing"
      proficient: "Both are answered with the address breakdown and hit and miss labels per reference shown"
    - weight: 4
      description: "Textbook questions 5.5, 5.6.2, and 5.6.3"
      preemerging: "Not answered"
      beginning: "One is correct"
      progressing: "Two of three are correct"
      proficient: "All are answered with the arithmetic shown"
    - weight: 3
      description: "Textbook questions 5.10.1, 5.10.2, and 5.10.4"
      preemerging: "Not answered"
      beginning: "One part is correct"
      progressing: "Two parts are correct"
      proficient: "All three parts are answered with the work shown"
    - weight: 3
      description: "Textbook question 5.11, with the miss rate or timing arithmetic"
      preemerging: "Not answered"
      beginning: "The answer has an error"
      progressing: "The answer is correct but work is missing"
      proficient: "Answered with the miss rate or timing arithmetic shown"
    - weight: 3
      description: "Example run with the cache configuration"
      preemerging: "No example run is shown"
      beginning: "The run is described without its output"
      progressing: "An example run is shown without its configuration"
      proficient: "The readme shows one example run with its configuration and its output explained"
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
      proficient: "Submitted as a single submission in Canvas, using source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The address decomposition, LRU bookkeeping, and dirty bit logic are commented in terms of cache concepts, and the readme describes your design, how to build and run it with make, an example run, and the textbook answers; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s), the Makefile, the tests, a sample trace, and the readme with the textbook answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, the build directory, IDE or OS files (such as .DS_Store or .vscode), virtual environments, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Cache levels share a common structure or class rather than duplicate code, and files are ordered trace parser, cache, main"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"

  readings:
    - rlink: ../Activities/Cache
      rtitle: Cache Activity
    - rlink: https://makefiletutorial.com/
      rtitle: Makefile Tutorial by Example
    - rlink: https://www.gnu.org/software/make/manual/html_node/Introduction.html
      rtitle: "GNU Make Manual: Introduction"
    - rlink: https://www.gnu.org/software/libc/manual/html_node/Consistency-Checking.html
      rtitle: "Unit Testing in C with <code>assert.h</code>"
    - rlink: https://docs.python.org/3/library/unittest.html
      rtitle: "<code>unittest</code>: Unit Testing Framework in Python (if you choose Python)"

  questions:
    - Patterson and Hennessy Textbook Question 5.1
    - Patterson and Hennessy Textbook Question 5.2
    - Patterson and Hennessy Textbook Question 5.5
    - Patterson and Hennessy Textbook Question 5.6.2 through 5.6.3
    - Patterson and Hennessy Textbook Question 5.10.1, 5.10.2, and 5.10.4
    - Patterson and Hennessy Textbook Question 5.11

tags:
  - cache

---

### Purpose

This assignment turns the cache concepts from our activities -- tag/index/offset address decomposition, set associativity, LRU replacement, and write-back with dirty bits -- into a working simulator you can experiment with.  Building the memory hierarchy yourself makes visible why cache configuration changes hit rates, which is the central performance story of the memory system unit.

### Task

Read a text file of the following format:

```
read 8
read 2012
write 564
```

Each line of text simulates a memory access to a given address.  Write a program that simulates L1 cache, L2 cache, and main memory.

On a read, you should start at L1 cache and identify the address stored at a particular index given its tag.  If it is a hit, return the value.  If it is a miss, move on to the next level of cache, and then to main memory.

If you hit at L2 or retrieve from main memory, copy the value to the appropriate location in L2 and L1 cache.  Use a least-recently-used strategy to replace cache blocks.

You will use a write-back strategy such that, on cache replacement, you should write the value to the next lowest level of memory (for example, L2 from L1, or main memory from L2), if **and only if** the value has been written to (also know as being "dirty").

Allow the user to configure your cache using user inputs for the overall size, set associativity, and number of words per block.  

### Testing Your Work

Write small unit tests for the pieces you can check by hand: a function that splits an address into tag, index, and offset for a given configuration is easy to assert against worked examples from the Cache Activity, as is your LRU update logic on a short access sequence.  Automate your build and test runs with a Makefile (see the readings above) -- a `make test` target that runs your simulator against a small trace with a known hit/miss sequence will save you a great deal of debugging time.

## What to Turn In

- **Files:** your simulator source file(s) (a trace parser, the cache, and a main program), a `Makefile` that builds and runs it (a `make test` target is encouraged), your unit tests, a sample trace file, and a readme describing your design, how to build and run it with `make`, an example run with its cache configuration, and your answers to the textbook questions (5.1, 5.2, 5.5, 5.6.2 through 5.6.3, 5.10.1, 5.10.2, 5.10.4, and 5.11).
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** compiled programs, object files, the build directory, IDE or OS files such as `.DS_Store` or `.vscode`, virtual environments, and old copies of your work, and no secrets, passwords, or personal data.

### Written Questions: Points and Hints

The Writeup, Textbook Questions, and Submission criterion is worth 20 points, allocated as follows:

| Item | Points | A complete answer shows... |
| ---- | ------ | -------------------------- |
| Readme writeup | 5 | A description of your simulator's design, how to build and run it via the Makefile, and an example run with its cache configuration |
| Textbook Question 5.1 | 2.5 | Each part answered in terms of the locality concepts the code exhibits, with the relevant references identified |
| Textbook Question 5.2 | 2.5 | The address broken into tag, index, and offset bits for the given cache, with each reference labeled hit or miss and the work shown |
| Textbook Question 5.5 | 2.5 | The cache geometry computations (bits per field, total bits, block placement) with the arithmetic shown |
| Textbook Questions 5.6.2-5.6.3 | 2.5 | The requested cache behavior worked reference-by-reference, showing the resulting cache contents |
| Textbook Questions 5.10.1, 5.10.2, and 5.10.4 | 2.5 | The miss-rate/performance arithmetic written out, with units, for each subpart |
| Textbook Question 5.11 | 2.5 | The set-associative analysis with each reference's set assignment, hit/miss labeling, and replacement decisions shown |

**Hints**

* **5.1:** Classify each memory reference in the given code by whether repeated accesses are to the same location (temporal locality) or to neighboring locations (spatial locality); loop indices and sequential array accesses are your signposts.
* **5.2:** First compute how many bits form the offset and index from the block size and number of sets, then split each address; a table with one row per reference (tag / index / hit or miss) is the clearest presentation and mirrors exactly what your simulator does.
* **5.5:** Work from the cache parameters to the bit widths of each field, then total the storage including tags and valid (and dirty) bits -- the same bookkeeping your simulator's data structures must hold.
* **5.6.2-5.6.3:** Simulate the reference stream by hand, drawing the cache contents after each access; keep track of which block occupies each index and when it is evicted.  You can check your hand simulation against your program.
* **5.10.1, 5.10.2, 5.10.4:** These are arithmetic questions: express each answer in terms of miss rate, miss penalty, and hit time, and carry the units (cycles, ns) through each step so the final expression is dimensionally consistent.
* **5.11:** Redo the reference stream under the given associativity: compute each address's set, apply LRU within the set, and record hits, misses, and evictions -- another sequence your own simulator can confirm.
