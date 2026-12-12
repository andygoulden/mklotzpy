# Day of the week

Day of the week for any date, by the Doomsday method.

Find the day of the week for any date, and learn how to do it in your head.

## The trick

John Conway's *Doomsday* method rests on the fact that certain easy dates always share the same day of the week in any one year. That day is the year's *doomsday*:

* 4/4, 6/6, 8/8, 10/10 and 12/12
* 5/9, 9/5, 7/11 and 11/7 ("I work from 9 to 5 in the 7-11")
* the last day of February, and 3/7
* in January, 1/31, or 1/25 in a leap year (Conway himself used 1/3 and 1/4)

So if you remember one day of the week for the year, you can count from the nearest of these dates to any other. Dates here are month/day.

## How it works

The doomsday of the century's first year is Tuesday, Sunday, Friday or Wednesday, repeating every 400 years (2000 is Tuesday). Add the number of dozens in the last two digits of the year, the remainder, and the number of fours in the remainder.

The Julian day number, used by astronomers, counts days from 1 January 4713 BC. Dates before the change to the Gregorian calendar (1752 in Britain and America, 1582 in Rome) are taken to be in the Julian calendar, where the day is worked out from the day number instead.
Enter BC years as negative numbers.

![December 1941](doomsday.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Day | 7 | `d` |
| Month | December<br>*choices: January (`1`), February (`2`), March (`3`), April (`4`), May (`5`), June (`6`), July (`7`), August (`8`), September (`9`), October (`10`), November (`11`), December (`12`)* | `m` |
| Year | 1941 | `y` |
| Calendar changed in | 1752 (Britain and America)<br>*choices: 1752 (Britain and America) (`uk`), 1582 (Rome) (`rome`)* | `cal` |

## Example

With the starting values above:

```text
Day of the week                 = Sunday
Day of the year                 = 341
Julian day number               = 2430336

The Doomsday method
-------------------
Doomsday for 1900               = Wednesday
Add dozens, remainder and fours = 3 + 5 + 1 = 9
Doomsday for 1941               = Friday
Doomsday date in December       = 12
From there to the 7th           = 5 days earlier
```

## Running it

Choose it in the Windows program, or run `python doomsday.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python doomsday.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

The so-called doomsday algorithm is a neat trick that will allow you to mentally work out the day-of-the-week (DOW) for any date.  It's amazing how frequently this trick will come in handy.

The algorithm is based on two observations:

```text
For months 4,6,8,10,12, the dates 4/4, 6/6, 8/8, 10/10, and 12/12 the DOW is
the same.  Call this DOW the 'doomsday' for that year.
```

Remember the mnemonic, "I work from 9 to 5 in the 7-11".  (For non-US readers, '7-11' is the name of a chain of popular convenience stores in the USA, presumably named for the hours when they are open for business.)

Observe that the dates 5/9, 9/5, 7/11 and 11/7 also fall on the doomsday DOW.

So, if I know the doomsday for the current year, I can quickly work out the DOW for any date in that year.

An example will help.  The doomsday for 2003 (the year of this writing) is Friday.  On what DOW will Christmas fall this year?  From the algorithm, we know that 12/12 is a Friday.  So, adding two weeks (14 days), we know that 12/26 is a Friday.  Therefore, Christmas must fall on a Thursday.

Observant readers will notice that I haven't addressed the first three months of the year.  The last day of February (2/28 or 2/29 in a leap year) is *always* a doomsday.  If it's not a leap year, then the last day of January (1/31) is a doomsday.  If it is a leap year, then 1/25 is a doomsday.  (The easiest way to remember this that I've found is last-last in a non-leap year and last-of-February and last-of-February minus 4 (29-4 = 25) for January in a leap year.  (Since leap years happen every four years, remembering to subtract 4 is easy to remember.)  Since the last day of February is always a doomsday, 7 March (3/7) is always a doomsday, leap year or not.

So, the algorithm allows you to mentally establish the DOW for a specific date in each month.  From that, it's a simple matter of doing some modulo seven arithmetic to get to whichever date is of interest - as I did in the Christmas example above.

The procedure then becomes one of memorizing the DOW for the last day of February at the start of the year.  From that knowledge and the algorithm above, finding the DOW for any other date in the year is straightforward. [American readers may find it easier to remember that, since 7/11 is a doomsday, the Fourth of July (7/4) is always a doomsday.  Memorize the DOW for this major American holiday.  Non-US readers may be able to establish a similar relationship for one of their own memorable holidays.]

I wrote the attached program to test the doomsday algorithm.  It computes DOW for an input date using a proven Julian date technique and also using the doomsday algorithm.  The two DOWs so-computed should agree (and they do).

The program contains an algorithm one can use to compute the doomsday for any year.  This is more complicated than the basic doomsday algorithm and so is harder to remember, so I haven't included it in this explanation.  For the casual user, normally interested in only the current year, it's easier to follow my instructions above and simply memorize the doomsday DOW for the current year.  Regardless, the program will supply doomsday for any year and so I've included it in the archive.
