# Helical gears (Chuck Fellows)

Blank size, lead and guide-template angle for shop-made helical gears.

Dimensions for making helical gears by a method devised by Chuck Fellows, in which a template fixed
round the hub of the mandrel guides the blank along a helix as it passes the cutter. His full
description, with pictures, was posted on the Home Model Engine Machinist forum.

## How it works

With `N` teeth, normal diametral pitch `P` and helix angle `H`:

* pitch diameter `PD = N / (P cos H)`
* blank diameter `PD + 2 / P`
* lead of the helix `π PD / tan H`
* template angle `atan( lead / (π × hub diameter + template thickness) )`

The template is a right-angled triangle. Wrapped round the hub, its sloping edge forms the same helix
as the teeth.

![Template, laid out flat](helixcf.svg)

![Gear seen from the side](helixcf-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of teeth | 6 | `n` |
| Diametral pitch | 40 | `p` |
| Helix angle | 80 deg | `ha` |
| Mandrel hub diameter | 1 in | `md` |
| Template thickness | 0.125 in | `tt` |

## Example

With the starting values above:

```text
Gear blank diameter       = 0.9138 in
Whole depth of teeth      = 0.0539 in
Pitch diameter            = 0.8638 in
Helix lead                = 0.4785 in
Template angle            = 8.3337 deg
Template length round hub = 3.2666 in
```

## Running it

Choose it in the Windows program, or run `python helixcf.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python helixcf.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Chuck Fellows, a gifted model maker in Texas, has devised a really clever way for model engineers to make helical gears in the home shop.

A full description, including pictures, of his method can be found at:

```text
http://www.homemodelenginemachinist.com/index.php?topic=9916.0
```

With Chuck's permission, I've incorporated his calculations into a program to make things easy for other model engineers who wish to use his method.
