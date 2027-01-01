---
layout: assignment
permalink: /Assignments/CacheSimulator
title: "CS274: Computer Architecture - Cache Simulator"


info:
  purpose: "A cache hides how slow memory is, and its settings decide how well it works. In this assignment you build a two-level cache simulator that splits addresses into tag, index and offset, supports set associativity, replaces blocks by least recently used (LRU) and writes back dirty blocks. Changing one setting and watching the hit rate move shows why the memory system is designed the way it is."
  tilt:
    task: "Write a program that reads a trace of reads and writes and simulates an L1 cache, an L2 cache and main memory with a size, associativity and block size the user chooses. Add unit tests, a Makefile and answers to six groups of textbook questions."
    criteria: "I look for correct hits, misses, LRU replacement and write-back, a configurable cache, tests with known results, a Makefile that builds, runs and tests, and written answers that show each step. The rubric below lists every item."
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
      beginning: "Tests cover one of the three"
      progressing: "Tests cover two of the three"
      proficient: "Tests check address decomposition, LRU, and write-back, with expected hits and misses, and they pass"
    - weight: 4
      description: "Textbook questions 5.1 and 5.2"
      preemerging: "You did not answer them"
      beginning: "Both have errors"
      progressing: "One is correct, or both are correct but work is missing"
      proficient: "Both are answered with the address breakdown and hit and miss labels per reference shown"
    - weight: 4
      description: "Textbook questions 5.5, 5.6.2, and 5.6.3"
      preemerging: "You did not answer them"
      beginning: "One is correct"
      progressing: "Two of three are correct"
      proficient: "All are answered with the arithmetic shown"
    - weight: 3
      description: "Textbook questions 5.10.1, 5.10.2, and 5.10.4"
      preemerging: "You did not answer them"
      beginning: "One part is correct"
      progressing: "Two parts are correct"
      proficient: "All three parts are answered with the work shown"
    - weight: 3
      description: "Textbook question 5.11, with the miss rate or timing arithmetic"
      preemerging: "You did not answer it"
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
      proficient: "Submitted once in Canvas, with source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "The address decomposition, LRU bookkeeping, and dirty bit logic are commented in terms of cache concepts, and the readme describes your design, how to build and run it with make, an example run, and the textbook answers; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s), the Makefile, the tests, a sample trace, and the readme with the textbook answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, the build directory, IDE or OS files (such as .DS_Store or .vscode), virtual environments, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Cache levels share a common structure or class rather than duplicate code, and files are ordered trace parser, cache, main"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

## What to Do

1. Review the [Cache activity](../Activities/Cache). Split two addresses into tag, index and offset by hand for a small cache, and mark each hit or miss.
2. Read a trace file with one memory access per line:

   ```
   read 8
   read 2012
   write 564
   ```

3. Let the user choose the overall size, the set associativity and the number of words per block.
4. Simulate L1, L2 and main memory. On a read, look in L1 using the index and tag. On a miss, try L2, then main memory.
5. When L2 or main memory supplies the value, copy it into L2 and L1. Replace the least recently used block in a full set.
6. Write back. When a block is replaced, write it to the next level down (L1 to L2, L2 to main memory) if and only if it has been written to, which makes it dirty.
7. Write unit tests for the parts you can check by hand: the function that splits an address (use the examples from the activity) and your LRU update on a short sequence.
8. Write a `Makefile` that builds and runs the simulator, with a `make test` target that runs a small trace whose hits and misses you know.
9. Write your readme and answer the questions below.

### Written Questions

The readme and the textbook questions are worth 20 points together. A complete answer shows:

| Item | Points | A complete answer shows |
| ---- | ------ | ----------------------- |
| Readme | 5 | Your design, how to build, run and test with `make`, and an example run with its cache configuration |
| Question 5.1 | 2.5 | Each part answered in terms of the locality the code shows, with the references identified |
| Question 5.2 | 2.5 | Each address split into tag, index and offset, each reference labeled hit or miss, and the work shown |
| Question 5.5 | 2.5 | The bits per field, total bits and block placement, with the arithmetic |
| Questions 5.6.2 and 5.6.3 | 2.5 | The reference stream worked one access at a time, with the cache contents after each |
| Questions 5.10.1, 5.10.2 and 5.10.4 | 2.5 | The miss rate and performance arithmetic, with units |
| Question 5.11 | 2.5 | Each reference's set, hit or miss, and replacement decision |

The questions are from Patterson and Hennessy.

Hints:

- **5.1:** Mark each reference as temporal locality (the same location again) or spatial locality (a neighbor). Loop indices and sequential array accesses are the clues.
- **5.2:** Find the offset and index bits from the block size and the number of sets, then split each address. One table row per reference (tag, index, hit or miss) is the clearest answer, and it is what your simulator does.
- **5.5:** Go from the cache parameters to the field widths, then add up the storage, including the tag, valid and dirty bits.
- **5.6.2 and 5.6.3:** Draw the cache after each access, and note which block sits at each index and when it leaves. Check your drawing against your program.
- **5.10.x:** Write each answer in terms of miss rate, miss penalty and hit time, and carry the units (cycles, ns) through each step.
- **5.11:** Redo the stream with the given associativity. Find each address's set, apply LRU inside the set, and record hits, misses and evictions. Your simulator can confirm it.

## Quick Check

Optional. A checker script runs `make run` on four small traces and checks the hit and miss it reports for each access. Save [cachesimulator_check.py]({{ site.baseurl }}/files/tests/cachesimulator_check.py) in your folder and run:

```
python3 cachesimulator_check.py .
```

`make run` must take the configuration as `SIZE`, `ASSOC` and `BLOCK` (for example `make run SIZE=16 ASSOC=1 BLOCK=1`), read the trace from standard input, and print one line per access with the address and `hit` or `miss`. The traces cover the self-check: the same address read twice, two addresses that share an index, the same two with two ways, and a written block that is replaced. It prints `ok` or `FAIL` and never changes your files. If your Makefile takes the configuration differently or your program prints the verdicts differently, edit the two adapter functions at the top of the checker (`start` and `read`); the defaults are the convention used here.

## What to Turn In

Upload one zip file to Canvas with:

- your simulator source (a trace parser, the cache and a main program), and your unit tests
- a file named `Makefile`
- a sample trace file
- a readme (text, Markdown or PDF) with your design, how to build, run and test, an example run, and your textbook answers

Name the other files clearly and use one convention throughout. Leave out compiled programs, object files, build folders, IDE or operating system files, virtual environments, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Reading the same address twice gives a miss, then a hit.
- A direct-mapped cache with two addresses that share an index misses every time they alternate. Raising the associativity to 2 turns those misses into hits.
- A block written once and then replaced shows up in the next level down. A block that was only read does not.
- Each answer to 5.2, 5.6 and 5.11 labels every reference.
- `make test` passes in a fresh copy of the folder.
