---
layout: assignment
permalink: /Assignments/Programming/CProgrammingPointers
title: "CS274: Computer Architecture - C Programming and Pointers"


info:
  purpose: "In C you allocate memory, use its address, and release it yourself. That is how the hardware sees memory, and it is the idea behind the stack, heap and cache work later in the course. In this assignment you allocate on the heap, walk memory with pointers, build a growable array like Java's `ArrayList`, and see how a signed size can become a security bug."
  tilt:
    task: "Write six small C programs: an array from malloc, an array of strings, a pointer-arithmetic sort, a linked-list sort, a growable array that you time, and a signed-versus-unsigned size bug. Add a Makefile, tests and a readme."
    criteria: "I look for correct, leak-free programs, a Makefile that builds, runs and tests, tests for each function, and a readme with your timing results and your explanation of the size bug. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To write, compile, and execute programs in C
    - To dynamically allocate and utilize memory
    - To reason about how signed vs. unsigned integer types (int vs. size_t) affect memory safety

  rubric:
    - weight: 6
      description: "Part 1: malloc an int array, assign, print, free"
      preemerging: "The array is not created with malloc"
      beginning: "The array is allocated but not assigned or printed"
      progressing: "The array works but the NULL check or free is missing"
      proficient: "Ten ints are allocated with malloc, assigned, printed, and freed, with a check for NULL"
    - weight: 8
      description: "Part 2: char** of 10 strings with strncpy"
      preemerging: "The structure is not built"
      beginning: "Only some strings are initialized"
      progressing: "The strings print but one is not terminated or freed"
      proficient: "A char** holds 10 char* of size 15, each set with strncpy and a null terminator, printed with printf and freed"
    - weight: 8
      description: "Part 3: sort using pointer arithmetic"
      preemerging: "The sort is missing or wrong"
      beginning: "The sort is correct for some inputs only"
      progressing: "The sort works but uses [] in places"
      proficient: "sort(int* a, int size) sorts a malloc'd array using *(x+3) style access, with no [] indexing, and gives correct results"
    - weight: 8
      description: "Part 4: sort a linked list by swapping nodes"
      preemerging: "The sort is missing or wrong"
      beginning: "The list sorts only for some inputs"
      progressing: "The list sorts but by swapping values"
      proficient: "The linked list of ListNode structs is sorted by relinking nodes, not by swapping the data, and is freed"
    - weight: 8
      description: "Part 5: realloc array with add, remove, and get"
      preemerging: "The array functions are missing"
      beginning: "One function works"
      progressing: "Two of three functions work"
      proficient: "add, remove, and get work on an array that grows by one with realloc, with a NULL check on realloc"
    - weight: 4
      description: "Part 5: timing growth by one"
      preemerging: "No timing is done"
      beginning: "The timing is described but not shown"
      progressing: "The timing is done but with fewer elements"
      proficient: "Adding 100,000 or more elements is timed with grow-by-one and the time is recorded"
    - weight: 4
      description: "Part 5: timing doubling"
      preemerging: "No doubling is done"
      beginning: "Doubling is added but not timed"
      progressing: "Doubling works but the comparison is thin"
      proficient: "An if statement selects doubling or growth by one, the doubling version is timed, and the times are compared"
    - weight: 4
      description: "Part 5: observation"
      preemerging: "No observation is given"
      beginning: "The observation restates the numbers"
      progressing: "The explanation is correct but vague"
      proficient: "The readme explains why doubling is faster in terms of how often realloc copies the array"
    - weight: 4
      description: "Part 6: program around copy_from_kernel"
      preemerging: "The program is missing"
      beginning: "The function is called but not set up to show a leak"
      progressing: "The program works but the patterns are the same"
      proficient: "The program fills kbuf and a secret array with different patterns and calls copy_from_kernel with len 64"
    - weight: 4
      description: "Part 6: demonstrate the negative len bug"
      preemerging: "The bug is not demonstrated"
      beginning: "The negative call is made but not observed"
      progressing: "The bug is shown but the evidence is not recorded"
      proficient: "Calling with len = -1 passes the check and shows the over-read (leaked secret bytes, a crash, or a sanitizer report)"
    - weight: 4
      description: "Part 6: trace and explanation"
      preemerging: "No explanation is given"
      beginning: "The explanation is partly wrong"
      progressing: "The explanation is right but omits the bit pattern"
      proficient: "The readme traces len > max for negative len, what memcpy receives, and why -1 as int becomes a huge size_t in two's complement"
    - weight: 4
      description: "Part 6: fix the function"
      preemerging: "The bug is not fixed"
      beginning: "The fix works for some inputs only"
      progressing: "The fix works but the explanation is thin"
      proficient: "The function is fixed (for example, size_t types and a check for negative values) and the fix is tested and explained"
    - weight: 4
      description: "Makefile builds and runs"
      preemerging: "There is no Makefile"
      beginning: "The Makefile is incomplete"
      progressing: "The Makefile needs a manual step"
      proficient: "The Makefile compiles and runs the program(s) and works on a clean copy"
    - weight: 4
      description: "Unit tests"
      preemerging: "There are no tests"
      beginning: "One test exists"
      progressing: "Tests exist for some functions"
      proficient: "Each function has an assert test (for sort: sorted, reverse-sorted, and one element), and a make test target runs them"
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
      proficient: "Submitted once in Canvas, with C source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Each function has a comment on its inputs, outputs, and memory ownership, and the readme describes your solution, how to build and run it, the timing results, and the signed versus unsigned explanation; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s) for all six parts, the Makefile, the tests, and the readme with the timing results and the bug explanation"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, sanitizer or valgrind logs, IDE or OS files, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Each of the six parts is its own function or file, in order, with allocation and free kept close together"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"

  readings:
    - rlink: https://www.cs.colby.edu/maxwell/courses/tutorials/maketutor/
      rtitle: Makefile Tutorial by Bruce A. Maxwell
    - rlink: https://www.tutorialspoint.com/cprogramming/index.htm
      rtitle: C Programming Tutorial
    - rlink: https://cplusplus.com/reference/cstring/strncpy/
      rtitle: "<code>strncpy</code> Reference"
    - rlink: https://www.learn-c.org/en/Linked_lists
      rtitle: "Linked Lists in C"
    - rlink: https://makefiletutorial.com/
      rtitle: Makefile Tutorial by Example
    - rlink: https://www.gnu.org/software/make/manual/html_node/Introduction.html
      rtitle: "GNU Make Manual: Introduction"
    - rlink: https://www.gnu.org/software/libc/manual/html_node/Consistency-Checking.html
      rtitle: "Unit Testing in C with <code>assert.h</code>"
    - rlink: https://www.youtube.com/watch?v=14q9KLkbRT8
      rtitle: "Video: Every Developer Should Know This Type Of Bug (signed/unsigned size bug)"

tags:
  - programming
  - c
  - pointers

---

## What to Do

You may write six functions or six programs. Start with parts 1 and 2, where each step is spelled out, and give parts 3 to 6 more of your own design.

### Why Allocate on the Heap?

A variable on the stack needs a size that is known when you write the code. A phone book does not have one: the number of entries depends on user input or on a file. At run time you decide the size, and *then* allocate the array. Dynamic data structures such as linked lists and vectors come from this idea. Java's `ArrayList` does it for you: when it fills up, it allocates a bigger array and copies itself over. In part 5 you build that yourself.

`malloc` gets memory from the heap and returns its address. It returns `NULL` if it fails, so check for that and exit. You must `free` what you allocate.

<!-- run: id=cs274-assignment-cprogrammingpointers-1 viz=c -->
```c
#include <stdlib.h>
#include <stdio.h>

int main(void) {
    // malloc's 1 integer, casts the return value to a pointer to the array (int*), and assigns it to x
    int* x = (int*) malloc(1 * sizeof(int));

    if(x == NULL) {
        perror("Error allocating array x"); // perror is like printf but also prints the error message
    }
    
    *x = 5;
    
    printf("%d\n", *x);
    
    free(x); // it is up to you to de-allocate all variables you allocate
}
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-assignment-cprogrammingpointers-1) <!-- code-viz link -->

A larger size makes an array:

<!-- run: id=cs274-assignment-cprogrammingpointers-2 viz=c -->
```c
#include <stdlib.h>
#include <stdio.h>

int main(void) {
    // malloc's 5 integers
    int* x = (int*) malloc(5 * sizeof(int));

    if(x == NULL) {
        perror("Error allocating array x"); // perror is like printf but also prints the error message
    }
    
    x[0] = 6;
    x[1] = 7;
    
    printf("%d\n", x[0]);
    
    free(x);
}
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-assignment-cprogrammingpointers-2) <!-- code-viz link -->

### The Six Parts

1. Define an `int*` and create an array of 10 integers with `malloc()`. Assign values, print them, and `free()` the array.
2. Using `malloc`, create a `char**` that holds 10 `char*`'s.
   - In a loop, give each one a char array of size 15.
   - Copy a word of your choice into each with `strncpy` (do not forget the null terminator `\0`).
   - Print each with `printf("%s", charptr)`.
3. Write a function `sort()` that takes an `int* a` and an `int size` and sorts the array. Use any sorting algorithm, but create the array with `malloc`, and compute each access yourself: `*(x+3)`, not `x[3]`.
4. Change the sort to take a linked list of structs you create (an `int data` and a `struct ListNode*`). Swap the nodes themselves, not just the values inside them.
5. Using `malloc` and `realloc`, create an array of initial size `n` with `add()`, `remove()` and `get()` functions.
   - When you add past the end, reallocate so the array has one more element. Time adding 100000 elements (or more).
   - Then change the program to double the size instead. Keep both versions, and choose between them with an `if` so you do not lose the first. Time it again. What do you observe?
6. **Signed versus unsigned sizes: confirm a real vulnerability.** Every size you used above was an `int`. The C library uses `size_t`, an *unsigned* type, for the sizes of `malloc`, `memcpy` and `strncpy`. Here is why, in a simplified version of a real bug in the FreeBSD kernel. Watch the short video first:

   <iframe width="560" height="315" src="https://www.youtube.com/embed/14q9KLkbRT8" title="Every Developer Should Know This Type Of Bug" frameborder="0" allowfullscreen></iframe>

   The kernel lets a user program copy *at most* some number of bytes out of a fixed 1 KB buffer. A simplified version of the safeguard:

   ```c
   #include <string.h>

   char kbuf[1024];   // the only region the user is allowed to read

   void copy_from_kernel(void* dst, int len) {
       int max = sizeof(kbuf);                    // 1024, kept in a signed int
       int safe_len = (len > max) ? max : len;    // "never copy more than 1024"
       memcpy(dst, kbuf, safe_len);               // but memcpy's size is a size_t (unsigned)
   }
   ```

   - Build a small program around this function. Fill `kbuf` with a known pattern and put a second array, `secret`, right after it with a different pattern, so you can tell when a copy runs past the end.
   - Call it with a sensible `len` such as `64` and confirm it works. Then **call it with a negative `len`, such as `-1`.** Print `safe_len` and see how many bytes get copied. Running under `valgrind`, or compiling with `-fsanitize=address`, makes the over-read obvious. Without them you will see the `secret` bytes or a crash.
   - **Trace what happens to the `len > max` check when `len` is negative, and what value `memcpy` receives as its size.**
   - In your readme, **explain why it is unsafe to declare a size as `int` instead of `size_t`.** Use the two's complement pattern of `-1` and what that same pattern means as an unsigned `size_t` (recall the number systems material). Then fix the function so the bug cannot happen, and explain why the fix works.

   *Hint: `sizeof` already returns a `size_t`. Change `int max` to `size_t max` and rerun the negative test. The comparison changes. Is that alone a complete fix?*

### Testing

Write a small test for each function as you go, using `assert` from `assert.h`. For `sort()`, an already sorted array, a reversed array and a one-element array catch most pointer mistakes. Add a `make test` target to your Makefile that builds and runs the tests. Part 6's test is a negative one: your fixed `copy_from_kernel` should refuse or clamp a negative length, not copy `SIZE_MAX` bytes.

## Quick Check (part 3)

A checker script compiles your file with a small test main that calls `sort(int*, int)` on the array `{5, 2, 9, 1, 7, 3, 5}` and checks that it prints `1 2 3 5 5 7 9`. Save [cprogrammingpointers_sort_check.py]({{ site.baseurl }}/files/tests/cprogrammingpointers_sort_check.py) beside your `.c` file and run:

```
python3 cprogrammingpointers_sort_check.py your_file.c
```

It needs a C compiler (`cc` or `gcc`). If your file has its own `main`, the check renames it while it compiles, so the function and program forms both work. It prints `ok` or `FAIL` and never changes your file.

## What to Turn In

Upload one zip file to Canvas with:

- the C source for all six parts, and your tests
- a file named `Makefile`
- a readme (text, Markdown or PDF) with your solution description, how to build and run, your timing results, and your explanation of the signed versus unsigned bug

Name the other files clearly and use one convention throughout. Leave out compiled binaries, object files, valgrind or sanitizer logs, IDE or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- Every `malloc` has a `NULL` check and a matching `free`. Run `valgrind` or build with `-fsanitize=address` and look for leaks and bad accesses.
- `sort()` passes the sorted, reversed and one-element tests, and uses `*(x+i)` for every access.
- Your readme gives the time for adding 100000 elements both ways, and a sentence on the difference.
- A negative `len` copies nothing, or is clamped, in your fixed function.
- `make` and `make test` work in a fresh copy of the folder.
