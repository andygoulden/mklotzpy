# Sun position and sundials

Sun's position, sunrise and sunset, seasons and sundial corrections.

Where the sun is, when it rises and sets, and how far a sundial will be out, for any place and time from 1800 to 2100. It also finds the equinoxes, the solstices, local solar noon and the day in a month when a sundial is most nearly right.

Put your own position in the data block: latitude (north positive), longitude (*west* positive, which is the opposite of most maps today), then your standard and daylight-saving offsets from Universal Time in hours. Use *Save as* to keep them, and *Open* to load them next time. London is `51.5`, `0.1`, `0`, `1`.

## What the results mean

* **Altitude** is the sun's height above the horizon, and **azimuth** its compass direction (N = 0, E = 90, S = 180, W = 270).
* **Declination** is the sun's latitude on the sky, and **right ascension** its longitude.
* **Equation of time** is how far a sundial is ahead of (+) or behind (-) the clock: `dial time = clock time + equation of time`, for a dial on your time zone's central meridian.
* **Hour angle** is how far the sun has moved past due south.
* For sundials, *gamma* is the angle between the shadow and a line square to the dial, *alpha* the angle from north × that line (east on a flat dial) and *beta* the angle from that line × east (north on a flat dial).

## How it works

The trigonometric series from the US Naval Observatory's *Almanac for Computers, 1978*. The sun's position is good to about one minute of arc. Sunrise and sunset are when the sun's upper edge touches a level horizon, and are good to a minute or two except near the poles.

![The sky, with the sun's path that day](sun.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Show the sun at | Solar noon on a date<br>*choices: The present moment (`now`), A date and time (`time`), Solar noon on a date (`noon`), Sundial most nearly right in a month (`dial`), March equinox (`spring`), June solstice (`summer`), September equinox (`autumn`), December solstice (`winter`)* | `mode` |
| Day | 21 | `d` |
| Month | June<br>*choices: January (`1`), February (`2`), March (`3`), April (`4`), May (`5`), June (`6`), July (`7`), August (`8`), September (`9`), October (`10`), November (`11`), December (`12`)* | `m` |
| Year | 2026 | `y` |
| Universal time, in hours *(not always shown)* | 20.52 hr | `ut` |
| Latitude, longitude (west +), time offsets | data in `SUN.DAT` | `data` |

## Example

With the starting values above:

```text
Date                             = 21 June 2026
Universal time                   = 19:55:25
Standard time                    = 11:55:25
Daylight-saving time             = 12:55:25

Position of the sun
-------------------
Altitude                         = 79.6595°  =  79° 39' 34"
Azimuth                          = 180.0000°  =  180° 00' 00"
Angle from overhead              = 10.3405°  =  10° 20' 26"
Declination                      = 23.4371°  =  23° 26' 13"
Right ascension                  = 6.0334 hr  =  90.5016°
Distance                         = 1.0162 au  =  94,465,434 miles
Apparent radius                  = 0.2623°
Equation of time                 = -100.3 s  =  -1 min 40 s   (dial slow)

Sunrise and sunset
------------------

         Universal  Standard  Daylight saving
-------  ---------  --------  ---------------
Sunrise  12:43      04:43     05:43
Sunset   03:07      19:07     20:07
Length of day                    = 14 h 24 min  =  60.0 % of the day

Shadows on a sundial
--------------------

                                         Alpha  Beta    Gamma  Shadow / gnomon
---------------------------------------  -----  ------  -----  ---------------
Flat dial, upright gnomon                90.00  0.00    90.00  0.182
Upright south-facing dial, level gnomon  -      180.00  90.00  5.481

For astronomers
---------------
Greenwich mean sidereal time     = 13.9251 hr
Greenwich apparent sidereal time = 13.9252 hr
Greenwich hour angle of Aries    = 208.8786 deg
Greenwich hour angle of sun      = 118.3770 deg
Local hour angle of sun          = 0.0000 deg
```

## Running it

Choose it in the Windows program, or run `python sun.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python sun.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

The program is based on information found in:

```text
Almanac for Computers for the year 1978
```

published by the

```text
Nautical Almanac Office
United States Naval Observatory
Washington, DC 20390
```

In this publication, two types of series expansions are presented.  A short term Chebyshev series valid only for 1978 is useless for long term computation.  However, a much more complex trigonometric series is described which is valid for a 300 year span 1800-2100.  It is this latter series that is implemented in the program.  The Almanac lists the following accuracies for computed quantities:

```text
sun position            1E-4 AU
sun velocity            1E-5 AU/day
right ascension         0.1 minute
declination             1 arc minute
distance                5E-5 AU
```
