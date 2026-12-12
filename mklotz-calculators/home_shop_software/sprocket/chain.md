# Sprocket centre distance

Distance between two sprockets for a given chain length.

How far apart should two sprockets be for a chain of a given number of links? The chain should be an even number of pitches long if it is to be
joined without a cranked link.

## How it works

With chain length `L` in pitches of `P`, and `N` and `n` teeth on the large and small sprockets:

`C = P/8 ( 2L - N - n + sqrt( (2L - N - n)² - 0.810 (N - n)² ) )`

The result is the theoretical distance. In practice allow a little slack, and make one shaft adjustable.

![Chain drive](chain.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Chain pitch | 1 in | `p` |
| Chain length | 48 pitches | `l` |
| Teeth in large sprocket | 18 | `nl` |
| Teeth in small sprocket | 9 | `ns` |

## Example

With the starting values above:

```text
Distance between sprocket centres = 17.1904 in
Pitch diameter, large sprocket    = 5.7588 in
Pitch diameter, small sprocket    = 2.9238 in
```

## Running it

Choose it in the Windows program, or run `python chain.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python chain.py name=value`.
