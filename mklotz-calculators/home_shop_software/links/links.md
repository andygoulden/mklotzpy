# Tapered links

Shim size and angles for milling tapered, round-ended links.

Make tapered links with rounded ends, such as engine valve gear. Drill both holes, put a close-fitting pin
through each, and rest the pins on top of the vice jaws with a shim under the small-end pin. A flat milling
cut then gives one tapered side. Turn the link over and repeat, then round the ends.

## How it works

The tapered side leans by `asin((R2 - R1) / L)`, where `R1` and `R2` are the end radii and `L` is the
distance between holes. The shim is `R2 - R1 + (D2 - D1)/2`, which also allows for the different
hole sizes.

![Finished link](links.svg)

![Set up on the vice for milling](links-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Small end radius | 0.125 in | `r1` |
| Small end hole diameter | 0.125 in | `d1` |
| Big end radius | 0.1875 in | `r2` |
| Big end hole diameter | 0.1875 in | `d2` |
| Distance between hole centres | 1 in | `l` |

## Example

With the starting values above:

```text
Shim under small-end pin    = 0.0938 in
Angle of tapered side       = 3.58 deg
Included angle of small end = 172.83 deg
Included angle of big end   = 187.17 deg
```

## Running it

Choose it in the Windows program, or run `python links.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python links.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Many of the engines and models I make require links - basically a flat piece of metal that holds two holes apart at a specified distance.  In most cases, each end of the strip of metal is radiused and the link is tapered such that the tapered sides blend nicely into the radii at each end.

I generally make these as follows.  Drill the two holes at the specified separation in a rectangular strip of metal.  Put close-fitting pins in each hole and place in milling machine vise so pins sit horizontally on the vise jaws and support the metal strip between the two vise jaws.  Put a shim under the small end pin so a horizontal pass with the mill will produce the required angle.  Repeat for other side of link so link is properly tapered.  I then use a radiusing tool of my own design to form the required radii on each end.

I got tired of rederiving the equations needed to make the calculations associated with this procedure so I wrote the included program.  Given the description above, the program should be self-explanatory.  If not, email me at mklotz@alum.mit.edu.
