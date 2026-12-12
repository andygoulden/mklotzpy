# Depth of thread

Thread depth for sharp and flat crests and roots, straight in or along the compound.

Depth of thread for screwcutting on the lathe, for every combination of sharp and flat crests and
roots, both straight in and along a compound slide set over at an angle.

## How it works

The height of a sharp V thread is `H = P / (2 tan(A/2))`, or `0.866 P` for 60° threads. The American
National / Unified flats remove part of it:

| Crest | Root | Depth |
|---|---|---|
| sharp | sharp | H |
| flat | flat | 5/8 H |
| sharp | flat | 3/4 H |
| flat | sharp | 7/8 H |

When feeding with the compound set at angle `C`, the slide must move `depth / cos C`. For thread angles
other than 60° the flats may not follow these proportions, so use only the sharp-sharp figure.

![Thread form](dot.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Thread angle | 60 deg | `ta` |
| Threads per inch | 20 tpi | `tpi` |
| Compound rest angle | 29 deg | `rang` |

## Example

With the starting values above:

```text
Pitch                                          = 0.05000 in/thread

Depth of thread           Straight in (in)  Compound at 29 deg (in)
------------------------  ----------------  -----------------------
Sharp crest - sharp root           0.04330                  0.04951
Flat crest - flat root             0.02706                  0.03094
Sharp crest - flat root            0.03248                  0.03713
Flat crest - sharp root            0.03789                  0.04332
Double depth, sharp crest - sharp root         = 0.08660 in
Major diameter less pitch diameter (P/8 crest) = 0.0325 in
Threading dial                                 = any line
```

## Running it

Choose it in the Windows program, or run `python dot.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python dot.py name=value`.
