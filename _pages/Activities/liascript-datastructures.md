<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-datastructures.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Data Structures in MIPS

Strings, arrays and linked lists are all just bytes in memory. What changes is how we find the next element and how we know we have reached the end.

**By the end of today you can:**

- Model and manipulate strings using MIPS
- Explain the use of the null terminator when using strings
- Model and manipulate arrays using MIPS
- Model and manipulate linked lists using MIPS

<details><summary>Speaker notes</summary>

Three programs today, each a bit longer than the last. Keep the simulator open and step through each one. You will lean on loops, `lw` and `sw`, and the procedure rules from the last few sessions.

</details>

## Strings

<!-- run: id=cs274-activity-datastructures-1 viz=mips -->
```
    .text

    .globl main

main:
    la $t0, msg     # t0 = the address of the string
    
# for each character in the string (strings end with a 0 null terminator!)    
loop:
    # load the character (lb == load byte, similar to load word but 1 byte instead of 4)
    lb $t1, 0($t0)  
    
    # are we at the end of the string?
    beq $t1, $zero, finished 
    
    # if not, print the char
    li $v0, 11
    addi $a0, $t1, 0 # set a0 to the current character in t1
    syscall
    
    addi $t0, $t0, 1 # move to the next character in the string
    j loop           # and continue
    
finished:
    # exit
    li $v0, 10
    syscall

        .data
msg:    .asciiz "Hello, world!"  
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-datastructures-1)

**Discuss:** What is the difference between the `lb` instruction and the `lw` instruction?

**Do:** Run the program, and step through it to see `$t0` move through the string.

<details><summary>Speaker notes</summary>

Have teams follow `$t0` and `$t1` for the first three characters. Ask what unit the address moves by in this program, and why.

</details>

## Changing Case

**Discuss:** Look at the ASCII table. How do an uppercase letter and its lowercase partner differ?

**Do:** Modify this program to convert each character of a String to uppercase, and then to lowercase.

<details><summary>Speaker notes</summary>

Send teams to an ASCII table on their reference sheet. Tell them to decide what to do with characters that are not letters, such as the comma and the space, before they write code.

</details>

## Arrays

<!-- run: id=cs274-activity-datastructures-2 viz=mips -->
```
    .text

    .globl main

main:
    la $t0, arr     # t0 = the address of the array
    
    # set t1 to the value at the address size
    la $t1, size 
    lw $t1, 0($t1)
    
    # let t2 be i = 0
    li $t2, 0
    
    # let s0 be our sum
    li $s0, 0
    
# for each word in the array (strings end with a 0 null terminator!)    
loop:
    # are we at the end of the array? if i (t2) == size (t1), we are
    beq $t2, $t1, finished 
    
    # set the address to 4 * i + the base address of the array
    sll $t4, $t2, 2
    add $t3, $t0, $t4
    
    # load the word 
    lw $t5, 0($t3)  
    
    # and add it to our running sum
    add $s0, $s0, $t5
    
    addi $t2, $t2, 1 # i++
    j loop           # and continue
    
finished:
    # print the sum
    li $v0, 1
    addi $a0, $s0, 0 # set a0 to the sum in s0
    syscall
    
    # exit
    li $v0, 10
    syscall

        .data
arr:    .word 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
size:   .word 10   
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-datastructures-2)

**Discuss:**

- Now that you know what an array is, what is a string?
- What is the difference between a string and an array, in terms of its size and how it is terminated?
- Why was it necessary to multiply `i` by 4 before adding it to the base address of the array?

**Do:** Run the program, then change `size` to 5 and predict the sum before you run it.

<details><summary>Speaker notes</summary>

Compare the two loops side by side: how each one decides it is done, and how each one moves to the next element. Keep a table on the board with a column for each, and fill it in as teams answer.

</details>

## Linked Lists

<!-- run: id=cs274-activity-datastructures-3 viz=mips -->
```
        .text
    
        .globl main
    
main:
    # t1 is the address of the heap where our malloc'd linked list nodes will go
    la $t1, heap
    
    # Create a linked list node
    li $s0, 3               # value = 3
    addi $s1, $zero, 0      # next = null
    # store on the heap, data first, then the next pointer
    sw $s0, 0($t1)          
    sw $s1, 4($t1)
    
    # repeat for the second node
    li $s0, 2               # value = 2
    addi $s1, $t1, 0        # next = the base address of the heap (&heap), the location of the beginning of the first node
    # store on the heap, data first, then the next pointer
    sw $s0, 8($t1)          
    sw $s1, 12($t1)    

    # repeat for the third node
    li $s0, 1               # value = 2
    addi $s1, $t1, 8        # next = the base address of the heap (&heap) + 8, the location of the beginning of the second node
    # store on the heap, data first, then the next pointer
    sw $s0, 16($t1)          
    sw $s1, 20($t1)        
    
    # set the address of the beginning of the list (the third node we created)
    addi $a0, $t1, 16
    jal suml
    
    # set t0 to our answer from the return register (so we can overwrite v0 for the syscall)
    addi $t0, $v0, 0
    
    # print the sum
    li $v0, 1
    addi $a0, $t0, 0 # set a0 to the sum in t0 returned from the suml procedure as v0
    syscall

    # exit
    li $v0, 10
    syscall
    
suml:
    # save to the stack
    # since this function doesn't call any other procedures, saving ra isn't necessary, but good practice and good review!
    addi $sp, $sp, -16
    sw $ra, 0($sp)
    sw $s0, 4($sp)
    sw $s1, 8($sp)
    sw $s2, 12($sp)
    
    # set sum to 0
    li $s0, 0
    
    # set s1 to the address of the list
    addi $s1, $a0, 0
    
loop:    
    # traverse the list
    # if list is NULL, return
    beq $s1, $zero, finished
    
    # load the value from the list, which is the first position in each node
    lw $s2, 0($s1)
    
    # add the value to our running sum
    add $s0, $s0, $s2
    
    # load the next pointer into the current node pointer, which is the second position in each node
    # and repeat
    lw $s1, 4($s1)
    j loop
    
finished:
    addi $v0, $s0, 0 # set v0 to our result = s0

    # restore from the stack
    lw $ra, 0($sp)
    lw $s0, 4($sp)
    lw $s1, 8($sp)
    lw $s2, 12($sp)
    addi $sp, $sp, 16
    
    # return 
    jr $ra

        .data
heap:   .space 80
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-datastructures-3)

**Discuss:** In your own words, what is a linked list?

**Do:** Draw the three nodes and their arrows on paper before you run the program.

<details><summary>Speaker notes</summary>

Each node is two words: a value and a pointer to the next node. Have teams draw the nodes in the order the program creates them and then in the order the list is read. Ask which node `$a0` points to when we call `suml`.

</details>

## The List in Memory

The linked list from this program, drawn in memory. Each node is a value at offset 0 and a next pointer at offset 4, and the list reads 1 → 2 → 3:

```
heap base = &heap (say 0x10010000)

address        contents        meaning
-----------    ------------    -------------------------------
heap + 0       3               node C value
heap + 4       0               node C next = NULL (end of list)
heap + 8       2               node B value
heap + 12      heap + 0        node B next --> node C
heap + 16      1               node A value  (head of the list)
heap + 20      heap + 8        node A next --> node B

head = heap + 16:   [1 | *]-->[2 | *]-->[3 | NULL]
```

**Discuss:** Modify this program by adding and calling a function to find and return the address of the node with the value 2.

**Do:** Write the function, call it from `main`, and check that it returns `heap + 8`.

<details><summary>Speaker notes</summary>

This is a loop like `suml`, but it stops early and returns an address instead of a sum. Ask what the function should return when no node has the value.

</details>

## Address Formulas and Rules

| Structure | Address formula | Micro-example |
|---|---|---|
| Word array | address of arr[i] = base + 4 × i | arr at `0x10010000`: arr[3] lives at `0x1001000C`; compute 4i with `sll $t4, $t2, 2` |
| String (bytes) | address of s[i] = base + 1 × i | s at `0x10010000`: s[3] lives at `0x10010003`; step with `addi $t0, $t0, 1` and read with `lb` |
| Linked list node (value, next) | value at node + 0; next pointer at node + 4 | `lw $s2, 0($s1)` reads the value; `lw $s1, 4($s1)` follows the arrow |

| Rule | Micro-example |
|---|---|
| Arrays end when a separately stored *size* counter runs out; strings end at a 0 byte (the null terminator). | Loop on `beq $t2, $t1, done` (i == size) vs. `beq $t1, $zero, done` (char == 0) |
| `lb`/`sb` move 1 byte; `lw`/`sw` move 4 bytes and need word-aligned addresses. | Characters use `lb`; integers and pointers use `lw` |
| A pointer is just an address in a register; NULL is 0, and `$zero` makes the test easy. | `beq $s1, $zero, finished` stops a list traversal |
| Array elements are contiguous (jump by index arithmetic); list nodes can live anywhere (follow next pointers one at a time). | arr[7] is one multiply-and-add away; node 7 takes seven `lw ... 4(...)` hops |
| ASCII arithmetic works on characters like numbers: 'a' - 'A' = 32. | Uppercase a letter with `addi $t1, $t1, -32` |

**Do:** Check your case-conversion and list-search code against these rows, and fix any difference.

<details><summary>Speaker notes</summary>

This is the summary to keep next to your reference sheet. If a row surprises you, find the line in today's programs that uses it.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Array | A block of equal-size elements stored back to back, indexed by base + size × i. |
| String | An array of 1-byte characters ending with a 0 byte instead of a stored length. |
| Null terminator | The 0 byte that marks the end of a string (`.asciiz` adds it for you). |
| Pointer | A register or memory word holding an address; dereference it with `lw`/`lb`. |
| Linked list | Nodes scattered in memory, each holding a value and the address of the next node. |
| Node | One element of a list: here two words, value at offset 0 and next at offset 4. |
| Traversal | Visiting each element in order: increment an index (array) or follow next pointers (list) until NULL. |
| Heap | The memory region for dynamically created data, like our hand-built list nodes. |
| Byte vs. word addressing | Addresses count bytes, so consecutive words are 4 apart, the reason for the `sll ... 2`. |

**Exit question (in your notebook):** When would you choose a linked list over an array?

<details><summary>Speaker notes</summary>

Collect these on the way out.

</details>
