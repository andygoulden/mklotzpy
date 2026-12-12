"""Shared framework for the Python versions of Marv Klotz's shop calculators."""
import math

from .util import *                                             # noqa: F401,F403
from .util import CalcError, Cancelled, need                     # noqa: F401
from .spec import Calculator, Num, Int, Choice, Text, Data, Result   # noqa: F401
from .drawing import (Drawing, Chart, INK, SOFT, DIM, PART, PART2, TOOL, TOOLINK, WATER, HOLE,  # noqa: F401
                      ACCENT, GOOD, PAPER, GRID, SERIES, DASH, CENTRE)

__all__ = [n for n in dir() if not n.startswith("_")]
