# Diameter range for machine speeds

Which diameters suit each of your machine's speeds in a given material.

Turn the cutting-speed question round: for each speed your lathe or mill offers, what range of
diameters does it suit in a given material? The result makes a handy card to pin up by the machine.

The data block lists materials as `name <tab> low <tab> high`, where low and high are the recommended
surface speeds in feet per minute. After the word `SPEEDS` come the machine's speeds in rpm.

## How it works

`diameter (in) = 12 × surface speed (ft/min) / (π × rpm)`. The same diameters apply to the work on a
lathe or to the cutter on a mill.

![Diameter range for each speed](diam.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Material | Aluminum And Alloys<br>*choices: Aluminum And Alloys (`0`), Brass And Soft Bronze (`1`), Low Carbon Steel (`2`), Medium Carbon Steel (`3`), High Carbon Steel (`4`), Tool And Die Steel (`5`), Alloy Steel (`6`), Malleable Iron (`7`), Soft Cast Iron (`8`), Medium Cast Iron (`9`), Hard Cast Iron (`10`), Copper (`11`), High Tensile Bronze (`12`)* | `mat` |
| Materials (low/high sfpm) and SPEEDS | data in `DIAM.DAT` | `data` |

## Example

With the starting values above:

```text
Material                  = Aluminum And Alloys
Recommended surface speed = 200 - 300 ft/min

Speed (rpm)  Min diameter (in)  Max diameter (in)
-----------  -----------------  -----------------
         85              8.988             13.481
        115              6.643              9.964
        150              5.093              7.639
        215              3.553              5.330
        280              2.728              4.093
        345              2.214              3.321
        505              1.513              2.269
        625              1.222              1.833
        875              0.873              1.310
       1090              0.701              1.051
       1595              0.479              0.718
       2225              0.343              0.515
```

## Running it

Choose it in the Windows program, or run `python diam.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python diam.py name=value`.
