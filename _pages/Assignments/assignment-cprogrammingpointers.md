---
layout: assignment
permalink: /Assignments/Programming/CProgrammingPointers
title: "CS274: Computer Architecture - C Programming and Pointers"


info:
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
      proficient: "Submitted as a single submission in Canvas, using C source files, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each function has a comment on its inputs, outputs, and memory ownership, and the readme describes your solution, how to build and run it, the timing results, and the signed versus unsigned explanation; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the source file(s) for all six parts, the Makefile, the tests, and the readme with the timing results and the bug explanation"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled binaries, object files, sanitizer or valgrind logs, IDE or OS files, or old copies, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "Each of the six parts is its own function or file, in order, with allocation and free kept close together"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

### Purpose

This assignment builds the C and pointer skills that let you see memory the way the hardware does: as addresses you allocate, dereference, and release yourself.  Dynamic allocation, pointer arithmetic, and node-based structures are exactly the mechanisms we will revisit when we study how the stack, heap, and caches behave, and the timing experiment in part 5 previews how memory behavior drives performance.

In this assignment, you will practice allocating memory dynamically on the heap, and then access the variables you allocate through the pointers they return.

This approach is useful over stack-based compile-time variable allocations because you don't need to know the size of your variables when you write your code.  For example, if you are creating an array to hold a phone book, you don't know when writing and compiling your code how many phone numbers you will store.  This might be based on user input, or the size of a file that you read from disk.  At runtime, you can make this determination, and *then* allocate the array with the correct size.  It is this idea that gives rise to dynamic data structures like linked lists and vectors.

If you program in Java, you may be familiar with the `ArrayList`, which seems to allow you to create an array at compile time, but grow it at runtime.  In fact, it's doing this dynamic memory allocation and re-allocation for you!  When the array gets too large to fit in the space allocated for it, it allocates new, larger memory, and copies itself to the new location for subsequent use.  In this assignment, you'll create a data structure similar to the `ArrayList` and experience how this works.

The `malloc` function creates memory on the heap, and returns to you the address of the variable or start of the array.  It returns `NULL` if it fails (for example, due to being out of memory), so be sure to check (and exit) if your variable is equal to `NULL`!  For example:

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

You can declare an array by calling `malloc` with a larger size parameter:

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

### Task

Write a program with 6 functions, or 6 different programs, to accomplish each of the below functionality.  When finished, create a Makefile that compiles and runs the program(s).

1. Define an `int*` pointer variable, and create an array of 10 integers using `malloc()`.  Then, assign values to that array, print their values, and `free()` the integers.

2. Using `malloc`, create a `char**` pointer that contains 10 `char*`'s.  
    * In a loop, initialize each of the 10 `char*`'s in a loop to a char array (a `char*`) of size 15
    * Initialize each to a word of your choice using the `strncpy` function (don't forget the null terminator \0).
    * Print each one to the screen using `printf("%s", charptr)`.
    
3. Write a function `sort()` that takes in an `int* a` and `int size`, and sorts the array using pointer arithmetic.  You may select and use any sorting algorithm that you like, but your array must be created using `malloc`.  Array accesses must be manually computed, that is: `*(x+3)` instead of `x[3]`.

4. Modify the sort program you just created to take in a linked list of structs that you create (with a `int data` element, and a `struct ListNode*`), and sort the linked list. Note that you should swap the actual nodes and not just the values within those nodes.

5. Finally, write a program that, using `malloc` and `realloc`, creates an array of initial size `n`.  
    * Write `add()`, `remove()` and `get()` functions for your array.  
    * When adding beyond the end of the array, reallocate space such that the array contains one more element.  
    * Time your program for adding 100000 elements (or more).  
    * Finally, modify the program such that it increases in size by a factor of 2 times the previous size (use an `if` statement to select between doubling and increasing by 1, so that you don't lost your previous work).  Time it again.  What do you observe?

6. **Signed vs. unsigned sizes: confirm a real vulnerability.**  Every size you passed above (`int size` in your `sort()`, the array lengths) was an `int`.  The C library never does this: `malloc`, `memcpy`, and `strncpy` all take their sizes as `size_t`, an *unsigned* type.  This part shows why, using a simplified version of a real bug found in the FreeBSD kernel.  Watch the short video below first:

    <iframe width="560" height="315" src="https://www.youtube.com/embed/14q9KLkbRT8" title="Every Developer Should Know This Type Of Bug" frameborder="0" allowfullscreen></iframe>

    The kernel lets a user program copy *at most* some number of bytes out of a fixed 1&nbsp;KB buffer, and must never copy more.  A simplified version of the safeguard:

    ```c
    #include <string.h>

    char kbuf[1024];   // the only region the user is allowed to read

    void copy_from_kernel(void* dst, int len) {
        int max = sizeof(kbuf);                    // 1024, kept in a signed int
        int safe_len = (len > max) ? max : len;    // "never copy more than 1024"
        memcpy(dst, kbuf, safe_len);               // but memcpy's size is a size_t (unsigned)
    }
    ```

    * Build a small program around this function.  Fill `kbuf` with a known pattern, and place a second array right after it (call it `secret`) filled with a *different* pattern, so you can tell if a copy ran past the end of `kbuf`.
    * Call `copy_from_kernel` with a sensible positive `len` (say `64`) and confirm it behaves.  Then **call it with a negative `len`, such as `-1`.**  Print `safe_len`, and observe how many bytes actually get copied (running under `valgrind` or with AddressSanitizer, `-fsanitize=address`, makes the over-read obvious; otherwise you will see the leaked `secret` bytes or a crash).
    * **Trace what happens to the `len > max` check when `len` is negative, and what value `memcpy` actually receives as its size.**  Confirm the bug: the "safe" length passes the check and is then reinterpreted as an enormous unsigned number.
    * In your readme, **explain why it is unsafe to declare a size as `int` instead of `size_t`.**  Reference the two's-complement bit pattern of `-1` and what that same pattern means when read as an unsigned `size_t` (recall the number-systems material).  Then fix the function so the bug cannot happen, and explain why your fix works.

    *Hint: `sizeof` already returns a `size_t`.  Try changing `int max` to `size_t max` and re-running your negative-length test -- note how the comparison's behavior changes, and decide whether that alone is a complete fix.*

### Testing Your Work

Write a small unit test for each function as you go -- a `sort()` test with an already-sorted array, a reverse-sorted array, and a one-element array will catch most pointer arithmetic bugs, and `assert` from `assert.h` is all you need (see the readings above).  Automate the build with your Makefile, and consider adding a `make test` target that compiles and runs your tests so that one command verifies everything before you submit.  Part 6's test is a *negative* one: your fixed `copy_from_kernel` should refuse (or safely clamp) a negative length instead of copying `SIZE_MAX` bytes.

## What to Turn In

- **Files:** the C source file(s) for all six parts, a `Makefile`, your tests, and a readme with your solution description, how to build and run it, your timing results, and your explanation of the signed versus unsigned bug.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** compiled binaries, object files, sanitizer or valgrind logs, IDE or OS files, and old copies of your work, and no secrets, passwords, or personal data.
