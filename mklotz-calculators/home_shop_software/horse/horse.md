# Torque, speed and horsepower

Find torque, rpm or horsepower from the other two.

Torque, speed and horsepower: enter any two and leave the third blank.

## How it works

`horsepower = torque (ft-lb) × rpm / 5252`. For a torque in inch-pounds, divide by 12 first.

![Torque available from 1.904 hp](horse.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Torque | 10 ft-lb | `torque` |
| Rotational speed | 1000 rpm | `rpm` |
| Horsepower | (blank) | `hp` |

## Example

With the starting values above:

```text
Torque     = 10.0000 ft-lb
           = 120.0000 in-lb  =  13.5582 N·m
Speed      = 1000.0000 rpm
Horsepower = 1.9040 hp
           = 1419.84 watts
```

## Running it

Choose it in the Windows program, or run `python horse.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python horse.py name=value`.
