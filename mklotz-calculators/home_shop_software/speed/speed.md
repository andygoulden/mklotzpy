# Machining speeds

Recommended rpm for a material and a work or cutter diameter.

Recommended spindle speeds for turning, milling or drilling various materials. The diameter is that of the *work* in a lathe, or of the
*cutter or drill* in a mill or drill press.

Each line of the data gives a material and its low and high cutting speeds in surface feet per minute, separated by tabs. The figures are
conservative and suit high-speed steel tools.

## How it works

`rpm = 12 × cutting speed / (π × diameter)`

![Speed for aluminum and alloys](speed.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Material | ALUMINUM AND ALLOYS<br>*choices: ALUMINUM AND ALLOYS (`0`), BRASS AND SOFT BRONZE (`1`), LOW CARBON STEEL (`2`), MEDIUM CARBON STEEL (`3`), HIGH CARBON STEEL (`4`), TOOL AND DIE STEEL (`5`), ALLOY STEEL (`6`), MALLEABLE IRON (`7`), SOFT CAST IRON (`8`), MEDIUM CAST IRON (`9`), HARD CAST IRON (`10`), COPPER (`11`), HIGH TENSILE BRONZE (`12`)* | `mat` |
| Diameter of work (lathe) or cutter (mill, drill) | 1 in | `d` |
| Material <tab> low <tab> high ft/min | data in `SPEED.DAT` | `data` |

## Example

With the starting values above:

```text
Recommended speed = 764 to 1146 rpm
Cutting speed     = 200 to 300 ft/min
                  = 61 to 91 m/min
```

## Running it

Choose it in the Windows program, or run `python speed.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python speed.py name=value`.
