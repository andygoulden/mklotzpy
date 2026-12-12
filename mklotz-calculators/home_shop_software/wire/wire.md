# Electrical wire size

AWG copper wire size for a current, with resistance and weight.

Choose an American Wire Gauge size for a current, with its diameter, area, resistance and weight for copper. A density of 0.0025 amps per circular mil (400 circular mils per amp) is a
good conservative figure for coils and transformers.

This is *not* a guide to house wiring, where codes and regulations set the size.

## How it works

Each gauge is 1.1229 times smaller in diameter than the last: `diameter = 324.87 / 1.12294^gauge` mils. A circular mil is the area of a circle one thousandth of
an inch across, so the area is simply the diameter squared. The nearest gauge is chosen, which can be very slightly smaller than the exact size.

![Copper wire sizes, to scale](wire.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Current wire must carry | 12 amps | `amps` |
| Desired current density | 0.0025 amps/cmil | `dens` |

## Example

With the starting values above:

```text
Recommended gauge            = AWG 13
Diameter                     = 72.0 mils  =  1.828 mm
Area                         = 5177.8 circular mils  =  2.624 mm²
Resistance                   = 2.003 ohms/1000 ft
Weight                       = 15.7 lb/1000 ft
Actual current density       = 0.00232 amps/cmil
Voltage drop at this current = 0.0240 volts/ft

Neighbouring sizes
AWG   Diam (mils)  Area (cmil)  Ohms/1000 ft  lb/1000 ft
----  -----------  -----------  ------------  ----------
9           114.4      13091.8         0.792        39.6
10          101.9      10382.1         0.999        31.4
11           90.7       8233.2         1.260        24.9
12           80.8       6529.2         1.588        19.8
► 13         72.0       5177.8         2.003        15.7
14           64.1       4106.1         2.526        12.4
15           57.1       3256.2         3.185         9.9
16           50.8       2582.3         4.016         7.8
17           45.3       2047.8         5.064         6.2
```

## Running it

Choose it in the Windows program, or run `python wire.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python wire.py name=value`.
