# Spring winding mandrel

Mandrel diameter that gives the wanted spring bore after springback.

A spring springs open when it comes off the mandrel, so the mandrel must be smaller than the bore you want.
This gives a starting size for cold-wound springs, from Kozo Hiraoka's article in *Home Shop
Machinist*, July/August 1987.

## How it works

`mandrel = k × Dav - d`, where `d` is the wire diameter, `Dav` is the average coil diameter and `k` falls as
the spring index `x = Dav/d` rises:

* music wire: `k = 0.980364 - 0.012436 x`
* phosphor bronze: `k = 0.987 - 0.011 x`

Wire varies, so wind a short test piece first.

## Correction to the original

The DOS program had the wrong constants for phosphor bronze (`0.012436 - 0.11018 x`), which gave a
*negative* mandrel size. The figures used here are another published fit to the same article, and agree with
the original's slope once its misplaced decimal point is corrected.

![Winding, and the finished spring](mandrel.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Wire type | Music wire<br>*choices: Music wire (`0`), Phosphor bronze (`1`)* | `wt` |
| Wire diameter | 0.04 in | `dw` |
| Spring inside diameter | 0.203 in | `id` |

## Example

With the starting values above:

```text
Recommended mandrel diameter           = 0.180 in
Average spring diameter                = 0.2430 in
Outside diameter of spring             = 0.2830 in
Spring index (average diameter / wire) = 6.08
```

## Running it

Choose it in the Windows program, or run `python mandrel.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python mandrel.py name=value`.
