# Taper measurement with a V-block

Measure or set a conical part with a V-block and sine bar.

Measure the angle of a tapered round part accurately. Lay it in a precision V-block on a sine bar, and adjust
the stack under the sine bar until an indicator reads the same all along the top of the part.

Give the stack height to find the part's taper, or the taper to find the stack to set. The stack is also
made up from a standard 81-piece inch gauge-block set. The method is in *Machinery's Handbook*.

## How it works

With V-block angle `D` and part angle `A`, the part's centre line slopes at `C` to the V, where
`sin C = sin(A/2) / sin(D/2)`. The top of the part is level when the sine bar is at `B = C + A/2`. In reverse,
`tan(A/2) = sin B / (cos B + 1/sin(D/2))`.

![Part in V-block on sine bar](mtaper.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| V-block included angle (D) | 90 deg | `D` |
| Sine bar length (L) | 5 in | `L` |
| Find | Part angle from stack height<br>*choices: Part angle from stack height (`a`), Stack height from part angle (`h`)* | `find` |
| Stack height | 0.9947 in | `h` |
| Part included angle *(not always shown)* | 9.5 deg | `A` |

## Example

With the starting values above:

```text
Taper included angle (A)     = 9.4998 deg
                             = 9° 29' 59"
Sine bar stack height        = 0.9947 in
Taper half angle (A/2)       = 4.7499 deg
Sine bar angle (B)           = 11.4750 deg
Angle between part and V (C) = 6.7251 deg
Taper on diameter            = 1.9942 in/ft
```

## Running it

Choose it in the Windows program, or run `python mtaper.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python mtaper.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Machinery's Handbook outlines a procedure for accurately measuring the included angle of a tapered cylindrical part.  In the 23rd edition it's on page 685.

Basically, the tapered part is placed on a precision V-block whose V angle (D) is known.  The V-block is placed on a sine bar and the sine bar stack adjusted until an indicator swept across the top of the part shows no deviation.  Knowing the V block angle (D) and the sine bar angle (B), the included angle of the tapered part (A) can be found from a moderately complex formula (which the program implements).  Also found is the angle (C) between the part centerline and the surface of the sine bar.
