# Piston position vs crank angle

Gudgeon pin position for every crank angle, from rod length and crank radius.

Where is the piston at each crank angle? Use it for valve and port timing, for setting an engine up
with a degree wheel, or to see how the connecting rod makes the piston's motion uneven.

## How it works

At crank angle `A` from top dead centre, the gudgeon pin is at
`X = R cos A + sqrt(L² - R² sin² A)` from the crank centre, and `Z = R + L - X` below its top
position. With a short rod the piston is already past mid-stroke when the crank has turned 90°.

![Crank at 60° from top dead centre](crod.svg)

![Gudgeon pin position](crod-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Connecting rod length | 2.4 | `conl` |
| Crank radius | 0.6 | `r` |
| Angular increment for the table | 5 deg | `da` |
| Crank angle to draw | 60 deg | `show` |

## Example

With the starting values above:

```text
Stroke                           = 1.200
Piston travel from TDC at 90 deg = 0.676
Crank angle at mid-stroke        = 82.82 deg

Gudgeon pin position (0 = TDC, 180 = BDC)
A (deg)  X from crank centre  Z from TDC
-------  -------------------  ----------
  0.000                3.000       0.000
  5.000                2.997       0.003
 10.000                2.989       0.011
 15.000                2.975       0.025
 20.000                2.955       0.045
 25.000                2.930       0.070
 30.000                2.901       0.099
 35.000                2.867       0.133
 40.000                2.828       0.172
 45.000                2.786       0.214
 50.000                2.741       0.259
 55.000                2.693       0.307
 60.000                2.643       0.357
 65.000                2.591       0.409
 70.000                2.538       0.462
 75.000                2.484       0.516
 80.000                2.430       0.570
 85.000                2.377       0.623
 90.000                2.324       0.676
 95.000                2.272       0.728
100.000                2.222       0.778
105.000                2.174       0.826
110.000                2.128       0.872
115.000                2.084       0.916
120.000                2.043       0.957
125.000                2.005       0.995
130.000                1.970       1.030
135.000                1.938       1.062
140.000                1.909       1.091
145.000                1.884       1.116
150.000                1.862       1.138
155.000                1.843       1.157
160.000                1.827       1.173
165.000                1.815       1.185
170.000                1.807       1.193
175.000                1.802       1.198
180.000                1.800       1.200
```

## Running it

Choose it in the Windows program, or run `python crod.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python crod.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Tom Roach in South Africa needed a program to calculate the position of a piston gudgeon pin (that's wrist pin in American English) as a function of the other engine parameters - connecting rod length, crank radius, crank angle, etc.  When the program runs it requests these engine parameters and then produces an on-screen graph of the pin position.  Actually two graphs are produced.  The yellow one references pin position to the crank center - a relation that's of value to me.  Tom prefers to reference the pin position to its location when the piston is at top-dead-center (tdc) because this value is used directly in locating the cylinder ports in a two stroke engine.  The red curve provides this referencing.

While the graph is on the screen, it is possible to use the mouse to click on any point on the curves to return the coordinates (crank angle, pin position) for that location.  When done with the graph, hit Escape or click on the Exit option in the onscreen menu and the program will then generate a data file of the plotted parameters (CROD.DAT) which you can print and carry to the shop for reference.

If you make use of this program, you would be well advised to examine another of the programs on my page, CONROD, which can be used to calculate the allowable clearance between the connecting rod and the cylinder wall.

```text
E-mail: mklotz@alum.mit.edu
Home Shop Freeware - Tools for People Who Build Things
http://www.geocities.com/mklotz.geo
```

Tom supplied some words of his own regarding this program.

---

This program calculates the position of the gudgeon (wrist) pin in the cylinder in relation to the position of the engine's crankshaft as it rotates. For example, timing diagrams usually show the opening and closing of valves (4-stroke engines) or exhaust and inlet ports (2-stroke engines) in degrees before or after either TDC or Bottom Dead Centre (BDC).  These calculations enable you to convert a timing diagram written "degrees" into the position of the piston in the cylinder as measured from Top Dead Centre (TDC). Besides being useful to people building small engines, this program can be used by those adjusting (blueprinting) the valve timing on a full-sized motorbike or car engine.

Of course, the gudgeon pin is not at the top of the cylinder, but this does not matter as usually the top of the piston corresponds with the top of the cylinder. If this is not the case, then the difference will have to be added or subtracted.

Please note that it does not matter to the application if the measurements you enter are in inches or metric, just do not mix the two systems. For small engines, an interval of five degrees is recommended. For a larger engine, big enough to power a bike or a car, then a one- degree interval will probably be appropriate.
