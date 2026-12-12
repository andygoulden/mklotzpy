# Humidity from wet and dry bulbs

Relative humidity and dew point from a psychrometer.

Find the relative humidity and dew point with two thermometers. One has its bulb kept wet by a wick soaked in water (an old tubular shoelace works well) in a gentle flow of air. Evaporation cools it, and the drier the air, the greater the difference between the two readings.

## How it works

The formulas published by the US Water Conservation Laboratory, with temperatures in °C and pressures in kPa:

* air pressure falls with height: `P = 101.325 exp(-0.0001184 × metres)`
* saturated vapour pressure: `es(T) = exp((16.78 T - 116.9) / (T + 237.3))`
* actual vapour pressure: `e = es(wet) - 0.00066 (1 + 0.00115 wet) P (dry - wet)`
* relative humidity: `100 e / es(dry)`

![Humidity at this dry-bulb temperature](psych.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Height above sea level | 970 | `alt` |
| Height in | feet<br>*choices: feet (`ft`), metres (`m`)* | `au` |
| Temperatures in | °F<br>*choices: °F (`f`), °C (`c`)* | `unit` |
| Dry bulb temperature | 70 ° | `dry` |
| Wet bulb temperature | 60 ° | `wet` |

## Example

With the starting values above:

```text
Relative humidity                     = 56.0 %
Dew point                             = 53.6 °F  =  12.0 °C
Air pressure at this height (average) = 97.84 kPa
```

## Running it

Choose it in the Windows program, or run `python psych.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python psych.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

The relative humidity can be found by using a psychrometer.  The conventional style uses two identical thermometers.  One of these has the bulb cooled with a wick soaked in water - one of the older 'tubular' shoelaces works well as a wick.  Arrange a gentle flow of air over the wick.  Naturally, the 'wet bulb' thermometer will read a lower temperature than the 'dry bulb' thermometer due to the cooling afforded by the evaporation of water from the wick.

From the temperature difference between the two thermometers, it's possible to compute the relative humidity and the dew point temperature.  That's what this program does.

The reference for the equations used is:

http://www.uswcl.ars.ag.gov/exper/relhumeq.htm
