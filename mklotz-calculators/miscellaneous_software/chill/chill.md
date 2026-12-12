# Wind chill

How cold it feels at a given temperature and wind speed.

How cold the wind makes it feel. The wind-chill temperature is the still-air temperature that would cool bare skin at the same rate.

It is defined for temperatures of 50 °F (10 °C) or below and winds above 3 mph (5 km/h).

## How it works

The formula adopted by the US National Weather Service in 2001, with `T` in °F and wind speed `V` in mph:
`35.74 + 0.6215 T - 35.75 V^0.16 + 0.4275 T V^0.16`. It gives less extreme figures than the older tables.

![Effect of the wind](chill.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Units | °F and mph<br>*choices: °F and mph (`f`), °C and km/h (`c`)* | `unit` |
| Temperature | 30 ° | `t` |
| Wind speed | 25 | `s` |

## Example

With the starting values above:

```text
It feels like = 16.0 °F  =  -8.9 °C

Wind-chill table
°F / mph    5   10   15   20   25   30   35   40
--------  ---  ---  ---  ---  ---  ---  ---  ---
      50   48   46   45   44   43   42   41   41
      40   36   34   32   30   29   28   28   27
      30   25   21   19   17   16   15   14   13
      20   13    9    6    4    3    1    0   -1
      10    1   -4   -7   -9  -11  -12  -14  -15
       0  -11  -16  -19  -22  -24  -26  -27  -29
     -10  -22  -28  -32  -35  -37  -39  -41  -43
     -20  -34  -41  -45  -48  -51  -53  -55  -57
     -30  -46  -53  -58  -61  -64  -67  -69  -71
     -40  -57  -66  -71  -74  -78  -80  -82  -84
```

## Running it

Choose it in the Windows program, or run `python chill.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python chill.py name=value`.
