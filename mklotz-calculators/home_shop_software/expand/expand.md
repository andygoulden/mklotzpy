# Thermal expansion

Length change from temperature change, or the other way round, for many materials.

How much does a part grow when it warms up, or how hot must it be to grow by a given amount? Useful
for shrink fits and for judging the effect of temperature on measurements.

The data block lists materials as `name, coefficient` in parts per million per °F. Choose *Other* to
type in a coefficient.

## How it works

`change in length = coefficient × length × change in temperature`

![Thermal expansion](expand.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Material | Aluminum | `mat` |
| Coefficient of expansion *(not always shown)* | 10 ppm/degF | `cte` |
| Nominal length of object | 1 in | `length` |
| Find | Length change<br>*choices: Length change (`l`), Temperature change (`t`)* | `find` |
| Temperature change | 100 degF | `dt` |
| Length change *(not always shown)* | 0.0001 in | `dl` |
| Materials: name, ppm/degF | data in `EXPAND.DAT` | `data` |

## Example

With the starting values above:

```text
Coefficient of expansion = 12.44 ppm/degF
                         = 22.39 ppm/degC
Length change            = 0.001244 in
Temperature change       = 100.00 degF
                         = 55.56 degC
```

## Running it

Choose it in the Windows program, or run `python expand.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python expand.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

For linear expansion, the relevant equation is:

```text
dlength = rho * length * deltat
```

where:

```text
length = nominal length of object (in)
dlength = change in nominal length (in)
rho = coefficient of linear thermal expansion (ppm/degF)
deltat = change in temperature (degF)
```

The values reported for rho in the literature vary all over the map.  I've tried to average values from a number of sources to get representative numbers. However, for precise work, the user is encouraged to obtain an accurate value for his particular material and enter that via the user option supplied. Alternatively, the number can be entered into the data file as a new entry and used that way.
