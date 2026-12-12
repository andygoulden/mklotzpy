# Marv Klotz's workshop calculators

Python versions of the 133 DOS calculators that Marvin W. Klotz wrote for home machinists, with a Windows program that puts them all in one window. The originals are in [archived_utilities](../archived_utilities).

[index.md](index.md) lists every calculator, with a link to its page.

## Using it

**On Windows**, run `Mklotz Calculators.exe`. The exe is not kept in this repository; see below for how to build it. Once built, it needs no installation and no Python. There is a tab for each group, a list of calculators down the left side, and a search box above the list. Answers and drawings update as you type. **Help** (or F1) shows the notes for a calculator.

The exe is not signed, so Windows may show a "Windows protected your PC" message the first time it runs.

**With Python 3.10 or later** (with Tk, which the python.org installer includes) nothing else has to be installed:

    python calculators.py                                          the full window
    python home_shop_software/boltcirc/boltcirc.py                 one calculator in its own window
    python home_shop_software/boltcirc/boltcirc.py --cli           questions in the terminal, like the DOS program
    python home_shop_software/boltcirc/boltcirc.py n=8 r=2.5       straight to the answer
    python home_shop_software/boltcirc/boltcirc.py --help          the names of the inputs

## What is here

| | |
| --- | --- |
| `home_shop_software`, `mathematical_software`, `miscellaneous_software` | One folder per calculator, as in the original collection: the `.py` program, its `.DAT` data, a `.md` page with the notes, and pictures |
| `mklotz` | Code the calculators share: inputs and results, drawings, the window |
| `tests` | `python tests/test_calculators.py` |
| `tools` | `build_exe.py` makes the exe, `make_docs.py` refreshes the pages and diagrams, `make_icon.py` draws the icon |

Each page keeps Marv's own text under "Original notes". Where there was no text file, the page was written from the program itself. Two folders in the home shop group, `data` and `hints`, hold reference pages only.

The calculators use each `.DAT` file as their starting data. In the window, you can edit the data, open a file of your own, or save your version.

To rebuild the exe after a change:

    python -m pip install pyinstaller
    python tools/build_exe.py

## How the answers were checked

Marv's C programs were compiled and run with the same inputs as the Python versions, and the printed numbers were compared. `tests/original_answers.json` holds the results for 99 of the 133 calculators. The others, such as the interactive ones and those that print only whole numbers or text, were checked in other ways: side by side by eye, against known values, or against the examples in the notes. They have had less checking.

## Where the answers differ from the originals

Mistakes put right:

| Calculator | Change |
| --- | --- |
| atmos76, temp, rpc | 0 °C is 273.15 K (the originals used 273.18 or 273.16) |
| cep | The rotated axes were wrong when the two errors are correlated |
| cone | The "included angle" was half the angle |
| conrod | One clearance distance divided by the cosine where it should multiply |
| curfit | The adjusted fit figure counted one term too few, and mixed logarithms with plain values. Points that a curve cannot use are left out, with a warning |
| cutlist | Missed the last entry |
| doomsday | The leap-year test was wrong for century years. BC years and a choice of calendar change are new |
| ftaper | Taper is twice the tangent of the half angle, not twice the sine |
| gas | The unit labelled kPa was really MPa |
| gearpa | A typing error in the table, 53 for 63 |
| loft | The pitch diameter was labelled in² |
| mandrel | The phosphor-bronze constants were wrong. They now come from a published fit to the data in Kozo Hiraoka's article, so treat the result as a starting point |
| pcd | Labels put right |
| polycone | The area of each face was half what it should be |
| unit | Wrong values for the hand, pennyweight, neutron mass, square degree, light year, parsec, BTU and newton metre |
| 234 | Solves every quartic. The original could give up on some |

Same idea, worked more exactly: bucket, buoy, dipstick and rattle use exact formulas or finer steps. mtaper and sinebar round the stack of blocks to the nearest size instead of rounding down.

Changed to suit a window:

- change, changex, ddh, gearatio, gearfind and gearf2 list each set of gears once, best first.
- Calculators where you enter what you know (triangle, sphere, cseg and others) want exactly the number of values they need, with the rest left blank.
- scalc, mix and xymwk are forms instead of keyboard-driven screens.
- photo, which captured the DOS screen, adds results to `PHOTO.TXT` in your Documents folder.
- links starts with different example sizes.

Check any result that matters before you cut metal.

## Credits and licence

The programs and notes are the work of Marvin W. Klotz, who gave them away for many years. Andy Goulden preserved them at [github.com/andygoulden/mklotzpy](https://github.com/andygoulden/mklotzpy), with Marv's permission to convert and share them. The code written for the Python versions is under the repository's [MIT licence](../LICENSE).
