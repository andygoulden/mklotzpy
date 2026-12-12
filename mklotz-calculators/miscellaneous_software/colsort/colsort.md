# Sort a table on any column

Alphabetical or numerical sorting of multi-column data.

Sort a table on any of its columns, into alphabetical or numerical order.

The data starts with a description of the table:

1. the number of columns
2. one line for each column: `a` for alphabetic or `n` for numeric
3. the number of the column to sort on
4. `i` for increasing or `d` for decreasing

Then come the lines of the table, with commas between the columns. Anything after a semicolon is a comment. You can also choose the column and direction with the boxes above the data.

The example lists the thermal expansion or a similar property of various materials.

## How it works

Upper and lower case letters are treated alike. Lines with equal values stay in their original order.

![Column 2 in sorted order](colsort.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Column to sort on | 2 | `col` |
| Order | Decreasing<br>*choices: Increasing (`i`), Decreasing (`d`)* | `way` |
| Table | data in `COLSORT.DAT` | `data` |

## Example

With the starting values above:

```text
Columns = 2
Lines   = 30

Sorted on column 2, decreasing numerical order
Column 1          Column 2
----------------  --------
Zinc              17.
Lead              16.3
Tin               14.96
Magnesium         14.44
Aluminum          12.44
Silver            10.25
Brass             10.
Bronze            10.
Steel-stainless   9.6
Beryllium-copper  9.3
Copper            9.
Gold              7.78
Nickel            7.
Cobalt            6.83
Iron-wrought      6.61
Iron-cast         6.55
Beryllium         6.4
Steel-carbon      6.3
Concrete          6.
Glass             5.
Platinum          4.96
Titanium          4.9
Vanadium          4.8
Granite           4.4
Iridium           3.61
Brick             3.
Pine              2.8
Tungsten          2.39
Silicon-carbide   2.3
Carbon            1.4
```

## Running it

Choose it in the Windows program, or run `python colsort.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python colsort.py name=value`.
