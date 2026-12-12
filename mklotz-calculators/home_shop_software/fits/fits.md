# Shaft and hole fits

Shaft size for anything from a shrink fit to a large clearance.

How much larger or smaller than its hole should a shaft be? Choose the kind of fit and the nominal size.
The figures come from Tubal Cain's *Model Engineer's Handbook* and are intended for model and general
workshop use.

The data block lists each fit as `name, constant, allowance`, with the constant in thousandths of an inch
and the allowance in thousandths per inch of diameter.

## How it works

Bore or ream the hole to its exact nominal size, then make the shaft
`nominal + (allowance × nominal + constant) / 1000`. Positive values give interference (the shaft is
bigger than the hole) and negative values give clearance.

![Shaft in hole](fits.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Fit desired | Push<br>*choices: Shrink (`0`), Force (`1`), Drive (`2`), Push (`3`), Slide (`4`), Precision Running (`5`), Close Running (`6`), Normal Running (`7`), Easy Running (`8`), Small Clearance (`9`), Large Clearance (`10`)* | `fit` |
| Nominal diameter of shaft | 1 in | `d` |
| Fits: name, constant, allowance | data in `FITS.DAT` | `data` |

## Example

With the starting values above:

```text
Shaft diameter for Push fit = 0.99950 in
Hole diameter               = 1.00000 in
Clearance                   = 0.50 thousandths

All fits at this size
Fit                Shaft (in)  Shaft - hole (thou)
-----------------  ----------  -------------------
Shrink                1.00200  +2.00
Force                 1.00125  +1.25
Drive                 1.00075  +0.75
Push                  0.99950  -0.50
Slide                 0.99925  -0.75
Precision Running     0.99885  -1.15
Close Running         0.99860  -1.40
Normal Running        0.99750  -2.50
Easy Running          0.99625  -3.75
Small Clearance       0.99500  -5.00
Large Clearance       0.99200  -8.00
```

## Running it

Choose it in the Windows program, or run `python fits.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python fits.py name=value`.
