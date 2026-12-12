# Small shop calculators

Ratios, parallel sums, RSS, statistics, angles, screw sizes, scaling.

Ten small calculators that come up all the time in the shop:

* **Ratio**: solve `a/b = c/d` for the one you don't know.
* **Parallel sum**: `1/Z = 1/x1 + 1/x2 + ...`, for resistors in parallel, springs in series or lenses.
* **RSS**: `sqrt(x1² + x2² + ...)`, for combining independent tolerances.
* **RMS**: `sqrt((x1² + x2² + ...) / n)`.
* **Statistics**: largest, smallest, median, mean and standard deviation.
* **Angles**: degrees, minutes and seconds to decimal degrees, and back.
* **Screw numbers**: the major diameter of a numbered American screw, `0.060 + 0.013 × number` inches.
* **Interpolation** between two known points.
* **Scaling** from a drawing to the real thing.

For the ones that take a list, type the numbers with spaces or commas between them. To take out a number you regret, just delete it; there is no need to enter it as a negative, as in the DOS version.

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Calculation | Ratio: a/b = c/d<br>*choices: Ratio: a/b = c/d (`ratio`), Parallel sum: 1/Z = 1/x1 + 1/x2 + ... (`par`), RSS: root of sum of squares (`rss`), RMS: root of mean square (`rms`), Statistics: mean, median, deviation (`stat`), Degrees, minutes, seconds to decimal (`dms`), Decimal degrees to deg, min, sec (`deg`), Screw number to major diameter (`screw`), Interpolation (`interp`), Scaling from a drawing (`scale`)* | `op` |
| a | 3 | `a` |
| b | 4 | `b` |
| c | 6 | `c` |
| d | (blank) | `d` |
| Numbers *(not always shown)* | 10, 20, 30 | `list` |
| Degrees *(not always shown)* | 30 deg | `dd` |
| Minutes *(not always shown)* | 15 min | `mm` |
| Seconds *(not always shown)* | 45 sec | `ss` |
| Angle *(not always shown)* | 30.2625 deg | `ang` |
| Screw number *(not always shown)* | 10 | `sn` |
| X1 *(not always shown)* | 2.3 | `x1` |
| Y1 *(not always shown)* | 0.832909 | `y1` |
| X2 *(not always shown)* | 2.5 | `x2` |
| Y2 *(not always shown)* | 0.916291 | `y2` |
| x to find y for *(not always shown)* | 2.4 | `xi` |
| Length of a known object on the drawing *(not always shown)* | 0.25 in | `draw` |
| Real length of that object *(not always shown)* | 12 in | `real` |
| Length of another object on the drawing *(not always shown)* | 0.1 in | `xd` |

## Example

With the starting values above:

```text
d = 8
```

## Running it

Choose it in the Windows program, or run `python scalc.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python scalc.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

With a programmable calculator, it's easy to throw together a small program to do some offbeat calculation, such as 1/Z = 1/z1 + 1/z2 + ... + 1/zn.  However, not everyone has a programmable calculator and many who do can't figure out how to write a program.  Sometimes the calculator isn't to hand.

To make things easier for myself when working at the computer, I collected all my little calculator programs into one computer program so they're available at the touch of a (few) keys.

The individual calculators are pretty much self-explanatory.  The only thing remarkable is the use of negative values in:

```text
RSS = sqrt (x1*x1 + x2*x2 + ...)
RMS = sqrt [(x1*x1 + x2*x2 + ...)/n]
```

to 'remove' a (presumably erroneously entered) value.

If you have a favorite calculation that you'd like to see added to this little program, send it along (mklotz@alum.mit.edu) and I'll add it.
