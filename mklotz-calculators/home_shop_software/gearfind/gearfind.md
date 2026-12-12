# Gears for a ratio - up to four pairs

Search for gear trains of one to four pairs that give a ratio.

Search for trains of one, two, three or four pairs of gears giving a ratio, when you are free to make
or buy gears of any size between two limits.

Begin with a generous error and a narrow range of teeth, then tighten up. The search time grows
quickly with the number of pairs.

## How it works

The original was a brute-force search of every arrangement. This one sorts the products of the gears
and looks up matches, so it is far faster, and it lists each set of gears once rather than in every order.

![Best train](gearfind.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Desired ratio | 1.9945 | `ratio` |
| Allowable ratio error | 0.01 % | `err` |
| Maximum number of gear pairs | 2 | `pairs` |
| Minimum number of gear teeth | 16 | `gmin` |
| Maximum number of gear teeth | 40 | `gmax` |

## Example

With the starting values above:

```text
Desired ratio                = 1.994500
Solutions found              = 14
Best gears (driver : driven) = 33:21  33:26
Ratio they give              = 1.994505
Error                        = 0.000275 %

2 pairs of gears
Gears            Ratio  Error %
------------  --------  ---------
33:21  33:26  1.994505  +0.000275
31:16  35:34  1.994485  -0.000737
31:17  35:32  1.994485  -0.000737
18:19  40:19  1.994460  -0.002014
20:19  36:19  1.994460  -0.002014
24:19  30:19  1.994460  -0.002014
36:19  40:38  1.994460  -0.002014
18:16  39:22  1.994318  -0.009116
26:16  27:22  1.994318  -0.009116
27:16  39:33  1.994318  -0.009116
27:22  39:24  1.994318  -0.009116
36:22  39:32  1.994318  -0.009116
35:18  40:39  1.994302  -0.009928
35:26  40:27  1.994302  -0.009928
```

## Running it

Choose it in the Windows program, or run `python gearfind.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearfind.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Evan Williams, in Canada, is planning on building an orrery.  To do this he needs a gear train which will yield a ratio of 1.9945 with 0.01% accuracy. If he had a selection of gears he might use, he could attack this problem with my GEARATIO program.

But he's willing to fabricate whatever gears are needed so the "selection" consists of *any* gears between some minimum and maximum tooth count (dictated by geometry and available gear fabrication tooling).  GEARATIO just isn't the right tool to deal with this variant of the problem.

If one is mathematically adept, one can solve this problem by judicious use of my RFRAC and FACTOR programs.  However, that procedure depends on a bit of mathematical insight and so is difficult to generalize for the naive user.

So I wrote this program, GEARFIND.  Given the desired ratio, the allowable tolerance on that ratio, and the minimum and maximum tooth count for the gears, GEARFIND will laboriously search through all possible combinations of 1,2,... gear pairs (up to a user-specified maximum) finding all the arrangements that yield the desired ratio within the tolerance (assuming any exist).

GEARFIND is an exhaustive search program.  Very inelegant but very thorough. With fast, modern computers, we can get away with such a brute force approach. Plus, the user will only run the program once or twice to get a solution (if one exists for his chosen input) so it's reasonable to make him wait a bit for a solution that he might be unable to find on his own.

Since it's brute force, some care should be exercised in setting the inputs. Start off with a large tolerance and a relatively small difference between the minimum and maximum gear tooth counts.  Once you have a tooth count span that seems to yield solutions, work your way up to the desired tolerance.  Execution time will increase dramatically if you choose to select a maximum of three gear pairs.  Exhaust your possibilities with two pairs before trying this alternative.  (More than three pairs are possible but the run time will make that impractical.)

The program writes any solutions it finds to a file (GEARFIND.OUT).  To alert the user that something is indeed happening, it writes the cardinal number of the solution to the screen whenever one is found.  If the user loses patience during this process, hitting any key will abort the run.

10/03 Update:

I've had several comments on how slow GEARFIND is.  Well, it can be slow but it's infinitely faster than anyone could do this problem by hand.  Since you're unlikely to use this program very often, waiting a bit for a solution shouldn't be that terrible.  Nevertheless, I decided to see what could be done to speed things up a bit.

For more than one pair of gears, the problem becomes one of trying to obtain two or more unknowns (the individual gear pair ratios) from a single known (the desired ratio).  There is no analytic way to solve that problem.  At least one of the gear pair ratios must be chosen arbitrarily.

For two gear pairs, once the ratio of the first pair is arbitrarily chosen, the ratio of the second pair can be solved for analytically - the product of the two pair ratios must equal the desired ratio.  We can then use the continued fraction technique of RFRAC to find the (integer tooth count) gears needed for the second ratio.

The program GEARF2 does what I described above.  Its advantage is that it is much faster than GEARFIND.  Its disadvantage is that it only considers two gear pairs.

9/04 Update:

I added GEARF1 which is similar to GEARF2 but addresses only one pair of gears.
