# Ungula (wedge of a cylinder)

Volume of the piece cut from a cylinder by a sloping plane.

Tip a glass until the water no longer covers the bottom: the shape the water takes is called an *ungula*, from the Latin for hoof. It is also the shape of the piece that a sloping saw cut
takes off the corner of a round bar. This finds its volume.

Measure:

* the diameter of the cylinder
* the height, up the side from the bottom to the top of the water
* the *sagitta* of the base: the distance across the bottom, from the wetted wall to the water's edge

Use the same units for all three and the volume will be in those units cubed.

## How it works

Marv's formula is an exact integral. When the water's edge passes through the middle of the bottom (sagitta = radius), it reduces to `2/3 h r²`. (His notes say this happens when the sagitta equals the diameter. Then the shape is half of a
cylinder, `PI/2 h r²`, which the formula gives correctly.)

![Side view](ungula.svg)

![The base from above](ungula-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Cylinder diameter | 2 | `d` |
| Height of ungula | 10 | `h` |
| Sagitta of ungula base | 1 | `s` |

## Example

With the starting values above:

```text
Volume of ungula                   = 6.6667
Share of a full cylinder that high = 21.22 %
Slope of cut from the base         = 84.289 deg
```

## Running it

Choose it in the Windows program, or run `python ungula.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ungula.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

If you put a small amount of water in a cylindrical glass and then tilt the glass so the water doesn't completely cover the bottom of the glass, the water takes on a shape that is called an ungula in mathematics.  [This term derives from the fact that the shape resembles the hoof of a cow, which is 'ungula' in Latin.  In biology, the order Ungulata includes the hoofed animals - horses, cattle, pigs, elephants, etc..]

The program calculates the volume of this shape.  Inputs are:

The diameter of the cylinder (diameter of the glass in the example)

The height of the ungula (how far up the side of the glass does the water extend - measured along the side of the glass from the bottom)

The sagitta of the ungula.  This is the distance from the wall of the cylinder to the straight line formed by the fluid across the bottom, measured along a diameter from the wetted side of the glass.

The formula implemented in the program is valid for sagittas greater than zero and less than or equal to the diameter of the cylinder (glass).  In the case where the sagitta equals the diameter of the cylinder, the somewhat complex formula reduces to a simple result - volume = (2/3)\*h\*r\*r where h is the height mentioned above and r is the radius of the cylinder.

As with many of my programs, no units are specified for the input measurements. Use any consistent units for the input dimensions and the resulting volume will be expressed in the cube of the dimensions used, e.g., for dimensions expressed in inches, the volume will be in cubic inches.
