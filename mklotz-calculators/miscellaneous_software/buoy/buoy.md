# Floating depth of a buoy

How far a sphere, cylinder or box sinks into a liquid.

How deep will a buoy or float sit in the water? Enter the density of the liquid, the weight of the buoy with whatever it carries, and its shape. The same sums work for a carburettor float or a steel ball in mercury.

Densities in pounds per cubic inch: fresh water 0.0361, sea water 0.037, mercury 0.4894.

## How it works

The float sinks until the weight of the liquid it pushes aside equals its own. For a sphere or a cylinder on its side the depth is found by trial. This does not check whether the float will stay upright.

![How it floats](buoy.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Density of liquid | 0.0361 lb/in³ | `rho` |
| Weight of buoy and load | 3.5 lb | `wt` |
| Shape of buoy | Sphere<br>*choices: Sphere (`s`), Cylinder on its side (`h`), Upright cylinder (`v`), Rectangular box (`b`)* | `shape` |
| Diameter | 10 in | `d` |
| Length *(not always shown)* | 10 in | `L` |
| Width *(not always shown)* | 8 in | `w` |
| Height *(not always shown)* | 6 in | `h` |

## Example

With the starting values above:

```text
Most that a float this size can support = 18.9019 lb
Depth below the surface                 = 2.749 in
Height above the surface                = 7.251 in
Share of volume under water             = 18.5 %
Extra load before it goes under         = 15.4019 lb
```

## Running it

Choose it in the Windows program, or run `python buoy.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python buoy.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

The upward buoyant force on a buoy is equal to the weight of the liquid displaced when the buoy is immersed.  In turn, this weight is equal to the volume of the buoy below the liquid surface multiplied by the density of the liquid in which it is immersed.

The buoy sinks into the liquid to such a point that the upward buoyant force is just equal to the weight of the buoy plus any load that the buoy supports.

Given the pertinent information mentioned above (liquid density, buoy geometry and buoy weight plus load), the program calculates how far the buoy will sink into the liquid.
