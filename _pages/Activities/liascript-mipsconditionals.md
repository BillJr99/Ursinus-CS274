<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-mipsconditionals.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# MIPS Conditionals

Programs make decisions. In MIPS there is no `if` statement, only branches and jumps, so we build each decision from those two pieces.

**By the end of today you can:**

- Implement `if` and `else` statements using MIPS assembly
- Choose the branch that skips a body when its condition is false
- Say how far a branch and a jump can move the program counter

<details><summary>Speaker notes</summary>

Keep your MIPS reference sheet and the simulator open. We read one complete program first, then you write your own. The machine language slides from last time come back here when we ask how far a branch can reach.

</details>

## A Guessing Program

<!-- run: id=cs274-activity-mipsconditionals-1 viz=mips -->
```
.text
.globl main
 
main:
    # print user prompt string
    li $v0, 4
    la $a0, input
    syscall    
    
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
    
    # but skip the correct code!
    j exit

correct:
    li $v0, 4
    la $a0, right
    syscall 

    # What would you add here to print "The secret number was: " followed by the integer 7, followed by a newline?
    
exit:
    # exit
    li $v0, 10
    syscall  
    
.data
    input: .asciiz "Can you guess my secret number between 1 and 10?  Enter it below\n"
    wrong: .asciiz "Not quite!\n"
    right: .asciiz "You guessed it!\n"   
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-mipsconditionals-1)

**Discuss:** Translate the above code into a C, Java, or Python program. What does it do?

**Do:** Write your translation, then run the program in the simulator with a right and a wrong guess.

<details><summary>Speaker notes</summary>

Read it top to bottom with the class: print a prompt, read a number, compare it to 7, then print one of two messages. Teams may translate line by line or by meaning, and both are fine. Run it twice so everyone sees both messages.

</details>

## What the Jump Does

**Discuss:** What would happen if the `j exit` line was omitted?

**Do:** Delete `j exit` in the simulator, run it with a wrong guess, and watch where the program counter goes.

<details><summary>Speaker notes</summary>

Have teams predict before they run it. Ask which instruction runs after the wrong-answer code when nothing stops it. We come back to this idea in a moment with the if/else skeleton.

</details>

## Finish the Program

**Discuss:** How would you modify this program to print the secret number using a syscall? What would you add after the comment in `correct` to print "The secret number was: " followed by the integer 7, followed by a newline?

**Do:** Add the instructions and run the program. Check the syscall numbers on your reference sheet.

<details><summary>Speaker notes</summary>

One syscall prints text and another prints an integer, so the program needs a new string in the data section. Remind teams that `$v0` picks the syscall and `$a0` holds what to print.

</details>

## Branch Reach

**Discuss:**

- Translate the `beq` instruction to machine language.
- Translate the `j` instruction to machine language.
- What is the farthest you can move the program counter with a branch instruction? How about a jump instruction?

**Do:** Use your reference sheet and the field layouts from the machine language deck. Write both 32-bit words in hex.

<details><summary>Speaker notes</summary>

Assume the first line of `main` sits at a convenient address, and say what you assumed. The reach questions come from the size of each immediate field, so ask how many bits each instruction has to spend on the address.

</details>

## A Long Jump

**Discuss:** Suppose you wanted to jump to a location that caused the upper four bits of the program counter to be modified. Using a combination of branch and jump instructions, perform this jump.

**Do:** Sketch your sequence on paper and share it with a neighbor.

<details><summary>Speaker notes</summary>

This is a challenge question, so give teams time. Start them on what a jump keeps and what it replaces, and look back at the formula for the jump target.

</details>

## From C to MIPS

```c
int main(void) {
    int grade = 93;
    
    if(grade > 90) {
        printf("A\n");
    } else if(grade > 80) {
        printf("B\n");
    } else {
        printf("C or lower\n");
    }
}
```

**Discuss:** Which comparisons do you need, and in what order?

**Do:** Translate the above C code into a MIPS assembly program. Run it, then change `grade` to 85 and to 70.

<details><summary>Speaker notes</summary>

Let teams work from the cheat sheet on the next slides if they get stuck. Walk the room and check that every body ends by jumping past the others.

</details>

## Translating Each Comparison

To run a body when a condition holds, branch away on its opposite.

| C condition | MIPS to skip the body when false | Why |
|---|---|---|
| `if (a == b)` | `bne $t0, $t1, skip` | Branch away on the opposite: not-equal |
| `if (a != b)` | `beq $t0, $t1, skip` | Branch away on equal |
| `if (a < b)` | `slt $at, $t0, $t1` then `beq $at, $zero, skip` | `$at` = 1 if a < b; skip when it is 0 (that is, a >= b) |
| `if (a >= b)` | `slt $at, $t0, $t1` then `bne $at, $zero, skip` | Skip when a < b is true |
| `if (a > b)` | `slt $at, $t1, $t0` then `beq $at, $zero, skip` | a > b is the same as b < a: swap the operands |
| `if (a < 100)` | `slti $at, $t0, 100` then `beq $at, $zero, skip` | Comparing against a constant uses `slti` |

**Do:** Cover the third column and say why each row works.

<details><summary>Speaker notes</summary>

The only new idea is that we branch on the opposite condition. If a team wrote the grade program with the opposite pattern, compare the two versions and see that they do the same thing.

</details>

## The If/Else Skeleton

```
C                              MIPS
---------------------          ----------------------------------
if (a == b) {                      bne  $t0, $t1, else_part
    /* then code */                # ... then code ...
} else {                           j    endif
    /* else code */            else_part:
}                                  # ... else code ...
/* after */                    endif:
                                   # ... after ...
```

With `$t0` = 7 and `$t1` = 7, `bne` is not taken (7 == 7), the then-code runs, and `j endif` hops over the else-code. With `$t0` = 3, `bne` is taken and only the else-code runs. Forgetting the `j endif` would run *both* bodies!

**Do:** Trace the skeleton with `$t0` = 3 and `$t1` = 7, and say which lines run.

<details><summary>Speaker notes</summary>

This is the same `j exit` question from earlier, now with names. Whenever a then-body falls into an else-body, look for a missing jump.

</details>

## Glossary

| Term | One-line definition |
|---|---|
| Branch | A conditional change of the PC (`beq`, `bne`), reaching PC-relative targets within +/- 32K words. |
| Jump | An unconditional change of the PC (`j`), reaching anywhere in the current 256 MB region. |
| Label | A named address used as a branch or jump target; the assembler computes the offset for you. |
| Fall through | What happens when a branch is not taken: execution continues with the next instruction. |
| `slt` / `slti` | Set-if-less-than: writes 1 or 0 to a register, turning a comparison into data a branch can test. |
| `$at` | The assembler temporary register (1), reserved for pseudoinstruction expansions like `blt`. |
| Pseudoinstruction | `blt $t0, $t1, L` is really `slt $at, $t0, $t1` + `bne $at, $zero, L`. |
| Branch inversion | The compiler's habit of branching on the *opposite* condition to skip the body. |

**Exit question (in your notebook):** Why does an if/else in MIPS need a jump at the end of the then-code?

<details><summary>Speaker notes</summary>

Collect these on the way out. Next we turn the same branches backward to make loops.

</details>
