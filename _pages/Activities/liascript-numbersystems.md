<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS274/gh-pages/_pages/Activities/liascript-numbersystems.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Number Systems

A computer stores every value as a pattern of bits. Today we learn to read those patterns in binary, in hexadecimal and in decimal, and to move between them by hand.

**By the end of today you can:**

- Convert between decimal, hexadecimal and binary
- Explain why computers represent values in binary rather than in another number system
- Pull a field of bits out of a value with a shift and a mask

<details><summary>Speaker notes</summary>

This is the skill the whole course rests on, so we go slowly and work every example with a pencil. Each slide gives a procedure, an example, and then problems for you to try. The recap comes last, so do not look ahead at it while you work.

</details>

## Place Value

You already know place value in decimal. In `375`, the 5 is worth 5 x 1, the 7 is worth 7 x 10, and the 3 is worth 3 x 100.

Binary works the same way, except each place is worth twice the one to its right: 1, 2, 4, 8, 16, 32, and so on.

| Place value | 8 | 4 | 2 | 1 |
|---|---|---|---|---|
| Bits | 1 | 0 | 1 | 1 |

Here `1011` means 8 + 0 + 2 + 1.

**Discuss:** What would the next place to the left of 8 be worth? And the one after that?

**Do:** Write the first ten place values of binary on your paper. You will use them on every slide today.

<details><summary>Speaker notes</summary>

Keep this quick. If everyone sees that the places double, the rest of the day is bookkeeping. Ask a team to read `1011` aloud as a sum.

</details>

## Decimal to Binary

Divide the value by 2, and put the remainder at the front of your output string. Repeat with the new quotient until the quotient is 0.

```javascript
function convert_decimal_to_binary(x) {
    result = "";

    while(x > 0) {
        remainder = x % 2;
        x = Math.floor(x / 2);
        result = remainder + result;
    }

    return result;
}
```

Here is 375 worked out. Read the remainders from the bottom up to get the answer.

| Number | Quotient / 2 | Remainder |
|---|---|---|
| 375 | 187 | 1 |
| 187 | 93 | 1 |
| 93 | 46 | 1 |
| 46 | 23 | 0 |
| 23 | 11 | 1 |
| 11 | 5 | 1 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

**Discuss:** Why might a computer prefer to store values in binary rather than in another number system?

**Do:**

1. Using the procedure above, convert 1024 to binary. Copy the three columns of the 375 table and fill in your own rows.
2. Convert 617 to binary.

<details><summary>Speaker notes</summary>

Walk through the first two rows of the 375 table on the board, and then let teams take over. Check that they read the remainders from the bottom up. The last question has no single answer, so collect a few.

</details>

## Binary to Decimal

Multiply each digit (1 or 0) by its place value, which is 2 to the power of the digit's position, counting right to left from 0. Then add up the results.

For `00001011001`: 1 x 1 + 0 x 2 + 0 x 4 + 1 x 8 + 1 x 16 + 0 x 32 + 1 x 64 + 0 x 128 + 0 ... = 1 + 8 + 16 + 64 = 89

```javascript
function convert_binary_to_decimal(x) {
    result = 0;

    for(i = x.length - 1; i >= 0; i--) {
        ch = x[i];

        if(ch == '1') {
            result = result + Math.pow(2, x.length - i - 1);
        }
    }

    return result;
}
```

| Place Value | 1024 | 512 | 256 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |

**Do:** Convert each value to decimal. Write the place values above the digits first, and then add only the places that hold a 1.

1. `0b1000100001`
2. `0b10001001`
3. `0b101110111`

<details><summary>Speaker notes</summary>

Point out that the loop in the code walks from the right end of the string, which is the same order you use on paper. Have teams check each other's sums before moving on.

</details>

## Binary to Hexadecimal

Take each group of 4 binary values from the left, look the group up in the table to get the matching hexadecimal digit, and output that digit.

<a title="Dgoetze, Public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Positionalnotationtable.jpg"><img width="512" alt="Positionalnotationtable" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Positionalnotationtable.jpg"></a>

Worked example: `0b10110100` splits into `1011` and `0100`, which the table gives as `B` and `4`, so the value is `0xB4`.

**Discuss:** Suppose a binary value is fewer than 4 bits, like `0b110`. How can you convert it to a 4-bit binary value so that it can be looked up in the table?

**Do:**

1. What is the ASCII value of the letter `C` and the letter `K`? Write each in binary, decimal and hexadecimal.
2. Convert `0b1000100001` to hexadecimal.
3. Convert `0b10001001` to hexadecimal.
4. Convert `0b101110111` to hexadecimal.
5. Convert 375 from decimal to binary, and then to hexadecimal.

<details><summary>Speaker notes</summary>

Do the worked example together first. Groups are counted from the right when the length is not a multiple of 4, so give the team that found the padding trick a moment to explain it. The last problem reuses the table from the previous slide.

</details>

## Hexadecimal to Binary

Use the same table the other way. Look up the binary for each hexadecimal digit, which gives a four digit binary number. Output those bits, and repeat for each digit from left to right.

Worked example: `0xA7` is `A` = `1010` and `7` = `0111`, so it is `0b10100111`.

**Do:**

1. Convert `0xCAFE` to binary.
2. Convert `0x3C` to binary, and then to decimal.
3. Convert `0xFF` to binary, and then to decimal.

<details><summary>Speaker notes</summary>

This should go quickly now. Ask what is different about this direction, and why it never needs padding. Keep your answers from the previous slide next to you.

</details>

## Extracting Bits with Shifts and Masks

Now that you can move between binary and hexadecimal, you can pull individual bits out of a value. To extract a field, shift the value right so the field begins at bit position 0, then AND the result with a "mask" of ones exactly as wide as the field. The AND keeps the bits where the mask is 1 and zeroes out everything else.

To extract bits `k` down to `j` (inclusive) of a value `x`, compute: `(x >> j) & ((1 << (k - j + 1)) - 1)`

| Field Width (bits) | Mask Arithmetic | Mask (binary) | Mask (hex) |
|---|---|---|---|
| 1 | (1 << 1) - 1 = 2 - 1 = 1 | 1 | 0x1 |
| 2 | (1 << 2) - 1 = 4 - 1 = 3 | 11 | 0x3 |
| 3 | (1 << 3) - 1 = 8 - 1 = 7 | 111 | 0x7 |
| 4 | (1 << 4) - 1 = 16 - 1 = 15 | 1111 | 0xF |
| 8 | (1 << 8) - 1 = 256 - 1 = 255 | 11111111 | 0xFF |

**Worked example 1: extract bits 3..2 of 220**

1. Write 220 in binary: `1101 1100`.
2. The field is 2 bits wide (bits 3 and 2), so the mask is `(1 << 2) - 1 = 4 - 1 = 3 = 0b11`.
3. Shift right by `j = 2`: `1101 1100 >> 2 = 0011 0111`. The two rightmost bits fall off, and bits 3..2 land in positions 1..0.
4. AND with the mask: `0011 0111 & 0000 0011 = 0000 0011 = 3`.
5. Check against step 1: bits 3..2 of `1101 1100` are indeed `11 = 3`.

**Worked example 2: extract bits 7..4 (the high nibble) of 0xAB**

1. Write 0xAB in binary: `1010 1011`.
2. The field is 4 bits wide, so the mask is `(1 << 4) - 1 = 16 - 1 = 15 = 0xF`.
3. Shift right by 4: `1010 1011 >> 4 = 0000 1010 = 0xA`.
4. AND with the mask: `0000 1010 & 0000 1111 = 0000 1010 = 0xA = 10`. This extracts the first hexadecimal digit, because each hex digit is a 4-bit field.

**Worked example 3: extract bit 0 of 41**

1. Write 41 in binary: `0010 1001`.
2. A 1-bit field needs no shift when `j = 0`, and the mask is `(1 << 1) - 1 = 1`.
3. `0010 1001 & 0000 0001 = 1`. Bit 0 is 1, which tells us 41 is odd.

**Discuss:** Why must you shift before applying the mask? What would `x & 0b11` give you if the field you wanted was in bits 3..2?

<details><summary>Speaker notes</summary>

Do example 1 on the board, one numbered step at a time, and ask teams to predict each step before you write it. Examples 2 and 3 are for them to read and check on their own.

</details>

## Practice: Extract Fields

**Do:**

1. Extract bits 5..3 of 231 (0xE7).
   <details><summary>Solution</summary>

   231 = `1110 0111`. Shift right by 3: `1110 0111 >> 3 = 0001 1100 = 28`. Mask for a 3-bit field: `(1 << 3) - 1 = 7`. `28 & 7 = 0001 1100 & 0000 0111 = 100 = 4`.

   </details>
2. Extract bits 11..8 of 0xBEEF.
   <details><summary>Solution</summary>

   Shift right by 8: `0xBEEF >> 8 = 0xBE`. Mask for a 4-bit field: `0xF`. `0xBE & 0xF = 0xE = 14`. Shortcut: bits 11..8 are exactly the third hex digit from the right, which is E.

   </details>
3. Write an expression that extracts bits 6..4 of a variable `x`, and evaluate it for `x = 0x5C`.
   <details><summary>Solution</summary>

   The expression is `(x >> 4) & 0x7` (a 3-bit mask). 0x5C = `0101 1100`. `0101 1100 >> 4 = 0000 0101 = 5`, and `5 & 7 = 5 = 0b101`.

   </details>

**Discuss:** What mask (in hex) would you use to extract an 8-bit field? A 16-bit field?

<details><summary>Speaker notes</summary>

Have teams finish a problem before they open its solution. If a solution does not match, find the step where the two differ, and do not just copy the answer.

</details>

## Network Addresses

Bit masks are not just an exercise: your computer uses them every time it sends a network packet. An IPv4 address like `192.168.1.12` is a 32-bit binary number. Each of the four numbers (called "octets") is one byte, written in decimal and separated by dots.

The "slash" suffix in `192.168.1.12/24` is called CIDR notation. It says the first 24 bits identify the network, and the remaining 32 - 24 = 8 bits identify the host on that network.

The netmask for a /24 network is 24 ones followed by 8 zeros: `11111111 11111111 11111111 00000000` = `255.255.255.0` = `0xFFFFFF00`. ANDing an address with its netmask keeps the network part and zeroes out the host part.

For a prefix length `n`, the mask is `0xFFFFFFFF << (32 - n)`. For `n = 24`:

1. `32 - n = 32 - 24 = 8`.
2. `0xFFFFFFFF << 8` shifts all 32 ones left by 8 positions. The top 8 ones fall off the left end, and 8 zeros shift in on the right.
3. The result is `0xFFFFFF00` = `11111111 11111111 11111111 00000000` = `255.255.255.0`.

**Worked example: what network is 192.168.1.12/24 on?**

1. Convert each octet to 8-bit binary: `192 = 11000000`, `168 = 10101000`, `1 = 00000001`, `12 = 00001100`.
2. Write the /24 mask underneath and AND each column (1 AND x = x; 0 AND x = 0):

```
Address: 192.168.1.12    11000000 . 10101000 . 00000001 . 00001100
Mask:    255.255.255.0   11111111 . 11111111 . 11111111 . 00000000
AND      =========================================================
Network: 192.168.1.0     11000000 . 10101000 . 00000001 . 00000000
```

3. The network address is `11000000.10101000.00000001.00000000 = 192.168.1.0`.
4. The host part is the last 8 bits of the original address: `00001100 = 12`. So this is host number 12 on network 192.168.1.0.

**Discuss:** Why is AND the right operator for extracting the network address, rather than OR or XOR?

<details><summary>Speaker notes</summary>

Students usually ask where this shows up. Tell them it is every packet they have ever sent. Keep the worked example on the board while they move to the practice slide.

</details>

## Practice: Netmasks

**Do:**

1. What is the netmask for a /8 network, in dotted-quad, binary, and hex? What is the network address of `10.1.2.3/8`?
   <details><summary>Solution</summary>

   A /8 mask is 8 ones then 24 zeros: `11111111 00000000 00000000 00000000` = `255.0.0.0` = `0xFF000000`. ANDing keeps only the first octet: the network is `10.0.0.0`, and the host part is `1.2.3` (bits `00000001 00000010 00000011`).

   </details>
2. Compute the mask for a /26 network, and find the network address of `172.16.5.130/26`.
   <details><summary>Solution</summary>

   `0xFFFFFFFF << (32 - 26) = 0xFFFFFFFF << 6 = 0xFFFFFFC0`: 26 ones then 6 zeros, or `255.255.255.192` (since `11000000 = 192`). The first three octets are fully masked, so only the last octet changes: `130 = 10000010`, and `10000010 AND 11000000 = 10000000 = 128`. The network is `172.16.5.128`, and the host part is `000010 = 2`.

   </details>
3. Now a mask that does not fall on an octet boundary: find the mask for /20, and the network address of `192.168.37.44/20`.
   <details><summary>Solution</summary>

   `0xFFFFFFFF << (32 - 20) = 0xFFFFFFFF << 12 = 0xFFFFF000`, which is `11111111 11111111 11110000 00000000` = `255.255.240.0` (since `11110000 = 240`). The mask splits the third octet: `37 = 00100101`, and `00100101 AND 11110000 = 00100000 = 32`. The network is `192.168.32.0`. The 12 host bits are `0101 00101100`, i.e. host number `5 * 256 + 44 = 1324`.

   </details>
4. Are the hosts `192.168.1.77` and `192.168.2.80` on the same /24 network? Are they on the same /16 network? (Two hosts are on the same network exactly when `address1 AND mask == address2 AND mask`.)
   <details><summary>Solution</summary>

   With a /24 mask: `192.168.1.77 AND 255.255.255.0 = 192.168.1.0`, but `192.168.2.80 AND 255.255.255.0 = 192.168.2.0`. These differ, so they are not on the same /24 network. With a /16 mask (`255.255.0.0`), both AND to `192.168.0.0`, so they are on the same /16 network.

   </details>
5. How many host bits does a /30 network have, and how many distinct addresses can it hold?
   <details><summary>Solution</summary>

   `32 - 30 = 2` host bits, giving `2^2 = 4` addresses. In practice, the all-zeros host is the network address and the all-ones host is the broadcast address, leaving 2 usable hosts. The mask is `0xFFFFFFFF << 2 = 0xFFFFFFFC = 255.255.255.252`.

   </details>

**Discuss:** Your home router probably uses `192.168.0.0/16` addresses. How many host bits (and therefore how many possible devices) is that?

**Common pitfalls:**

- **Forgetting that the dots are cosmetic.** An IPv4 address is one 32-bit number. Convert each octet to 8 bits, padding with leading zeros (for example `1 = 00000001`), before masking.
- **Shifting by `n` instead of `32 - n`** when computing the mask from the prefix length. /24 means shift left by 8, not by 24.
- **Assuming masks always end on an octet boundary.** For prefixes like /20 or /26, one octet is split, so you must convert that octet to binary to AND it correctly.
- **Confusing the network AND with the host part.** The host part is what the mask zeroes out. You can extract it with `address & ~mask` (AND with the inverted mask).

<details><summary>Speaker notes</summary>

Problem 3 is the one that catches people, because the mask splits an octet. Give it the most time. After they check their work against the solutions, read the pitfalls aloud and ask which one they hit.

</details>

## Recap

Try to reproduce each rule from memory before you read the example.

- **Decimal to binary:** repeatedly divide by 2 and prepend the remainder, until the quotient is 0. Example: 13 / 2 = 6 r 1; 6 / 2 = 3 r 0; 3 / 2 = 1 r 1; 1 / 2 = 0 r 1; reading the remainders backwards gives `1101`.
- **Binary to decimal:** multiply each digit by its place value (1, 2, 4, 8, ... from the right) and add. Example: `1101 = 1*8 + 1*4 + 0*2 + 1*1 = 13`.
- **Binary to hexadecimal:** group bits into 4s from the right and look each group up (0000=0 ... 1001=9, 1010=A ... 1111=F). Example: `1101 0111 = 0xD7`.
- **Hexadecimal to binary:** expand each hex digit to exactly 4 bits. Example: `0x3C = 0011 1100`.
- **Extract bits k..j:** `(x >> j) & ((1 << (k - j + 1)) - 1)`. Example: bits 3..2 of 220 = `(220 >> 2) & 3 = 55 & 3 = 3`.
- **Netmask from prefix /n:** `0xFFFFFFFF << (32 - n)`; network address = `address AND mask`. Example: /24 gives `0xFFFFFF00 = 255.255.255.0`, and `192.168.1.12 AND 255.255.255.0 = 192.168.1.0`.
- **n bits hold 2^n values:** 8 bits hold 256 values (0..255); 10 bits hold 1024.

```
Place values:   128   64   32   16    8    4    2    1
220        =      1    1    0    1    1    1    0    0
                128 + 64      + 16 +  8 +  4          = 220
```

| Term | Meaning |
|---|---|
| Bit | A single binary digit, 0 or 1 |
| Nibble | 4 bits; exactly one hexadecimal digit |
| Byte (octet) | 8 bits; holds values 0..255 |
| Base (radix) | The number of distinct digits in a number system (2 for binary, 10 for decimal, 16 for hex) |
| Place value | The weight of a digit position: base^position, counting from 0 at the right |
| Most significant bit (MSB) | The leftmost (highest place value) bit |
| Least significant bit (LSB) | The rightmost (ones place) bit |
| Bitmask | A value ANDed with another to keep only certain bits |
| CIDR prefix (/n) | The number of leading 1 bits in a netmask; the first n bits of an IPv4 address name the network |
| Netmask | The 32-bit mask of n ones then (32-n) zeros used to separate network bits from host bits |

**Exit question (in your notebook):** Without looking, convert 45 to binary and to hexadecimal, then check yourself using the rules above.

<details><summary>Speaker notes</summary>

Collect the exit question on the way out. The number system conversion assignment uses every skill on this page, so keep these notes.

</details>
