---
layout: assignment
permalink: /Labs/BitwiseLogic
title: "CS274: Computer Architecture - Bitwise Logical Operators"


info:
  coursenum: CS274
  points: 100
  goals:
    - To manipulate bitwise variables in the C programming language
    - To write and use a Makefile    

  rubric:
    - weight: 10
      description: "Equality using xor"
      preemerging: "No equality test is written"
      beginning: "The code compares with == instead of the xor method"
      progressing: "The test works for most pairs but mishandles one case (for example, negative numbers)"
      proficient: "A function compares two integers by xor-ing them and inverting the result, and reports equal exactly when the result is zero, for equal and unequal pairs"
    - weight: 10
      description: "Sign test using the sign bit"
      preemerging: "No sign test is written"
      beginning: "The sign is found by comparing with < 0 instead of by bit extraction"
      progressing: "The sign is right except for 0 or the most negative value"
      proficient: "The program extracts the sign bit by shifting right 31 and ANDing with 1, and reports negative or non-negative correctly, including 0"
    - weight: 10
      description: "AND from OR and NOT (DeMorgan)"
      preemerging: "No DeMorgan version is written"
      beginning: "The DeMorgan form uses an extra operator, or gives wrong results for some inputs"
      progressing: "The DeMorgan form is correct but the match is not shown"
      proficient: "a & b is computed as ~(~a | ~b), and the program shows both results match"
    - weight: 8
      description: "IP address and netmask input"
      preemerging: "The address and mask are hard-coded"
      beginning: "Input works only for a fixed address or mask"
      progressing: "Input works but a bad octet or mask is not rejected"
      proficient: "The program reads the four octets and a netmask from 1 to 31 and rejects out-of-range input"
    - weight: 10
      description: "Packing the octets and building the mask"
      preemerging: "The program does not build a mask"
      beginning: "The mask is correct only for multiples of 8"
      progressing: "The mask is right for most masks but wrong for one value of n"
      proficient: "The octets are combined with shifts and ORs into a 32-bit unsigned value, and the mask is built from the netmask (0xFFFFFFFF << (32 - n) or a shift-in loop)"
    - weight: 10
      description: "Network and host addresses"
      preemerging: "The network or host address is not computed"
      beginning: "The program works octet by octet and fails when the mask splits an octet"
      progressing: "The /24 example is correct but the mask inside an octet (/20) is wrong"
      proficient: "The network address is value & mask and the host part is value & ~mask, both correct for 192.168.1.12/24 and for 172.16.44.9/20"
    - weight: 8
      description: "Dotted output using shifts and masks"
      preemerging: "Nothing is printed"
      beginning: "The output prints raw integers instead of dotted form"
      progressing: "The output is correct for the examples but an octet prints larger than 255 in another case"
      proficient: "The network address is printed in dotted form using (x >> n) & 0xFF for each octet, and the host address is printed as a decimal integer"
    - weight: 8
      description: "Unsigned types and operator precedence"
      preemerging: "The program fails for large addresses"
      beginning: "Signed types cause wrong results for addresses over 127.x.x.x"
      progressing: "Types and precedence are correct except for one expression"
      proficient: "unsigned int is used for the address and mask, and comparisons such as (x & mask) == 0 are parenthesized, so addresses with a first octet of 128 or more work"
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
      proficient: "Submitted as a single submission in Canvas, using C source, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the comments and the readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "Each task has a comment naming its method (xor, sign bit, DeMorgan, mask), and the readme explains how to build and run it and shows sample runs for the two worked examples; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the C source file, the Makefile, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no the compiled executable, object files, editor or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The four tasks appear in order in the file (or in functions called from main), each in its own function with a clear header"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently (including a file named Makefile where the assignment calls for one)"

  readings:
    - rlink: ../Activities/Circuits
      rtitle: Circuits Activity
    - rlink: https://www.tutorialspoint.com/cprogramming/c_bitwise_operators.htm
      rtitle: Bitwise Operators in C
    - rlink: https://www.cs.colby.edu/maxwell/courses/tutorials/maketutor/
      rtitle: Makefile Tutorial by Bruce A. Maxwell      

tags:
  - logic

---

### Overview: Bitwise Operations

Consider the following C program, which computes bitwise logical operations:

<!-- run: id=cs274-lab-bitwiselogic-1 viz=c -->
```c
#include <stdio.h>

// https://www.codegrepper.com/profile/yasha
void print_bin(unsigned int value)
{
    for (int i = 31; i >= 0; i--)
        printf("%d", (value & (1 << i)) >> i );
    putc('\n', stdout);
}

int main(void) {
  int a = 0xaa;
  int b = 0x55;

  printf("%d: ", a);
  print_bin(a);
  
  printf("%d: ", b);
  print_bin(b);

  print_bin(a & b); // and
  print_bin(a | b); // or
  print_bin(a ^ b); // xor 
  print_bin(~a); // not: note that the upper bits are assumed to be 0, and will be flipped!

  int c = 2;
  printf("%d: ", (c << 1)); // shift left
  print_bin(c << 1);

  printf("%d: ", (c >> 1)); // shift right
  print_bin(c >> 1);
}
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-lab-bitwiselogic-1) <!-- code-viz link -->

In this lab, you will use combinations of these operations to compute several logical bitwise operations on variables that you can set.

### What to Do

Write a C program to compute the following using bitwise operators, and submit this program along with a makefile that compiles and runs your code.

1. Take two integer variable values and determine if they are equal by computing the `xor` of one value with the other.  The xor will produce a 1 in the bit positions that are the same, and a 0 in the ones that are not.  Invert this, and check if the value is equal to 0.  If so, the values are the same.

2. Check if a number is negative or positive by extracting only its sign bit (the 32nd bit for a 32-bit integer).  If it is a 1, the value is negative, and it is positive or 0 if the most significant bit is 0.  (hint: if you shift the value right 31 times, you'll get the first bit of that value duplicated in all 32 places; you can AND this value with 1 to obtain the single bit, and compare that to 0 or 1).

3. Compute the bitwise AND of two variables using the `&` operator.  Now, use deMorgan's law to compute the bitwise AND using only the OR (`|`) and NOT (`~`) operators.  The formula is `A AND B = NOT (NOT A OR NOT B)`.

4. Computer network addresses are given in the form 255.255.255.255, which is four octets of 8 bit values (from 0 to 255).  Some of these bits correspond to the network address, and some correspond to the specific computer address.  The number of bits used in the network portion of the address is known as the netmask.  For example, the address 192.168.1.12/24 indicates that the first 24 bits of the address (192.168.1) represent the network address, and the remaining 8 (32-24) bits represent the computer address (12).  

Write a program to input an IP address and a netmask, and print out the decimal values of the network address and the computer address using the bitwise logical operators.  (hint: if you AND 24 1's and 8 0's with a value, you'll get the first 24 bits of that value).  To determine an integer value of an IP address, convert each decimal octet to an 8-bit binary value (for example, 192, 168, 1, and 12).  Append these values together.  The netmask can be an integer value between 1 and 31.  One challenge here is writing a loop that generates a bit sequence of, say, 24 bits (for a 24-bit netmask).  Consider a loop that computes the bitwise OR of a value with 1.  That shifts in a 1 in the least significant digit place.  Then, shift this value left by 1.  Repeat, and you've shifted in as many 1 bits as you like! 

To extract the octets from a 32-bit IP address (i.e., the decimal IP address numbers), you can AND the IP address with 255 (0xFF) to obtain the least significant octet.  You can AND it with 0xFF00 to get the next least significant octet, but be sure to shift it right to get rid of the eight 0 bits on the right that result from performing and AND with 0x00.  Repeat for the other two octets!

### Worked Example: Netmasks and the AND Mask

Let's decompose the address `192.168.1.12/24` end-to-end, one micro-step at a time, so you can see every intermediate value.  Work through this by hand before you write any code!

1. **Convert each octet to 8-bit binary:**

    ```
    192 = 1100 0000  (0xC0)
    168 = 1010 1000  (0xA8)
      1 = 0000 0001  (0x01)
     12 = 0000 1100  (0x0C)
    ```

2. **Assemble the four octets into one 32-bit value.**  The first octet is the most significant byte:

    ```
    1100 0000  1010 1000  0000 0001  0000 1100
    = 0xC0A8010C
    ```

3. **Build the /24 mask by shifting.**  A /24 netmask means the first 24 bits are 1's and the last 32 &minus; 24 = 8 bits are 0's.  Start with all 32 bits set (`0xFFFFFFFF`) and shift left by 8; the shift pushes 8 zeros in from the right:

    ```
    0xFFFFFFFF << 8  =  0xFFFFFF00
    = 1111 1111  1111 1111  1111 1111  0000 0000
    ```

    In general, the mask for a netmask of `n` bits is `0xFFFFFFFF << (32 - n)`.

4. **AND the address with the mask** to get the network address.  Line the bits up and AND each column (a bit survives only where the mask has a 1):

    ```
      1100 0000  1010 1000  0000 0001  0000 1100   (0xC0A8010C = 192.168.1.12)
    & 1111 1111  1111 1111  1111 1111  0000 0000   (0xFFFFFF00 = /24 mask)
    -----------------------------------------------
      1100 0000  1010 1000  0000 0001  0000 0000   (0xC0A80100)
    ```

    Converting each octet of `0xC0A80100` back to decimal gives the **network address**: `192.168.1.0`.

5. **Find the host (computer) part by inverting the mask.**  `~mask` flips every bit, so `~0xFFFFFF00 = 0x000000FF` -- 1's exactly where the *host* bits are:

    ```
      1100 0000  1010 1000  0000 0001  0000 1100   (0xC0A8010C)
    & 0000 0000  0000 0000  0000 0000  1111 1111   (~mask = 0x000000FF)
    -----------------------------------------------
      0000 0000  0000 0000  0000 0000  0000 1100   (0x0000000C = 12)
    ```

    The **host address** is `12`, just as we expected from `192.168.1.12/24`.

#### A Second Example: A Mask That Splits an Octet

Netmasks are not always a multiple of 8, so the dividing line can fall *inside* an octet.  Consider `172.16.44.9/20`:

```
172 = 1010 1100 (0xAC)     16 = 0001 0000 (0x10)
 44 = 0010 1100 (0x2C)      9 = 0000 1001 (0x09)

Address: 1010 1100  0001 0000  0010 1100  0000 1001  = 0xAC102C09

/20 mask = 0xFFFFFFFF << (32 - 20) = 0xFFFFFFFF << 12 = 0xFFFFF000
         = 1111 1111  1111 1111  1111 0000  0000 0000

  1010 1100  0001 0000  0010 1100  0000 1001   (0xAC102C09 = 172.16.44.9)
& 1111 1111  1111 1111  1111 0000  0000 0000   (0xFFFFF000 = /20 mask)
------------------------------------------------
  1010 1100  0001 0000  0010 0000  0000 0000   (0xAC102000 = 172.16.32.0)

Host part = addr & ~mask = 0xAC102C09 & 0x00000FFF = 0xC09 = 3081
```

Notice what happened to the third octet: the mask keeps only its top 4 bits, so `44` (`0010 1100`) becomes `32` (`0010 0000`).  The network address is `172.16.32.0`, and the host number is `3081` -- the low 12 bits, which span *parts of two octets*.  This is why your program must work on the whole 32-bit value rather than octet by octet!

#### Algorithm Sketch

Here is a plan for your program (guidance only -- the code is up to you):

1. Read the four octets of the IP address and the netmask value (1 to 31) from the user.
2. Pack the octets into a single 32-bit value with shifts and ORs: `value = (o1 << 24) | (o2 << 16) | (o3 << 8) | o4`.
3. Build the mask, either with `0xFFFFFFFF << (32 - n)` or with the shift-in-a-1 loop described above.
4. Compute the network address with `value & mask`, and the host address with `value & ~mask`.
5. Print the network address back out in dotted form by extracting each octet with a shift and an AND: for example, the first octet is `(network >> 24) & 0xFF`, the second is `(network >> 16) & 0xFF`, and so on.
6. Print the host address as a decimal integer.

#### Common Pitfalls

> **Watch out for these frequent mistakes:**
>
> - **Signed shifts and the high bit:** In C, right-shifting a *signed* `int` whose top bit is 1 (like `0xFFFFFFFF`, or any address starting with an octet of 128 or more) may shift in copies of the sign bit rather than zeros.  Declare your address and mask variables as `unsigned int` to get the behavior you expect.
> - **Operator precedence:** In C, `==` binds *tighter* than `&`, so `x & mask == 0` actually means `x & (mask == 0)`!  Always parenthesize: `(x & mask) == 0`.
> - **Printing octets:** After shifting an octet down (for example, `value >> 16`), the bits of the *higher* octets are still there to its left.  Always mask with `0xFF` after the shift -- `(value >> 16) & 0xFF` -- or your "octet" can print as a number larger than 255.

## What to Turn In

- **Files:** your C source file with all four tasks, a `Makefile`, and a readme that explains how to build and run the program and shows sample runs for the two worked examples.
- **Where and format:** Upload one submission in Canvas, as a single zip file. The readme can be text, Markdown, or PDF.
- **Naming:** Name the build file `Makefile`. Name your other files clearly and use the same convention throughout. The page does not specify other file names.
- **Leave out:** the compiled executable, object files, editor or OS files, and old copies of your program, and no secrets, passwords, or personal data.
