# Knurling diameter

Adjust the workpiece diameter so a knurl tracks perfectly.

A knurl tracks cleanly only if a whole number of its teeth fits round the work. Otherwise the second
turn falls between the marks of the first and the pattern is spoiled. This gives the nearest diameter at or
below your nominal size that will knurl properly.

## How it works

The tooth spacing of the wheel is `π × wheel diameter / teeth`. The work's circumference must be a whole
multiple of that spacing.

![Knurling wheel and work](knurl.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of knurl wheel | 0.625 in | `dk` |
| Number of teeth on knurl wheel | 40 | `nk` |
| Nominal diameter of workpiece | 0.87 in | `d0` |

## Example

With the starting values above:

```text
Workpiece diameter for perfect knurling = 0.859 in
Next size up                            = 0.875 in
Spacing between knurl teeth             = 0.049 in
Crests formed round the workpiece       = 55
Required workpiece circumference        = 2.700 in
```

## Running it

Choose it in the Windows program, or run `python knurl.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python knurl.py name=value`.
