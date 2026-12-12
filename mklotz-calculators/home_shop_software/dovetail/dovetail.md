# Dovetail measurement with pins

True dovetail widths from a measurement over or between round pins.

Measure a dovetail accurately by laying two round pins in its corners and measuring over them (male
slide) or between them (female slide). Working to a pin measurement is far more reliable than trying to
measure the sharp, sloping edges directly.

## How it works

A pin of diameter `D` in a corner of angle `A` sits so that its far side is
`(D/2)(1 + 1/tan(A/2))` from the corner. Twice that is subtracted (male) or added (female) to the
pin measurement to give the width at the base. The width at the other face follows from the height
and `tan A`.

![Male dovetail, pins outside](dovetail.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Dovetail | Male (measure over pins)<br>*choices: Male (measure over pins) (`m`), Female (measure between pins) (`f`)* | `kind` |
| Dovetail angle | 60 deg | `angle` |
| Pin diameter | 0.375 | `pin` |
| Height or depth of dovetail | 0.5 | `h` |
| Measurement across or between pins | 2.5 | `x` |

## Example

With the starting values above:

```text
Width across top of dovetail    = 2.0528
Width across bottom of dovetail = 1.4755
Allowance for pins              = 1.0245
```

## Running it

Choose it in the Windows program, or run `python dovetail.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python dovetail.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

One way to measure a dovetail is to put cylindrical pins into the angles of the dovetail and measure across the pins.  Knowing the dovetail angle and the diameter of the pins, it is then possible to derive the measurements across the top and bottom of the dovetail.

This program implements the calculations for this operation.

Any type of units may be used for the inputs so long as the user is consistent and doesn't mix units.  Output units will be the same as the input units used.
