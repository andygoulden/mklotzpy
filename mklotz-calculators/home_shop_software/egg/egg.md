# Turning an egg

Incremental cutting schedule for an egg shape, after 'Trustee from the Toolroom'.

Turn a metal egg on the lathe, as described in Nevil Shute's novel *Trustee from the Toolroom*. Marv
wrote this as a demonstration of turning a shape given by an equation; here the proportions can be
changed as well.

## How it works

The radius at a distance `x` from the middle of an egg of half-length `a` and nominal radius `b` is

`b sqrt( (1 - x²/a²) / (1 - k x) )`

When `k` is zero this is an ellipse, and increasing `k` makes one end blunter. The shape is cut with a
narrow square-ended tool in many small plunges, as in PROFILE and BALLCUT. Behind the egg the stock is
turned down to a stub, one tenth of the stock diameter, so that the egg stays attached until the end.

![Egg turned from the bar](egg.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Stock diameter | 1 in | `ds` |
| Egg length / diameter | 1.5 | `ratio` |
| Asymmetry factor | 0.6 | `k` |
| Tool tip width | 0.0625 in | `tool` |
| Axial cutting step | 0.01 in | `step` |

## Example

With the starting values above:

```text
Length of egg           = 1.500 in
Stock diameter          = 1.000
Tool width              = 0.0625
Axial cutting increment = 0.010
Number of cuts          = 148

Start with the left side of the tool against the end of the stock.
Position = axial feed, Depth = depth of cut from the stock surface.
Where cut numbers are missing, the stock does not need cutting.

Cutting schedule
Cut  Position  Depth  Diameter
---  --------  -----  --------
  1     0.000  0.500     0.000
  2     0.010  0.391     0.218
  3     0.020  0.347     0.306
  4     0.030  0.314     0.372
  5     0.040  0.287     0.425
  6     0.050  0.264     0.471
  7     0.060  0.244     0.512
  8     0.070  0.226     0.548
  9     0.080  0.209     0.581
 10     0.090  0.194     0.611
 11     0.100  0.181     0.639
 12     0.110  0.168     0.664
 13     0.120  0.156     0.688
 14     0.130  0.145     0.710
 15     0.140  0.135     0.731
 16     0.150  0.125     0.750
 17     0.160  0.116     0.768
 18     0.170  0.107     0.785
 19     0.180  0.099     0.801
 20     0.190  0.092     0.816
 21     0.200  0.085     0.831
 22     0.210  0.078     0.844
 23     0.220  0.072     0.857
 24     0.230  0.066     0.869
 25     0.240  0.060     0.880
 26     0.250  0.055     0.891
 27     0.260  0.049     0.901
...
```

## Running it

Choose it in the Windows program, or run `python egg.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python egg.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Nevil Shute's last book "Trustee from the Toolroom" is a must-read for every HSM.  Shute, an aeronautical engineer, is a superb writer and, because of his occupation, gets the metalworking details in the book right.

In the book, the hero, Keith Stewart, a model engineer who writes for a metalworking magazine (surely modeled after the British icon, "Model Engineer") becomes the guardian (trustee) for his orphaned niece.  He buys her a toy duck and offers to make her some eggs for the duck to sit upon.  Being an HSM, he intends to make the eggs from various types of metal.  The book provides a detailed description of him making the eggs at the lathe.  Being very skilled, he makes them 'by eye' using little more than a scraper and some emory paper.

Now, I know from my woodcarving days, that the subtle shape of an egg is one of the most difficult 3D shapes to achieve freehand.  Intrigued by the book, I wondered, "Is it possible to mathematically model the shape of an egg and use that model to create a program that will allow incremental shaping of the form on the lathe?".

This program is the result of that effort.

The equation I finally used for the egg shape is:

```text
x^2/a^2 + (1-k*x) * y^2/b^2 = 1
```

which produces an asymmetrical ellipse.  The diameter of the egg at its thickest part is 2\*b and its length is controlled by the parameter 'a'.  The value of 'k' controls the asymmetry of the egg.

In practice, it takes a bit of simultaneous fiddling with all three parameters to produce a satisfying egg shape.  For this demonstration program, I used:

```text
stock diameter = 1"
        b = 0.5"
        a = 0.75"
        k = 0.6
```

and got something that looks pretty good to me.

Since it's questionable just how many people want to turn metal eggs, I hardwired these values into the program.  They can't be changed without recompiling the program.  The primary purposes of the program were to satisfy my curiosity, model egg shapes mathematically, and provide a tribute to Nevil Shute.  I think I've done that.  If anyone is seriously interested in making eggs on his lathe, contact me (mklotz@alum.mit.edu) and I can put together a version of the program that allows the user to manipulate the egg parameters without recompiling.
