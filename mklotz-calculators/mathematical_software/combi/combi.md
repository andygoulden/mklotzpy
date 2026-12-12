# List of combinations

Count and list the combinations of N things taken M at a time.

List every way of choosing `M` things from `N`. Use it to try each combination of slightly different parts to find the best fit, or to test every combination of options.

The things are lettered A-Z and then a-z. *One change at a time* order swaps just one item from each line to the next, as the DOS program did, which saves time if you
are physically swapping parts.

## How it works

The number of combinations is `N! / (M! (N - M)!)`.

![Combinations of 6 things](combi.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of things (N) | 6 | `n` |
| Taken at a time (M) | 4 | `m` |
| Order | One change at a time<br>*choices: One change at a time (`swap`), Alphabetical (`abc`)* | `order` |

## Example

With the starting values above:

```text
Number of combinations = 15

6 things taken 4 at a time
No  Combination
--  -----------
 1  ABCD
 2  ABDE
 3  BCDE
 4  ACDE
 5  ABCE
 6  ABEF
 7  BCEF
 8  ACEF
 9  CDEF
10  BDEF
11  ADEF
12  ABDF
13  BCDF
14  ACDF
15  ABCF
```

## Running it

Choose it in the Windows program, or run `python combi.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python combi.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Calculating the number of combinations of N things taken M at a time is straightforward - many scientific calculators have a key to perform this computation.  For reference, the relevant equation is:

```text
C(N,M) = N!/[M! * (N-M)!]
```

where the notation x! denotes x factorial (1*2*...x).

However, I find that most often what I really need is an *enumeration* of all the combinations - a list of the type:

```text
6 things taken 4 at a time
Number of combinations = 15
1: ABCE
2: ABCF
3: ACEF
4: ACDE
5: ACDF
6: ADEF
7: CDEF
8: BCEF
9: BCDE
10: BCDF
11: BDEF
12: ABEF
13: ABDE
14: ABDF
15: ABCD
```

so that I can try all the different combinations in something I'm doing (e.g., exhaustive testing of program option combinations or optimal fitting of not quite identical parts).

As written, the program will accept values of N and M up to 52 (the number of letters in the combined upper/lower case alphabets).  If you have need of greater than that number, let me know - the program is not memory-bound and can be expanded.

Output is written to a file that can be printed and carried to the shop.
