# Great-circle distance

Distance and direction between two places from latitude and longitude.

The shortest distance between two places on Earth, and the compass direction of each from the other, from their latitudes and longitudes.

Latitude is positive north of the equator and longitude is positive *east* of Greenwich. Enter south and west as negative numbers.

The directions are from true north, not magnetic north, and are only the direction in which to *start*: along a great circle the heading changes as you go.

## How it works

Spherical trigonometry on a globe of radius 6371 km. Because the real Earth is slightly flattened, the distance can be out by up to about 0.5%.

![The route on the globe](latlon.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Latitude of first point | 33.777544 deg | `lat1` |
| Longitude of first point | -118.37696 deg | `lon1` |
| Latitude of second point | 51.5 deg | `lat2` |
| Longitude of second point | 0 deg | `lon2` |

## Example

With the starting values above:

```text
Great-circle distance                    = 8,794.94 km  =  5,464.92 miles
                                         = 4,748.89 nautical miles
Angle between them at the Earth's centre = 79.09 deg
Direction of point 2 from point 1        = 33.90 deg
Direction of point 1 from point 2        = 311.86 deg
```

## Running it

Choose it in the Windows program, or run `python latlon.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python latlon.py name=value`.
