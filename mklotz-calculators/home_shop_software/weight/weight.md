# Weight of a part

Weight and volume of sixteen shapes in about 400 materials.

Work out the weight of a part from its shape, size and material. There are sixteen shapes, or you can enter a volume you already know.

For a part made of several shapes, calculate each piece in turn. Set *how many* of each there are, and type the total so far into *weight
carried forward* when you move on to the next. A tank, for example, is one pipe plus two short cylinders for its ends.

The data block lists about 400 materials as `name, density` in pounds per cubic inch. Choose *Other* to type in a density.

## How it works

`weight = volume × density`. Densities vary from batch to batch, so expect an answer within a few percent.

![Rectangular solid](weight.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Material | Aluminum | `mat` |
| Material density *(not always shown)* | 0.284 lb/in³ | `rho` |
| Shape | Rectangular solid<br>*choices: Rectangular solid (`box`), Cylinder (`cyl`), Pipe (`pipe`), Hexagonal bar (`hex`), Square pyramid (`pyr`), Cone (`cone`), Frustum of a cone (`frus`), Sphere (`sph`), Washer (`ann`), Regular polygon bar (`poly`), Spherical cap (`cap`), Two crossed cylinders (common part) (`stein`), Torus (ring) (`torus`), Hemispherical shell (`shell`), Tangent ogive (`ogive`), Slice of a cone (`wedge`), Known volume (`vol`)* | `shape` |
| Dimensions in | inches<br>*choices: inches (`in`), feet (`ft`), millimetres (`mm`), centimetres (`cm`)* | `units` |
| n *(not always shown)* | 1 | `n` |
| Length | 12 | `x` |
| Width | 12 | `y` |
| Height | 12 | `z` |
| d *(not always shown)* | 1 | `d` |
| d2 *(not always shown)* | 1 | `d2` |
| h *(not always shown)* | 1 | `h` |
| s *(not always shown)* | 1 | `s` |
| vol *(not always shown)* | 1 | `vol` |
| How many of these | 1 | `count` |
| Weight carried forward | 0 lb | `prev` |
| Materials: name, lb/in³ | data in `WEIGHT.DAT` | `data` |

## Example

With the starting values above:

```text
Weight  = 159.7 lb  =  72.42 kg
Volume  = 1728.0000 in³
Density = 0.0924 lb/in³  =  2.5576 g/cm³
```

## Running it

Choose it in the Windows program, or run `python weight.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python weight.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

It seems a lot of people have difficulty calculating the weight of an object by calculating the volume and multiplying by the density of the material of which it is made.

WEIGHT takes the pain out of doing just that.  The data file (WEIGHT.DAT) contains approximate densities for some common materials.  You can add/subtract to that file using an ASCII editor.

After selecting the material of choice or inputting a known density value, you can select one of the available shapes, specify the relevant dimensions, and WEIGHT will calculate the volume and the resulting weight for the selected material.  Alternately, if you know the volume a priori, that can be entered directly.

If I've left out your favorite shape, send me the formula for the volume and I'll add it.  Note that many complex shapes can be "subdivided" into simpler shapes, the weights calculated separately and then summed for the final weight.  To this end, WEIGHT maintains a running total of the volumes and weights calculated in a particular session.  After the weight/volume of the current shape is calculated the user is prompted to enter a factor indicating how many of the currently calculated weights/volumes should be added to the running total.

For example, suppose you want to calculate the weight of a cylindrical tank with flat ends.  Use shape number '3' (cylindrical pipe) to calculate the weight of the tank body.  When prompted, add one (the default) of these shapes to the running total.  Now use shape number '2' (cylindrical solid) to calculate the weight of one of the ends.  When prompted, add two of these shapes to the running total.  At this point the running total is the total weight of the tank.
