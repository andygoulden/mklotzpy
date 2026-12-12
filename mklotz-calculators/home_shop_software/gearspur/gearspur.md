# Spur gear from two dimensions

Give any two of OD, teeth, pitch, module or pitch diameter to get the rest.

Work out all the main dimensions of a spur gear from any two that you know. It is useful for
identifying an unknown gear (count the teeth and measure the outside diameter) as well as for making
a new one. Leave the items you don't know blank.

## How it works

`pitch diameter = N / P` and `outside diameter = (N + 2) / P`, where `P` is the diametral pitch and
`module = 25.4 / P`. The whole depth is `2.2/P + 0.002` in for pitches up to 20, or `2.157/P` for finer ones.
The Brown & Sharpe cutter number depends only on the number of teeth.

![Gear dimensions](gearspur.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Units for diameters | Inches<br>*choices: Inches (`i`), Millimetres (`m`)* | `units` |
| Outside diameter of gear | 2.35 | `od` |
| Number of teeth | 45 | `n` |
| Diametral pitch | (blank) | `p` |
| Module | (blank) | `mod` |
| Pitch diameter | (blank) | `pd` |

## Example

With the starting values above:

```text
Number of teeth              = 45
Diametral pitch              = 20.0000
Module                       = 1.2700
Outside diameter             = 2.3500 in = 59.6900 mm
Pitch diameter               = 2.2500 in = 57.1500 mm
Addendum                     = 0.0500 in = 1.2700 mm
Dedendum                     = 0.0620 in = 1.5748 mm
Whole depth                  = 0.1120 in = 2.8448 mm
Circular pitch               = 0.1571 in = 3.9898 mm
Tooth thickness              = 0.0754 in = 1.9151 mm
Brown & Sharpe cutter number = 3
```

## Running it

Choose it in the Windows program, or run `python gearspur.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearspur.py name=value`.
