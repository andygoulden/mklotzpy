# Differential dividing head

Plate, increment and gears for awkward numbers of divisions.

Some numbers of divisions, usually large primes, cannot be made with the plates that came with a
dividing head. A *differential* dividing head solves this by gearing the hole plate to the spindle so
that the plate itself creeps round as you index.

The data block lists the worm ratio, the holes in the rapid-index plate (`-1` if none), the available
hole circles, a line with `-1`, and then the gears supplied with the head.

## How it works

If an ordinary solution exists it is given first. Otherwise a nearby number of divisions `N'` is
chosen that the plate can do, and the plate is geared to the spindle to correct the difference. The
gear ratio needed is `|N' - N| × worm ratio / N'`. When `N'` is larger than `N` the plate must turn
the same way as the crank; when it is smaller it must turn the opposite way. Add idler gears to get
the right direction.

![Gears between spindle and hole plate](ddh.svg)

![Dividing head hole plate](ddh-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of workpiece divisions | 67 | `n` |
| Maximum gear pairs to examine | 1 | `pairs` |
| Allowable gear ratio error | 0.01 % | `acc` |
| Worm ratio, rapid index, plates, -1, gears | data in `DDH.DAT` | `data` |

## Example

With the starting values above:

```text
Worm gear ratio          = 40:1
Crank turns per division = 40/67 = 0.59701493
No simple solution: it would need a plate with a multiple of 67 holes.

Best differential solution
--------------------------
Hole plate               = 21
Indexing increment       = 12 holes
Gears (spindle to plate) = 48:28
Plate turns              = same as crank

3 differential solution(s), best first
Plate  Increment  Gear ratio  Plate turns        Driver:driven  Actual ratio  Error %
-----  ---------  ----------  -----------------  -------------  ------------  --------
   21         12    1.714286  same as crank      48:28              1.714286  0.00E+00
   43         26    0.511628  opposite to crank  44:86              0.511628  7.77E-13
   49         28    1.714286  same as crank      48:28              1.714286  0.00E+00
```

## Running it

Choose it in the Windows program, or run `python ddh.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ddh.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Richard in the UK bought a differential dividing head (DDH) and wondered if it would be possible to write a program to sort out the gearing to be used for various numbers of divisions.

For those who don't know, a DDH, in addition to the hole plates of a typical DH, has the ability to add gearing between the spindle and the hole plate so, as the spindle is turned, the hole plate turns too - at a rate which is some fraction of the spindle rate determined by the gear ratio used.  This differential motion between the spindle and hole plate allows one to achieve divisions not possible using just the hole plates alone without the gearing. (Differential indexing is discussed at length in Machinery's Handbook.)

The available hole plates and gears are entered in the data file.  When the program runs, it asks for the number of divisions required.  First it attempts to produce a conventional (i.e., non-differential) solution without employing the gears.  (See DIVHEAD for a more complete description of how that process works.)  If that process fails, it attempts to generate feasible differential solutions.  These are output to an ASCII data file.  It's quite possible that there may be many combinations of hole plate and gears that produce the required divisions.  It's left to the user to select which of these he wants to implement.

Note that the direction of rotation of the hole plate wrt the crank rotation is important - it's specified for each solution in the output file.  It will be necessary for the user to fit whatever idler gears are required to achieve the proper direction of rotation.

When the program begins to hunt for a differential solution, it requests two pieces of information - the number of gear pairs to examine and the allowable accuracy in matching the mathematically required ratio with the gear train. Start by having the program examine only one gear pair (the default).  If that doesn't produce an acceptable solution, try two pairs but expect to wait a few moments.  The possibilities that the program must examine increase geometrically with the number of pairs allowed.  While it's possible to specify more than two gear pairs, I doubt that the geometry of the tool would allow mounting that many gears.

The allowable accuracy chosen depends on the user's requirements.  The default (0.01%) is a good place to start.  This input can be set to zero to obtain only gear solutions that perfectly duplicate the mathematical ratio required (assuming that the gears so required are part of the set specified in the data file.)

I've never used a tool like this so, if I've gotten something wrong or left out some useful data, please contact me (mklotz@alum.mit.edu) and set me straight.
