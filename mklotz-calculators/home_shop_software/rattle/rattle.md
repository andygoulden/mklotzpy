# Bore diameter by rattling a stick

Measure a large bore from a stick's length and its side-to-side swing.

Measure a large bore with a stick. Cut a rod slightly shorter than the bore and round or point its ends. Hold one end still
against the bore and see how far the other end can swing from side to side, then this turns the length and the swing into the
diameter. Guy Lautard describes it in *The Machinist's Bedside Reader 1*, page 11.

It also works for inside calipers, which are less likely to be sprung out of true if you set them to rattle slightly.

## How it works

At each end of its swing the stick is a chord of the bore, leaning at `t` to the diameter through the fixed end, where
`sin t = swing / (2 × stick)`. So `diameter = stick / cos t`.

The DOS version used a slightly different approximation, which agrees to about a millionth of the diameter.

![Stick rattling in the bore](rattle.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Length of stick or caliper setting | 4 | `stick` |
| Rattle distance (peak to peak) | 0.2 | `rattle` |

## Example

With the starting values above:

```text
Diameter                                  = 4.001251
Diameter - stick                          = 0.001251
Change in diameter for 1% error in rattle = 0.000025
```

## Running it

Choose it in the Windows program, or run `python rattle.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python rattle.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

In his book, "Home Machinist's Bedside Reader #1 (pg. 11)", Guy Lautard describes a technique for measuring a large bore when you don't have a set of calipers large enough to span the diameter.

Basically, you cut a "stick" to a length slightly less than the diameter of the bore and provide it with rounded or pointed ends.  Inserted in the bore, this stick will "rattle" back and forth a (hopefully small) amount. You measure the peak-to-peak rattle and then use a formula to calculate the actual diameter.  Lautard gives a formula but it looks like an approximation to me - although I haven't examined it closely.

If the rattle distance is small compared to the diameter of the bore, the stick length itself is a very accurate approximation of the bore diameter.

I wrote RATTLE.EXE to accurately compute the diameter given the stick and rattle lengths in order to evaluate this procedure.  You can use it to calculate the diameter if you need to use this procedure.

BTW, this is the way I was taught to use internal calipers.  If you try to set the calipers to the actual diameter, you're very likely to spring them slightly.  When withdrawn from the bore to be measured, they will unspring slightly thus affecting the reading.  Better to set them so they "rattle" slightly in the hole and then measure them.  RATTLE will prove to you that, if you make the rattle very small, the difference between the measured caliper distance and the actual diameter will be very small indeed.
