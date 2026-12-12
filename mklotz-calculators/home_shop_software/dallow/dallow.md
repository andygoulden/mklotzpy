# Drill tip allowance

Extra drilling depth for the conical point of a drill.

A drilled hole ends in a cone, so a blind hole must go deeper than its nominal depth if the full
diameter is to reach the bottom. This gives the extra depth for the drill's point.

## How it works

Allowance = drill radius / tan(half the point angle). For an ordinary 118° drill this is close to 0.3
of the drill's diameter.

![Drill point allowance](dallow.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Included angle of drill tip | 118 deg | `theta` |
| Drill diameter | 0.5 in | `d` |
| Depth of full-diameter hole wanted | 1 in | `depth` |

## Example

With the starting values above:

```text
Allowance for drill tip                     = 0.1502 in
Total depth for the depth of full-size hole = 1.1502 in
```

## Running it

Choose it in the Windows program, or run `python dallow.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python dallow.py name=value`.
