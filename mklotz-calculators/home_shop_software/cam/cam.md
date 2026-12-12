# Cam design

Profile co-ordinates and pressure angle for a disc cam with four kinds of follower motion.

Design a disc cam that lifts a follower smoothly through a chosen rise. The program gives the
co-ordinates of the cam profile and checks the pressure angle, the angle at which the cam pushes on
the follower. Keep it below about 35° to avoid jamming the follower sideways in its guide.

## Types of motion

| Motion | Character |
|---|---|
| Straight line | Constant velocity, with short parabolic ends to avoid infinite acceleration |
| Parabolic | Smallest peak acceleration, but it changes abruptly and causes shocks |
| Simple harmonic | Smooth, but acceleration still steps at the ends and can cause vibration |
| Cycloidal | **Recommended** - no shocks, low vibration and wear |

## How it works

For a follower displacement `d(θ)` with derivative `d'(θ)`, the cam surface is at radius
`sqrt((Rb + d + Rr)² + d'²) - Rr` and the pressure angle is `atan(d' / (Rb + d + Rr))`, where `Rb` is
the base circle radius and `Rr` the roller radius (zero for a flat follower). Angles in the table are
measured from the highest point of the cam. The falling side is a mirror image.

![Cam profile](cam.svg)

![Follower displacement](cam-2.svg)

![Velocity (per radian)](cam-3.svg)

![Acceleration (per radian²)](cam-4.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Follower motion | Cycloidal (recommended)<br>*choices: Cycloidal (recommended) (`cyc`), Simple harmonic (`shm`), Parabolic (`par`), Straight line (`lin`)* | `motion` |
| Type of cam follower | Flat-faced<br>*choices: Flat-faced (`flat`), Roller (`roller`)* | `follower` |
| Radius of roller *(not always shown)* | 0.25 | `rroll` |
| Base circle radius | 1.625 | `rbase` |
| Rise during acceleration *(not always shown)* | 0.1 | `risea` |
| Rise during linear motion *(not always shown)* | 1 | `risel` |
| Rise during deceleration *(not always shown)* | 0.15 | `rised` |
| Rotation during linear motion *(not always shown)* | 80.0000 deg | `betal` |
| Cam rise | 1.25 | `rise` |
| Cam rotation angle for the rise | 120 deg | `beta` |
| Angular step for the table | 1 deg | `astep` |

## Example

With the starting values above:

```text
Cam rise (stroke)        = 1.2500
Cam rotation during rise = 120.0000 deg
Maximum pressure angle   = 28.7238 deg

Base radius needed for other pressure angles
Pressure angle (deg)  Base radius
--------------------  -----------
             15.0000       3.8261
             17.5000       3.1793
             20.0000       2.6899
             22.5000       2.3053
             25.0000       1.9940
             27.5000       1.7361
             30.0000       1.5180
             32.5000       1.3307
             35.0000       1.1673
             37.5000       1.0232
             40.0000       0.8945
             42.5000       0.7786
             45.0000       0.6732

Cam profile (angle from the highest point, origin at the cam centre)
   Angle  Radius        X       Y
--------  ------  -------  ------
120.0000  1.6250  -0.8125  1.4073
119.0000  1.6250  -0.7871  1.4217
118.0000  1.6250  -0.7600  1.4364
117.0000  1.6251  -0.7312  1.4513
116.0000  1.6254  -0.7008  1.4665
115.0000  1.6257  -0.6686  1.4819
114.0000  1.6263  -0.6347  1.4973
113.0000  1.6271  -0.5991  1.5128
112.0000  1.6282  -0.5618  1.5282
111.0000  1.6297  -0.5228  1.5436
110.0000  1.6317  -0.4823  1.5588
109.0000  1.6341  -0.4400  1.5737
108.0000  1.6370  -0.3962  1.5884
107.0000  1.6406  -0.3509  1.6027
106.0000  1.6449  -0.3041  1.6165
105.0000  1.6499  -0.2558  1.6299
...
```

## Running it

Choose it in the Windows program, or run `python cam.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cam.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Default inputs shown in []'s produce an example for a cycloidal cam with 1.625 base circle, 1.25 stroke (cam rise) occuring over 120 deg. of cam rotation.  Your inputs will override the default inputs.  The data needed to cut the cam is output to the file CAM.DAT in the default directory.  Note that the program assumes that the cam follower axis of motion passes through the center of rotation of the cam. When the cam shape is plotted, the green curve shows the follower displacement and the blue curve shows the follower velocity.  The magenta curve represents the follower acceleration.  The red circle is the base circle and the yellow curve describes the shape of the cam where it departs from the base circle.  It is assumed that the cam rotates about the center of the base circle.

If the velocity curve has a sharp corner (e.g., straight-line and parabolic), that means that the acceleration (derivative of the velocity) of the riser at that point in the cam motion is infinite and that can cause chatter and/or vibration.  Ideally, the velocity curve should be smooth with no abrupt changes in slope.  That is why cycloidal cams are recommended. However, for less critical applications, the other forms of cams may be easier to construct.

Note that the program specifies no units (except for angles, which must be in degrees) for the data input.  Use any consistent units you desire. You can design metric cams just as easily as English.
