# Wire and sheet gauges

Convert between gauge number and size for wire and sheet metal.

Gauge numbers mean different things for wire and for sheet metal. This looks up the size for a gauge
number, or the nearest gauge for a thickness, in either system.

Wire sizes are American Wire Gauge (Brown & Sharpe). Sheet sizes are the US Manufacturers' Standard
Gauge for steel. The data block holds the wire table, a line starting `xx`, and then the sheet table, each
as `gauge, size in inches`.

![Gauge sizes to scale](gage.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Material | Wire<br>*choices: Wire (`w`), Sheet (`s`)* | `kind` |
| Find | Size from gauge<br>*choices: Size from gauge (`s`), Gauge from size (`g`)* | `find` |
| Gauge designation | 10 | `gauge` |
| Thickness or diameter *(not always shown)* | 0.1 in | `size` |
| Gauges: wire, xx, sheet | data in `GAGE.DAT` | `data` |

## Example

With the starting values above:

```text
Size of wire gauge 10 = 0.1019 in
                      = 2.5883 mm
Cross-sectional area  = 5.2615 mm²

Neighbouring gauges
   Gauge  Size (in)  Size (mm)
-  -----  ---------  ---------
   6         0.1620      4.115
   7         0.1443      3.665
   8         0.1285      3.264
   9         0.1144      2.906
►  10        0.1019      2.588
   11        0.0907      2.304
   12        0.0808      2.052
   13        0.0720      1.829
   14        0.0641      1.628
```

## Running it

Choose it in the Windows program, or run `python gage.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gage.py name=value`.
