# Roller-chain sprocket

Pitch, outside and caliper diameters for ANSI chain sprockets.

Dimensions for making a roller-chain sprocket to the ANSI standard. The sizes of common chains are in *Machinery's Handbook* or a chain maker's
catalogue.

## How it works

With `N` teeth and pitch `P`:

* pitch diameter `P / sin(180/N)`, measured through the centres of the rollers
* outside diameter `P (0.6 + 1/tan(180/N))`
* caliper diameter, measured between the bottoms of opposite tooth gaps: `pitch diameter - roller diameter` for an even
  number of teeth. With an odd number there is no directly opposite gap, so the pitch diameter is first multiplied by
  `cos(90/N)`
* maximum hub diameter `P (1/tan(180/N) - 1) - 0.030` in, which keeps the hub clear of the chain

![Sprocket and chain](sprocket.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of teeth in sprocket | 9 | `n` |
| Chain pitch | 1 in | `p` |
| Roller diameter | 0.25 in | `rd` |

## Example

With the starting values above:

```text
Pitch diameter       = 2.9238 in
Outside diameter     = 3.3475 in
Caliper factor       = 2.8794 in
Caliper diameter     = 2.6294 in
Bottom diameter      = 2.6738 in
Maximum hub diameter = 1.7175 in
```

## Running it

Choose it in the Windows program, or run `python sprocket.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python sprocket.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Martin Vinnicombe, over in Oz, asked me to write a calculator to obtain dimensions for ANSI standard roller chain sprockets.

Most of the pertinent data is in "Machinery's Handbook" (pg. 2293 in the 23rd edition) so only a brief recapitulation is reproduced here.

> The pitch diameter is the diameter of the pitch circle that passes through the centers of the link pins as the chain is wrapped on the sprocket.  Since the chain pitch is measured on a straight line between the centers of adjacent pins, the chain pitch lines form a series of chords of the sprocket pitch circle.
>
> The bottom diameter is the diameter of a circle tangent to the curve (called the seating curve) at the bottom of the tooth gap.  It equals the pitch diameter minus the diameter of the roller.
>
> The caliper diameter is the same as the bottom diameter for a sprocket with an even number of teeth.  For a sprocket with an odd number of teeth, it is defined as the distance from the bottom of one tooth gap to that of the nearest opposite tooth gap.  The caliper diameter for an even tooth sprocket is equal to pitch diameter-roller diameter.  The caliper diameter for an odd tooth sprocket is equal to caliper factor-roller diameter.  Here: caliper factor = pitch diameter \* (cos(180/n)), where n=number of teeth.
>
> The outside diameter is the diameter over the tips of the teeth.

The maximum hub diameter is, as the name suggests, is the recommended largest permissible diameter of the hub consistent with not interfering with the chain motion.

The calculation of all the quantities mentioned above is carried out by the SPROCKET program using input values for:

```text
number of teeth in sprocket
chain pitch (in)
roller diameter (in)
```

A companion program, CHAIN, contained in this archive, computes the center-to-center distance spacing of two sprockets if the length of the chain, measured in pitches, and the number of teeth on the two sprockets are known.
