<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-virtualmemory3.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Virtual Memory: Mapping the MIPS Address Space

Last time we used a record player to think about programs sharing memory. Now we look at a real MIPS program and ask where each piece lands.

**By the end of today you can:**

- Say which region of memory holds a program's code, data and stack
- Read an address out of a memory dump
- Explain why every program needs the same layout

<details><summary>Speaker notes</summary>

We use the same simulator view you used in the MIPS intro lab. Have the simulator open if you want to follow along on your own laptop.

</details>

## The Program

This C program adds two numbers. Below it is the MIPS version we will map:

```c
#include <stdio.h>

void main() {
    int sum = 5 + 2;
    printf("Five plus two is: %d", sum);
}
```

<!-- run: id=cs274-activity-virtualmemory3-1 viz=mips -->
```
.data 
str1: .asciiz "Five plus two is: "

.text
main:
    # Make room on the stack
    sub $sp, $sp, 4 
    
    # Load the values 5 and 2 and add them together
    li $t0, 5
    li $t1, 2
    add $t2, $t0, $t1

    # Store the result on the stack
    sw $t2, 0($sp)

    # Print the string at the address specified by str1
    li $v0, 4
    la $a0, str1
    syscall
 
    # Print the sum from the stack
    li $v0, 1
    lw $a0, 0($sp)
    syscall

    # Pop the stack back to the way we found it
    add $sp, $sp, 4
    
    # ... and quit!
    li $v0, 10
    syscall        
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-virtualmemory3-1)

**Do:** Find the three places this program touches memory: the string, the stack and the instructions.

<details><summary>Speaker notes</summary>

Walk the program top to bottom without running it. Ask where `sub $sp, $sp, 4` is pointing us, and tell them to hold that thought for the next slide.

</details>

## The Memory Layout

![A MIPS program running with its memory laid out across its various segments.](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/activity-virtualmemory/sum-mem.png)

![A snippet of MIPS code for the program that generated this memory layout.](https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/images/activity-virtualmemory/sum-prog.png)

**Discuss:** What address contains the value 7 from the program above? In what region of memory is this value 7 located?

**Do:** Circle the value 7 on the memory picture and read off its address.

<details><summary>Speaker notes</summary>

Let teams find it themselves. The skill is reading a hexadecimal address off a dump, which you practiced in the number systems lab.

</details>

## Strings and Code

**Discuss:** What address contains the string "Five plus two is" and in what region is this located? What addresses contain code, and in what region are these lines of code stored?

**Do:** Match each of the three regions on the picture to a line of the program.

<details><summary>Speaker notes</summary>

Point back to the memory map sketch from the MIPS intro lab. The text segment starts at `0x00400000` and the static data at `0x10010000`, so the answers should fall near those.

</details>

## Two Programs at Once

**Discuss:** What would happen to our memory layout if you wanted to load and run another program?

**Discuss:** Why is it important to have a consistent memory layout for each program we compile? In other words, why not just randomize where things go in our program so that it is less likely that programs interfere with one another?

**Do:** Write one sentence that answers each question, and share it with the next team.

<details><summary>Speaker notes</summary>

This is the question the unit builds to. Do not answer it yet. Collect answers, and say that the next deck gives us a tool, an offset added to every address, that lets every program keep the same layout.

</details>
