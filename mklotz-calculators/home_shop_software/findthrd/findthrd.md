# Thread identifier

Identify an unknown thread from its diameter and/or pitch, from about 400 standards.

Identify a mystery thread. Measure its outside diameter, its pitch, or both, and this searches Andy
Pugh's table of about 400 standard threads, including many obsolete British ones.

## Thread names

ADM Admiralty, BA British Association, BRASS brass thread, BSF British Standard Fine, BSP pipe, CEI cycle,
GAS brass pipe, HOLTZ Holtzapffel, LOEW Löwenherz, M ISO metric, PEND watch pendant, PROG Progress, SPARK
spark plug, THURY Swiss screw thread, UNC / UNF / UNEF Unified coarse / fine / extra fine, WALTH Waltham,
WHIT Whitworth, W.INS Whitworth instrument, WPIPE Whitworth pipe.

The original could search by diameter or by pitch; this version can also use both together, which
usually leaves only one or two candidates. A worn thread measures a little under its nominal size.

![Closest match: 6-32 ASME](findthrd.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Thread diameter | 0.138 | `d` |
| Diameter units | inches<br>*choices: inches (`in`), millimetres (`mm`)* | `du` |
| Thread pitch | (blank) | `p` |
| Pitch units | threads per inch<br>*choices: threads per inch (`tpi`), millimetres (`mm`)* | `pu` |
| Allowable error | 1 % | `tol` |
| Thread table | data in `FINDTHRD.DAT` | `data` |

## Example

With the starting values above:

```text
Matching threads = 6

Best match first
Name         Diam (in)  Pitch (tpi)  Diam (mm)  Pitch (mm)  Core dia (in)
-----------  ---------  -----------  ---------  ----------  -------------
6-32 ASME       0.1380        32.00      3.505       0.794  0.0974
6-32 UNC        0.1380        32.00      3.500       0.794  0.1000
6-36 ASME       0.1380        36.00      3.505       0.706  0.1019
6-40 ASME       0.1380        40.00      3.505       0.635  0.1055
M3.5 Coarse     0.1380        42.30      3.500       0.600  0.1090
3.5 LOEW        0.1378        42.30      3.500       0.600  0.1024
```

## Running it

Choose it in the Windows program, or run `python findthrd.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python findthrd.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Andy Pugh, UK, has compiled a table of ~400 "standard" threads arranged in order of size (from 10 Whitworth instrument (0.010" dia.) up to 6" Gas) identified by type.  A very handy tool for identifying 'mystery' threads one might encounter - especially when dealing with British equipment.

The list is a bit tiresome to search by hand if one is trying to identify an unknown thread.  I wrote a program to search it using either major diameter or pitch as the search argument.
