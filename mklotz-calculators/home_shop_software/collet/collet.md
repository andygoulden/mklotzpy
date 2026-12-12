# Collet bore for square or hex stock

Round bore size for a slotted collet that grips polygonal bar.

Make a collet for square or hexagonal stock without a broach. Bore a round hole, then saw one slot
per corner of the stock: the corners drop into the slots and the curved lands between them grip the
flats.

## How it works

For stock with `N` sides, `F` across the flats and a slot of width `W`, the lands just touch the
flats beside each slot when the bore is

`D = 2 sqrt( (W/2)² + (F / (2 cos θ) - (W/2) tan θ)² )`, with `θ = 180 / N`.

The formula only suits an even number of sides: use 4, 6 or perhaps 8.

![Collet bore and slots](collet.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of stock polygon sides | 6 | `n` |
| Stock across flats dimension | 0.1875 in | `af` |
| Collet slot width | 0.045 in | `sw` |

## Example

With the starting values above:

```text
Required collet bore diameter = 0.1958 in
Across corners of stock       = 0.2165 in
```

## Running it

Choose it in the Windows program, or run `python collet.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python collet.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

In Machinist's Workshop magazine, June/July 2004, Vol. 17, Number 3, John Way suggests a technique for making collets to accept square or hexagonal stock. Lacking the suitable broaches, he bores a cylindrical hole in the collet, then makes a number of saw cuts equal to the number of sides on the stock - four slots for square stock, six slots for hex stock.

In use, the corners of the stock fit into the slots and the curved surfaces of the cylindrical bore clamp down on the faces of the stock.  Not as secure as a proper square or hex collet but adequate for light work.

John supplies an equation for calculating the size of the required bore as a function of the number of polygon sides, the across flats dimension of the stock and the slot width.

I wrote a short program to implement this equation so I could try some test cases in my own shop.  HSMs who are dumbfounded by equations may find this progrm useful so I'm putting it on my site.

Note that the program allows one to specify any number of sides for the polygon.  This despite the fact that John only addressed four and six sided stock.  The equation is only valid for stock with an even number of sides. Octagonal stock is a possibility although cutting eight slots is probably the practical upper limit of what's possible.  IOW, your answer to the first question the program asks should be either 4,6 or 8.
