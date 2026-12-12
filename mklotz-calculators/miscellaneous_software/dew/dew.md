# Dew point

Temperature below which moisture condenses on your tools.

Rust is the bane of the home shop. Water condenses on tools that are colder than the *dew point*, so keep them slightly warmer than the temperature given here and they will stay dry.

It is valid for air between 0 and 60 °C (32 to 140 °F) and any relative humidity above 1%.

## How it works

The Magnus formula, with `T` in °C and `RH` as a fraction: `g = 17.27 T / (237.7 + T) + ln(RH)` and dew point = `237.7 g / (17.27 - g)`. It is accurate to about 0.4 °C.

![Dew point at this air temperature](dew.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Temperature in | °F<br>*choices: °F (`f`), °C (`c`)* | `unit` |
| Air temperature | 70 ° | `t` |
| Relative humidity | 60 % | `rh` |

## Example

With the starting values above:

```text
Dew point                           = 55.5 °F  =  13.0 °C
Tools may be colder than the air by = 8.1 °C  =  14.5 °F
```

## Running it

Choose it in the Windows program, or run `python dew.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python dew.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Rust is the bane of the HSM.  Condensation will form on metal tools if the tool temperature falls below the dew point temperature.  One way to prevent this is to warm the tools in some way so their temperature remains above the dew point temperature.

Of course, to do this one needs to be able to calculate the dew point temperature.  It depends on the ambient temperature and the relative humidity in the air.  Enter values for these two parameters into the program and it will print out the dew point temperature.

The region of validity for the program is:

Ambient temperatures between 0 degC (32 degF) and 60 degC (140 degF)

Relative humidity between 1 and 100 percent
