# Circular error probable

Radius that contains a given share of results with random x and y errors.

Circular Error Probable: the radius of the circle within which half of all shots, or half of all holes drilled on a milling machine with small random errors in both axes, will fall. You can ask
for other probabilities too, such as 0.9.

Give the average (mean) and spread (standard deviation, sigma) of the error along each axis. *Rho* is the correlation between the two errors; leave it at 0 if they are independent.

## How it works

The chance of landing within a given radius of the target is found by adding up the two-dimensional normal distribution inside the circle, and the radius is adjusted until it matches the
probability you asked for.

![Error ellipse and CEP circle](cep.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Mean error, axis 1 | 0 | `m1` |
| Sigma, axis 1 | 1 | `s1` |
| Mean error, axis 2 | 0 | `m2` |
| Sigma, axis 2 | 1 | `s2` |
| Correlation (rho) | 0 | `rho` |
| CEP probability | 0.5 | `p` |

## Example

With the starting values above:

```text
CEP(0.5) = 1.1774

Other probabilities
Probability  Radius
-----------  ------
       0.25  0.7585
       0.50  1.1774
       0.75  1.6651
       0.90  2.1460
       0.95  2.4477
       0.99  3.0349
```

## Running it

Choose it in the Windows program, or run `python cep.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cep.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

There are situations where two random errors combine to produce an error "offset" of some sort.  The crossrange and downrange errors of a missile combine to produce a final target miss error.  Similarly, the x axis and y axis milling machine errors combine to produce an error offset between the mill spindle's actual and intended positions.

One wants to know how to characterize the final error produced by the two random effects.  For the missile case, the concept of CEP (Circular Error Probable) is used.  The CEP is conventionally defined to be the radius of a circle such that 50% of repeated missile shots are expected to impact within that circle.  Other definitions are possible...one might want to consider the 90% CEP, a (larger) circle into which the missile will impact 90% of the time.

Typically, the contributory error sources are assumed to have zero-mean Gaussian error distributions.  (Normally, any average/mean error would be identified and removed by some sort of compensation.)  Most error sources are the combination of many other random contributions and such combinations can almost always be modeled by the Gaussian distribution.  Sometimes the two Gaussian distributions are correlated - the two error sources are not totally independent of each other.  In mathematics, this interdependence is quantified by a correlation coefficient with a value varying between zero (no correlation) and one (complete correlation).

This program accepts as input the mean and sigma (standard deviation) of the two Gaussian error sources, the correlation coefficient between them (rho), and the desired CEP probability and then computes the radius of the CEP for that probability.
