# Dividing head - full indexing chart

Table of turns and holes for every number of divisions up to a maximum.

A complete indexing chart for your own dividing head: the crank turns and holes for every number of
divisions up to the limit you choose. Print it and keep it with the head.

In the table `2 & 18/21` means two full turns plus 18 spaces on the 21-hole circle. Divisions that
your plates cannot produce say what size of plate would be needed.

![Which divisions are possible](divheadt.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Maximum number of divisions | 50 | `n` |
| Worm ratio, rapid index holes, hole circles | data in `DIVHEAD.DAT` | `data` |

## Example

With the starting values above:

```text
Worm gear ratio                          = 40:1
Hole circles                             = 15, 16, 17, 18, 19, 20, 21, 23, 27, 29, 31, 33, 37, 39, 41, 43, 47, 49
Divisions not possible with these plates = 0

Divisions  Turns & holes/circle
---------  ------------------------------------------------------
        2  20 & 0
        3  13 & 5/15 or 6/18 or 7/21 or 9/27 or 11/33 or 13/39
        4  10 & 0
        5  8 & 0
        6  6 & 10/15 or 12/18 or 14/21 or 18/27 or 22/33 or 26/39
        7  5 & 15/21 or 35/49
        8  5 & 0
        9  4 & 8/18 or 12/27
       10  4 & 0
       11  3 & 21/33
       12  3 & 5/15 or 6/18 or 7/21 or 9/27 or 11/33 or 13/39
       13  3 & 3/39
       14  2 & 18/21 or 42/49
       15  2 & 10/15 or 12/18 or 14/21 or 18/27 or 22/33 or 26/39
       16  2 & 8/16 or 9/18 or 10/20
       17  2 & 6/17
       18  2 & 4/18 or 6/27
       19  2 & 2/19
       20  2 & 0
       21  1 & 19/21
       22  1 & 27/33
       23  1 & 17/23
       24  1 & 10/15 or 12/18 or 14/21 or 18/27 or 22/33 or 26/39
       25  1 & 9/15 or 12/20
       26  1 & 21/39
       27  1 & 13/27
       28  1 & 9/21 or 21/49
       29  1 & 11/29
       30  1 & 5/15 or 6/18 or 7/21 or 9/27 or 11/33 or 13/39
       31  1 & 9/31
       32  1 & 4/16 or 5/20
       33  1 & 7/33
       34  1 & 3/17
       35  1 & 3/21 or 7/49
...
```

## Running it

Choose it in the Windows program, or run `python divheadt.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python divheadt.py name=value`.
