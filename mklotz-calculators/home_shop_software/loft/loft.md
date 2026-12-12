# Length of thread engagement

Minimum thread depth so that the screw breaks before the thread strips.

How deep must a screw go into a tapped hole so that the screw breaks before the threads strip? This is the
minimum length of engagement.

## How it works

The tensile area of the screw is `At = π/4 (D - 0.938194 p)²`. The thread's shear area must be twice that, so
the length is `2 At / (½ π (D - 0.64952 p))`.

This assumes that the screw and the hole are the same material. If the screw is stronger, multiply the
length by `J`, the screw's tensile strength divided by the hole's.

![Screw in a tapped hole](loft.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Units | Inches<br>*choices: Inches (`i`), Metric (`m`)* | `units` |
| Basic diameter of screw | 0.25 in | `di` |
| Pitch of screw | 20 tpi | `tpi` |
| Basic diameter of screw *(not always shown)* | 4 mm | `dm` |
| Pitch of screw *(not always shown)* | 0.7 mm | `pm` |
| Screw strength / hole strength (J) | 1 | `j` |

## Example

With the starting values above:

```text
Length of thread engagement       = 0.1896 in
Number of threads engaged         = 3.7923
Pitch circle diameter of thread   = 0.2175 in
Screw tensile area                = 0.0324 in²
Thread shear area per unit length = 0.3417 in²/in
```

## Running it

Choose it in the Windows program, or run `python loft.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python loft.py name=value`.
