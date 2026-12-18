<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-virtualmemory5.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Virtual Memory: Stack and Heap in Action

So far the stack and heap have been pictures. Now we run a C program that grows a vector on the heap, and follow its stack and heap as the program goes.

**By the end of today you can:**

- Trace local variables on the stack as functions are called and return
- Explain how a vector on the heap stays reachable from a function that has returned
- Say what the operating system must track to turn a logical address into a physical one

<details><summary>Speaker notes</summary>

This is the last deck in the virtual memory series. It uses the code visualizer from the earlier decks, so open it in a second window before we start.

</details>

## The Vector Program

[Open the code visualizer in a new window.](https://tinyurl.com/arraylistvector)

<!-- run: id=cs274-activity-virtualmemory5-1 viz=c -->
```c
#include <stdio.h>
#include <stdlib.h>

int capacity = 0; // how many elements are in the vector now?
int size = 10; // what is the allocated size of the vector in elements?
const int N = 30; // how many elements will we insert?

/* Given a vector and a new size, reallocate the vector.  
 * We assume that this is a vector of integers; therefore,
 * the allocated size will be newSize * sizeof(int).  
 * Return the new vector address, since reallocation can 
 * cause the allocated memory to relocate to a new address
 * with enough free contiguous space to reside.
 */
int* resize(int* vector, int newSize) {
    if(vector == NULL) return NULL;

    size = newSize;
    vector = (int*) realloc(vector, newSize * sizeof(int));

    if(vector == NULL) {
        perror("Failed to resize");
        return NULL;
    }

    return vector;
}

/* Given a value, push the value to the back of the vector,
 * resizing the vector to double its size whenever it becomes
 * full.  Fun fact - this is how the Java ArrayList works!
 */
int* push(int val, int* vector) {
    printf("Pushing %d\n", val);
    if(vector == NULL) return NULL;

    if(capacity >= size) {
        vector = resize(vector, 2 * size);
        if(vector == NULL) return NULL;
    }

    capacity = capacity + 1;
    vector[capacity-1] = val;

    return vector;
}

/* Iteratively print each value of the vector. */
void printList(int* vector) {
    int i = 0;

    for(i = 0; i < capacity - 1; i++) {
        printf("%d ", vector[i]);
    }

    printf("\n");
}

int main(void) {
    // Create the vector
    int* vec = (int*) malloc(size * sizeof(int));

    if(vec == NULL) {
        perror("Failed to allocate vector");
        return -1;
    }

    // Push N values to the vector
    int i = 0;

    for(i = 0; i < N; i++) {
        vec = push(i, vec);

        if(vec == NULL) {
            printf("NULL vector during allocation\n");
            return -2;
        }
    }

    // Print the vector
    printList(vec);

    // Don't forget to free the variable!
    free(vec);

    return 0;
}
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS274/viz/#cs274-activity-virtualmemory5-1)

**Do:** Read the program top to bottom and say what `push` does when the vector is full.

<details><summary>Speaker notes</summary>

Do not run it yet. Read it as a class, and have teams predict where the vector lives each time `resize` runs.

</details>

## Stack and Heap Access

**Discuss:** Trace through a few iterations of the program. What happens to the local variables of each function as it is called?

**Discuss:** What happens to those local variables when each function returns?

**Discuss:** Why is it that we are able to access the vector across each function call, when the local variable storing its location is created as a local stack variable in `main`?

**Discuss:** In the MIPS architecture, in what addresses might the local variables of each function be stored as they are called?

**Do:** Step through the visualizer and sketch the stack and heap after the third call to `push`.

<details><summary>Speaker notes</summary>

Step the visualizer slowly and pause at each call. The MIPS address question needs the memory map from the warmup in the first virtual memory deck.

</details>

## Reflection

**Discuss:** What would happen if you forgot to `free` your `malloc`'ed memory, and then your program terminated normally?

**Discuss:** Why is it so important to call `free`?

**Discuss:** What does the Operating System have to keep track of internally for each running program ("process") in order to locate its stack variables? In other words, given a logical address (which is not unique across programs), how do you determine the actual physical address in memory of that value?

**Do:** Write your answers in your notebook; the last one ties the whole series together.

<details><summary>Speaker notes</summary>

Give teams a few quiet minutes to write before we talk. The last question is the one to build on next, so collect it.

</details>
