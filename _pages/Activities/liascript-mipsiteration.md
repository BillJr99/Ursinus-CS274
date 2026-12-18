<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsiteration.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# MIPS Iteration

A loop is a branch that goes backward. If you can write an `if` in MIPS, you already have most of what you need to repeat work.

**By the end of today you can:**

- Implement iterative algorithms using the MIPS assembly language
- Write the three loop shapes (`while`, `do`-`while` and `for`) with branches and jumps
- Spot a loop in machine code by its backward branch

<details><summary>Speaker notes</summary>

This builds directly on conditionals. Have the guessing program from last time open, because today's first program is that one with a single change. Again, keep the simulator and your reference sheet handy.

</details>

## A Guessing Loop

<!-- run: id=cs274-activity-mipsiteration-1 viz=mips -->
```
.text
.globl main
 
main:
    # print user prompt string
    li $v0, 4
    la $a0, input
    syscall    
    
guess:
    # read integer - will be copied to v0
    li $v0, 5
    syscall
    
    # our secret number is 7!
    li $s0, 7
    
    # if v0 == our secret number s0
    beq $s0, $v0, correct
    
    # incorrect code
    li $v0, 4
    la $a0, wrong
    syscall       
    
    # loop until the user gets it right
    j guess

correct:
    li $v0, 4
    la $a0, right
    syscall       
    
exit:
    # exit
    li $v0, 10
    syscall  
    
.data
    input: .asciiz "Can you guess my secret number between 1 and 10?  Enter it below\n"
    wrong: .asciiz "Not quite!\n"
    right: .asciiz "You guessed it!\n"
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsiteration-1)

**Discuss:** What kind of loop do you see depicted in this program?

**Do:** Run it in the simulator, and circle the label the loop returns to and the instruction that leaves it.

<details><summary>Speaker notes</summary>

Compare this with the conditionals program: `j exit` became `j guess`. Ask whether the test comes before or after the body, and which of the loop shapes in the summary slide it matches.

</details>

## Two Loops in C

```c
int main(void) {
    int sum = 0;
    int i = 0;
    
    for(i = 0; i < 10; i++) {
        sum = sum + 1;
    }
    
    printf("%d", sum);
}
```

```c
int main(void) {
    int num = 0;
    do {
        printf("Enter a number between 1 and 10\n");
        scanf(" %d", &num);
    } while(num < 1 || num > 10);
}
```

**Discuss:** Where does each loop test its condition, before or after the body?

**Do:** Translate each of the above C code listings into a MIPS assembly program. Start with the `for` loop, and run each one in the simulator.

<details><summary>Speaker notes</summary>

Do the `for` loop first and the `do`-`while` second. Teams who want a head start can use the skeletons on the next slide, but ask them to try before they look. For the second loop, push them to handle both halves of the condition.

</details>

## The Three Loop Skeletons

```
while (cond) { body }          do { body } while (cond);       for (init; cond; update) { body }
--------------------           ------------------------       ---------------------------------
loop:                          loop:                               # init, e.g. li $t0, 0
    # test cond;                   # body                      loop:
    # branch to done               # test cond;                    # test cond; branch to done
    #   when it FAILS              # branch to loop                # body
    # body                         #   when it HOLDS               # update, e.g. addi $t0, $t0, 1
    j loop                                                         j loop
done:                                                          done:
```

A `while` or `for` loop tests at the *top* (branching away on the opposite of the condition). A `do`-`while` tests at the *bottom* (branching back when the condition holds), so its body always runs at least once.

**Discuss:** Which loop can run zero times, and why?

**Do:** Compare your two translations with the skeletons, and fix any difference you cannot explain.

<details><summary>Speaker notes</summary>

This slide is a reference. Point to the only difference between the three: where the test sits and which way its branch goes.

</details>

## A Counted Loop, Step by Step

Sum 0 + 1 + ... + 9:

1. Initialize: `li $t0, 0` (i) and `li $s0, 0` (sum).
2. Test: `slti $at, $t0, 10` sets `$at` = 1 while i < 10; `beq $at, $zero, done` exits when i reaches 10.
3. Body: `add $s0, $s0, $t0`.
4. Update: `addi $t0, $t0, 1`.
5. Repeat: `j loop`. The loop body runs exactly 10 times (i = 0 through 9).

**Do:** Write these five steps as one program, run it, and check that `$s0` ends at 45.

<details><summary>Speaker notes</summary>

Walk through steps in order on the board using a table of i and sum for the first three trips. Then let teams type it in. If a program hangs, ask which of the steps is missing.

</details>

## Key Rules

| Rule | Micro-example |
|---|---|
| Branch away on the *opposite* of the loop condition to exit; jump back to repeat. | C's `while (i < 10)` becomes "exit when i >= 10" |
| Every loop needs an initialization, a test, and an update. Forget the update and you loop forever. | Without `addi $t0, $t0, 1`, i stays 0 and the test never fails |
| Compound conditions (`||`, `&&`) become chains of branches. | `while (n < 1 \|\| n > 10)`: branch back to the prompt from either test |
| When looping over an array by index, scale the index by 4 each iteration (or add 4 to a running pointer). | `sll $t4, $t2, 2` then `add $t3, $t0, $t4` |
| Backward branch offsets are negative two's complement word counts. | A branch 5 instructions back stores immediate `0xFFFB` (-5) |

**Do:** Pick one rule and explain it to a neighbor with your own example.

<details><summary>Speaker notes</summary>

The array rule gets used in the data structures activity, so this is a good place to preview it. Do not teach it in depth today.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Loop body | The instructions repeated on every iteration. |
| Loop counter (induction variable) | A register (often a `$t`) that counts iterations, e.g. i. |
| Pre-test loop | Tests before the body (`while`, `for`); may run zero times. |
| Post-test loop | Tests after the body (`do`-`while`); always runs at least once. |
| Infinite loop | A loop whose exit test can never fail, often a missing update instruction. |
| Sentinel | A special value (like a correct guess, or a string's null terminator) that ends a loop. |
| Backward branch | A branch or jump to an earlier address; the telltale sign of a loop in machine code. |

**Exit question (in your notebook):** How can you tell a loop from an `if` by looking at machine code?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next we package this code as procedures.

</details>
