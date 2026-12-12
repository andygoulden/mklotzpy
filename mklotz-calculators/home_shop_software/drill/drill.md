# Drill and tapping-drill finder

Nearest drill, drill sizes, tapping drills for any % of thread, and step-drilling plans.

The drill chart, made interactive. It can:

* find the nearest drill to a hole size
* find the size of a drill from its number, letter, fraction or metric name
* choose a tapping drill for any tap and any percentage of thread
* choose the drill for thread-*forming* (roll) taps
* plan a sequence of drills for opening up a large hole in steps

Edit the data block so that it lists only the drills you own. Each line is `name <tab> size in inches`.

## How it works

Tapping drill = `D - K × (%/100) / tpi`. `K` is 1.299 for the American National form (and the sharp
crested threads that most taps cut) or 1.083 for the Unified and ISO forms. Most published charts match
1.299 at 75%. For forming taps it is `D - 0.0068 × % / tpi`. In step drilling, each drill removes about the
same share of the hole's area.

| Material | Suggested % of thread |
|---|---|
| Mild and untreated steel | 60 - 65 |
| High carbon or stainless steel | 50 |
| High speed steel | 55 |
| Free-cutting stainless | 60 |
| Cast iron | 70 - 75 |
| Wrought aluminium | 65 |
| Cast aluminium | 75 |
| Copper | 60 |
| Free-cutting brass | 70 |
| Drawn brass | 65 |
| Manganese bronze, Monel | 55 - 60 |
| Nickel silver | 50 - 60 |

![Neighbouring drill sizes](drill.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| What to find | Find drill from hole size<br>*choices: Find drill from hole size (`d`), Find size from drill name (`s`), Tapping drill (`t`), Drill for thread-forming tap (`f`), Step drilling plan (`x`)* | `op` |
| Hole size | 0.2 in | `size` |
| Drill name *(not always shown)* | F | `name` |
| Tap *(not always shown)* | Inch<br>*choices: Inch (`i`), Metric (`m`)* | `units` |
| Tap diameter *(not always shown)* | 1/4 in or # | `tdi` |
| Threads per inch *(not always shown)* | 20 tpi | `tpi` |
| Tap diameter *(not always shown)* | 6 mm | `tdm` |
| Pitch of tap *(not always shown)* | 1 mm | `pm` |
| Thread form *(not always shown)* | American National / standard (1.299)<br>*choices: American National / standard (1.299) (`n`), Unified / ISO (1.083) (`u`)* | `form` |
| Depth of thread wanted *(not always shown)* | 75 % | `dot` |
| Final hole size *(not always shown)* | 1 in | `final` |
| Pilot hole size *(not always shown)* | 0.25 in | `pilot` |
| Material to remove in each step *(not always shown)* | 20 % | `frac` |
| Include metric drills *(not always shown)* | Yes<br>*choices: Yes (`y`), No (`n`)* | `metric` |
| Drills you own: name <tab> inches | data in `DRILL.DAT` | `data` |

## Example

With the starting values above:

```text
Closest drill = 5.10 mm
Its size      = 0.2008 in = 5.100 mm

Nearest drills
   Drill    Size (in)  Difference
-  -------  ---------  ----------
   10          0.1935  -0.0065
   9           0.1960  -0.0040
   5.00 mm     0.1969  -0.0031
   8           0.1990  -0.0010
►  5.10 mm     0.2008  +0.0008
   7           0.2010  +0.0010
   13/64       0.2031  +0.0031
   6           0.2040  +0.0040
   5.20 mm     0.2047  +0.0047
```

## Running it

Choose it in the Windows program, or run `python drill.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python drill.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

```text
Update: 2/13/2003
```

Ron McCabe asked about the constant I used in the formula for calculating the correct tap drill diameter.

```text
tap drill diameter = basic major diamter - K * %depth-of-thread / tpi
```

For K, I had been using 1.299..., but Ron indicated that his copy of Machinery's Handbook suggested 1.082...

My copy of MH recommends 1.299... for the "American National Thread Form" and 1.082... for the "American Unified Thread Form".  Although it's all a bit fuzzy, apparently the smaller number accounts for the truncated thread crest that's part of the Unified specification.

The Unified thread form was introduced ca WWII to provide interchangeability among parts manufactured by the Allies.

First, a couple of remarks.  Most taps and dies cut sharp crested threads.  A thread cut on a lathe will have a sharp crest unless the operator purposely truncates it.  Use of the 1.299... constant in the program produces tap drill sizes that agree perfectly with published charts available from many reputable sources (including tap suppliers).  The 1.082... constant produces somewhat larger tap drill recommendations, although the differences aren't large enough to make or break the average home machinist's project.  There is the possibility that some professional machinist might use the program, however.

So, I copped out.  I altered the program to request from the user the Thread Form standard he desired.  This way, the professional can pick his nit if he wishes to.  The default answer to this question is the National Thread Form (the 1.299... constant) so the amateur cutting sharp crested threads can use the default (just hit Enter when the program asks the question) and get results that agree with the published tables.

I did something similar for metric threads.  MH recommends 1.082... for ISO Metric Thread Form but using this value produces tap drill sizes a bit larger than what is in the published tables.  Using the 1.299... number, as with Imperial threads, produces values that agree with the tables.  Again I left the choice up to the program user.  Again, if you're cutting sharp crested threads, use the default (1.299...) if you want values that agree with published table values.

The whole issue strikes me as a tempest in a teapot.  The 'right' percentage depth of thread is hardly something that can be determined to three or four digits of precision.  The drill he's going to use is only approximately what the theoretical value derived from the equation says.  Maybe if you're making parts for the next Mars explorer the difference between 74% and 76% depth of thread matters but, for the home machinist, it's irrelevant.
