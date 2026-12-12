# Turning an ogive

Incremental cutting schedule for a pointed nose-cone shape.

Turn an ogive, the pointed shape of a Gothic arch or a rocket's nose cone, by a series of small plunge cuts
with a square or round-nosed tool. File and polish the steps away afterwards.

## How it works

The side of the ogive is an arc that meets the cylinder smoothly. With diameter `D`, length `L` and
`c = L/D`, the arc's radius is `D (c² + ¼)`, and the part's radius at a distance `x` from the tip is

`sqrt( (D(c² + ¼))² - (L - x)² ) - D(c² - ¼)`

![Ogive](ogive.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Ogive diameter | 0.5 | `d` |
| Ogive length | 1.5 | `length` |
| Stock diameter | 0.5 | `ds` |
| Tool tip | Square<br>*choices: Square (`s`), Round (`r`)* | `shape` |
| Tool tip width or diameter | 0.125 | `tool` |
| Axial cutting step | 0.05 | `step` |

## Example

With the starting values above:

```text
Ogive calibre (length / diameter) = 3.000
Radius of the arc                 = 4.625
Stock diameter                    = 0.500
Tool width                        = 0.1250
Axial cutting increment           = 0.050
Number of cuts                    = 30

Start with the left side of the tool against the end of the stock.
Position = axial feed, Depth = depth of cut from the stock surface.
Where cut numbers are missing, the stock does not need cutting.

Cutting schedule
Cut  Position  Depth  Diameter
---  --------  -----  --------
  1     0.000  0.250     0.000
  2     0.050  0.233     0.034
  3     0.100  0.217     0.066
  4     0.150  0.201     0.097
  5     0.200  0.186     0.127
  6     0.250  0.172     0.156
  7     0.300  0.158     0.183
  8     0.350  0.145     0.209
  9     0.400  0.133     0.235
 10     0.450  0.121     0.258
 11     0.500  0.109     0.281
 12     0.550  0.099     0.303
 13     0.600  0.088     0.323
 14     0.650  0.079     0.342
 15     0.700  0.070     0.361
 16     0.750  0.061     0.378
 17     0.800  0.053     0.393
 18     0.850  0.046     0.408
 19     0.900  0.039     0.422
 20     0.950  0.033     0.434
 21     1.000  0.027     0.446
 22     1.050  0.022     0.456
 23     1.100  0.017     0.465
 24     1.150  0.013     0.473
 25     1.200  0.010     0.481
 26     1.250  0.007     0.486
 27     1.300  0.004     0.491
 28     1.350  0.002     0.495
 29     1.400  0.001     0.498
 30     1.450  0.000     0.499
```

## Running it

Choose it in the Windows program, or run `python ogive.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ogive.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

An ogive is the shape formed by the pointed Gothic style arches.  It is formed by the intersection of two circular arcs such that a sharp point is formed at the point of intersection.  Of more application to metalworkers, 'ogive' is also used to describe the three dimensional shape typical of a rocket nose cone.  It's cross-section has the same mathematical description as the Gothic arch.

I wanted to turn such a shape on a nose cone for a (non-functioning) "rocket" for a neighborhood child, so I wrote this program.  In the same manner as PROFILE, it allows the user to develop an incremental cutting schedule for roughing out the ogive shape, which is then finished by filing, sanding, etc..

In the data file specify the diameter and length of the ogive as well as the details of tool, stock and step size.  The program will take it from there.

For the mathematically inclined, a nice treatment of the mathematics of the ogive can be found at:

http://www.geocities.com/rocketguy_101/ogive/OgiveNoseCones.htm
