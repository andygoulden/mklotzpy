# Standard atmosphere

Temperature, pressure, density and speed of sound up to 86 km.

The temperature, pressure and density of the air at any height up to 86 km (282,000 ft), according to the 1976 US Standard Atmosphere. The speed of sound is given too.

The standard atmosphere is an agreed average. The real air on any particular day will differ.

## How it works

The atmosphere is divided into seven layers. In each, the temperature changes steadily with height, and the pressure follows from the weight of the air above. Marv adapted it from a Fortran program by Ralph Carmichael of Public Domain Aeronautical Software.

![Temperature](atmos76.svg)

![Pressure and density compared with sea level](atmos76-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Altitude in | feet<br>*choices: feet (`ft`), metres (`m`), kilometres (`km`), miles (`mi`)* | `unit` |
| Altitude | 1000 | `alt` |

## Example

With the starting values above:

```text
Temperature       = 13.02 °C  =  55.43 °F  =  286.17 K
Pressure          = 97717 Pa  =  14.173 psi  =  28.856 inHg
Density           = 1.1896 kg/m³  =  0.0023081 slug/ft³
Speed of sound    = 1220.8 km/h  =  758.6 mph
Altitude          = 0.3048 km  =  0.18939 miles  =  1000 ft

Ratio to sea level
------------------
Temperature ratio = 0.99312
Pressure ratio    = 0.96439
Density ratio     = 0.97107
```

## Running it

Choose it in the Windows program, or run `python atmos76.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python atmos76.py name=value`.
