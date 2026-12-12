# Temperature conversion

Celsius, Fahrenheit, Kelvin, Rankine and Réaumur.

Convert a temperature between Celsius (centigrade), Fahrenheit, Kelvin, Rankine and Réaumur.

## How it works

* Fahrenheit = `1.8 C + 32`
* Kelvin = `C + 273.15`, so absolute zero is 0 K
* Rankine = `F + 459.67`, the Fahrenheit equivalent of Kelvin
* Réaumur = `0.8 C`: water freezes at 0° and boils at 80°

The DOS version used 273.18 for absolute zero. This one uses the correct figure.

![On the thermometer](temp.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Temperature | 70 ° | `t` |
| Scale | Fahrenheit<br>*choices: Fahrenheit (`f`), Celsius (centigrade) (`c`), Kelvin (`k`), Rankine (`r`), Réaumur (`e`)* | `scale` |

## Example

With the starting values above:

```text
Celsius    = 21.111 °C
Fahrenheit = 70.000 °F
Kelvin     = 294.261 K
Rankine    = 529.670 °R
Réaumur    = 16.889 °Ré
```

## Running it

Choose it in the Windows program, or run `python temp.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python temp.py name=value`.
