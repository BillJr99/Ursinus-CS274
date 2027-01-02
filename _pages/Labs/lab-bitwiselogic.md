---
layout: assignment
permalink: /Labs/BitwiseLogic
title: "CS274: Computer Architecture - Bitwise Logical Operators"


info:
  purpose: "Bitwise operators work on the individual bits of a value, the way logic gates do. In this lab you use them to compare numbers, read a sign bit, build AND from OR and NOT, and split an IP address into its network and host parts. Along the way you write and use a Makefile."
  tilt:
    task: "Write one C program that does four bitwise tasks: test equality with xor, test the sign bit, compute AND with only OR and NOT, and split an IP address by its netmask. Add a Makefile and a readme."
    criteria: "I look for correct results for each task using bitwise operators, a Makefile that builds and runs, and sample runs for the two worked examples in your readme. The rubric below lists every item."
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
    - weight: 9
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
    - weight: 5
      description: "Submitted on time"
      preemerging: "Not submitted before it closes, 10 days after the due date."
      beginning: "Submitted two or more days late, before it closes. The 10% per day late penalty also applies."
      progressing: "Submitted up to one day late. The 10% late penalty also applies."
      proficient: "Submitted on or before the due date and time."
    - weight: 3
      description: "Submission logistics"
      preemerging: "You did not submit where the assignment says (for example, you emailed it or shared a link nobody can open), or the submission cannot be opened"
      beginning: "You submitted in the right place, but several details are off, or the grader had to ask you to fix a file or a link"
      progressing: "You submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a duplicate submission, or a missing team member name"
      proficient: "Submitted once in Canvas, with C source, a Makefile, and a readme; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "The documentation is thin: the comments and the readme mostly restate the code or the task, and a reader would have to guess how to build and run your work"
      progressing: "The documentation covers most of what the assignment asks (the comments and the readme), but it leaves out one expected item or one step needed to build and run your work"
      proficient: "Each task has a comment naming its method (xor, sign bit, DeMorgan, mask), and the readme explains how to build and run it and shows sample runs for the two worked examples; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the C source file, the Makefile, and the readme"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no the compiled executable, object files, editor or OS files, or old copies of the program, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The four tasks appear in order in the file (or in functions called from main), each in its own function with a clear header"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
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

## What to Do

Plan on a first pass of an hour or two, and more for the IP address task. First read this C program, which prints values in binary and computes each bitwise operation. Run it and compare each line of output with the operation that made it.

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

Now write a C program, with a `Makefile` that compiles and runs it, that does these four tasks with bitwise operators:

1. **Equality.** Take two integers and compute `a ^ b`. The xor has a 1 where the bits differ and a 0 where they match. Invert it with `~`, and the result is all 1's exactly when the values are equal. Check that.
2. **Sign.** The top bit of a 32-bit integer is its sign: 1 means negative, and 0 means zero or positive. Shift the value right 31 places, which copies that bit into every position, then AND with 1 to keep one bit.
3. **AND from OR and NOT.** First compute `a & b`. Then compute it again with only `|` and `~`, using De Morgan's law: `A AND B = NOT (NOT A OR NOT B)`. The two answers should match.
4. **Network and host.** An address such as `192.168.1.12/24` has four octets of 8 bits each. The number after the slash is the netmask: how many leading bits name the network (here `192.168.1`), with the rest (here `12`) naming the computer. Write a program that reads an IP address and a netmask from 1 to 31 and prints the network address (in dotted decimal) and the host address (as a decimal number).

For task 4, follow the worked examples below by hand before you write any code.

### Worked Example: Netmasks and the AND Mask

Take `192.168.1.12/24`.

**Step 1.** Write each octet in binary:

```
192 = 1100 0000  (0xC0)
168 = 1010 1000  (0xA8)
  1 = 0000 0001  (0x01)
 12 = 0000 1100  (0x0C)
```

**Step 2.** Join them into one 32-bit value, with the first octet as the most significant byte:

```
1100 0000  1010 1000  0000 0001  0000 1100
= 0xC0A8010C
```

**Step 3.** Build the mask. A /24 mask has 24 leading 1's and 32 - 24 = 8 trailing 0's. Start with all 32 bits set and shift left by 8:

```
0xFFFFFFFF << 8  =  0xFFFFFF00
= 1111 1111  1111 1111  1111 1111  0000 0000
```

In general, the mask for `n` bits is `0xFFFFFFFF << (32 - n)`. A loop that ORs in a 1 and shifts left builds the same mask, one bit at a time.

**Step 4.** AND the address with the mask to get the network address. A bit survives only where the mask has a 1:

```
  1100 0000  1010 1000  0000 0001  0000 1100   (0xC0A8010C = 192.168.1.12)
& 1111 1111  1111 1111  1111 1111  0000 0000   (0xFFFFFF00 = /24 mask)
-----------------------------------------------
  1100 0000  1010 1000  0000 0001  0000 0000   (0xC0A80100)
```

Converting `0xC0A80100` back to decimal octets gives the **network address**, `192.168.1.0`.

**Step 5.** Invert the mask to get the host part: `~0xFFFFFF00 = 0x000000FF`, which has 1's exactly where the host bits are.

```
  1100 0000  1010 1000  0000 0001  0000 1100   (0xC0A8010C)
& 0000 0000  0000 0000  0000 0000  1111 1111   (~mask = 0x000000FF)
-----------------------------------------------
  0000 0000  0000 0000  0000 0000  0000 1100   (0x0000000C = 12)
```

The **host address** is `12`, as expected.

### A Second Example: A Mask That Splits an Octet

Netmasks are not always a multiple of 8, so the dividing line can fall inside an octet. Take `172.16.44.9/20`:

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

The mask keeps only the top 4 bits of the third octet, so `44` (`0010 1100`) becomes `32` (`0010 0000`). The network address is `172.16.32.0`, and the host number is `3081`: the low 12 bits, which cover parts of two octets. This is why your program must work on the whole 32-bit value, not octet by octet.

### Plan for Task 4

1. Read the four octets and the netmask.
2. Pack the octets into one value: `value = (o1 << 24) | (o2 << 16) | (o3 << 8) | o4`.
3. Build the mask with `0xFFFFFFFF << (32 - n)`.
4. The network address is `value & mask`, and the host address is `value & ~mask`.
5. Print the network address by pulling out each octet with a shift and an AND. The first octet is `(network >> 24) & 0xFF`, the second is `(network >> 16) & 0xFF`, and so on.
6. Print the host address as a decimal number.

### Common Mistakes

- **Signed shifts.** Right-shifting a signed `int` whose top bit is 1 (any address starting with 128 or more) may shift in copies of the sign bit. Use `unsigned int` for the address and the mask.
- **Precedence.** In C, `==` binds tighter than `&`, so `x & mask == 0` means `x & (mask == 0)`. Write `(x & mask) == 0`.
- **Printing octets.** After `value >> 16`, the higher octets are still there. Mask with `0xFF`, as in `(value >> 16) & 0xFF`, or an octet can print as more than 255.

## Quick Check

Optional. A checker script compiles your program and runs it on the two worked examples, then checks the network and host addresses it prints. Save [bitwiselogic_check.py]({{ site.baseurl }}/files/tests/bitwiselogic_check.py) beside your `.c` file and run:

```
python3 bitwiselogic_check.py your_program.c
```

It needs a C compiler (`cc` or `gcc`). Your program reads `a b` on the first line, then `o1.o2.o3.o4 n` on the second, as the lab describes. It prints `ok` for each example it passes and `FAIL` for each one it does not, and never changes your file. If your program reads its input or prints its answers differently, edit the two adapter functions at the top of the checker (`start` and `read`); the defaults are the convention used here.

## What to Turn In

Upload one zip file to Canvas with:

- your C source file with all four tasks
- a file named `Makefile`
- a readme (text, Markdown or PDF) that explains how to build and run the program and shows sample runs for the two worked examples

Name the other files clearly and use one convention throughout. Leave out the compiled program, object files, editor or operating system files, old copies, and anything secret or personal.

## How It Is Graded

The rubric at the bottom of this page has one row for each task, the Makefile and the sample runs, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit.

## Self-Check

- `192.168.1.12/24` gives network `192.168.1.0` and host `12`.
- `172.16.44.9/20` gives network `172.16.32.0` and host `3081`.
- Equal values pass task 1, and `5` and `6` do not.
- Task 3 gives the same answer both ways for several pairs.
- `make` works in a fresh copy of the folder.
