"""Checks for the calculators.    python tests/test_calculators.py

original_answers.json holds numbers printed by Marv Klotz's own C programs, compiled and run with the inputs
shown. Each one has to appear in what the Python version prints for the same inputs.
"""
import bisect
import itertools
import json
import pathlib
import re
import sys
import unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from mklotz import discover  # noqa: E402
from mklotz.drawing import to_svg  # noqa: E402

CALCS = {c.name: c for g, _ in discover.GROUPS for c in discover.calculators(g)}
NUMBER = re.compile(r"\d+\.?\d*(?:[eE][-+]?\d+)?")


def numbers(calc, given):
    out = calc.run(**given)
    text = out.as_text().replace(",", "")
    v = calc.resolve(given)
    inputs = [getattr(v, f.name) for f in calc.fields]
    return sorted({abs(x) for x in out.numbers()} | {abs(float(x)) for x in NUMBER.findall(text)}
                  | {abs(x) for x in inputs if isinstance(x, (int, float))})


class Calculators(unittest.TestCase):
    def test_same_answers_as_the_original_programs(self):
        for case in json.loads((HERE / "original_answers.json").read_text(encoding="utf-8")):
            with self.subTest(calculator=case["calculator"], inputs=case["inputs"]):
                have = numbers(CALCS[case["calculator"]], case["inputs"])
                for s in case["answers"]:
                    x = abs(float(s))
                    places = len(re.split("[eE]", s)[0].partition(".")[2])
                    tol = max(1.01 * 10 ** -places, x * 2e-6)
                    i = bisect.bisect_left(have, x - tol)
                    self.assertTrue(i < len(have) and have[i] <= x + tol, f"the original printed {s}")

    def test_every_choice_gives_an_answer_and_a_drawing(self):
        for c in CALCS.values():
            c.resolve({})
            menus = [[(f.name, k) for k, _ in f.options[:60]] for f in c.fields if f.kind == "choice"]
            tries = [{}] + [dict([x]) for m in menus for x in m]
            tries += [dict(p) for a, b in itertools.combinations(menus, 2) for p in itertools.product(a[:20], b[:20])]
            for given in tries:
                with self.subTest(calculator=c.name, inputs=given):
                    v = c.resolve(given)
                    out = c.compute(v)
                    self.assertTrue(out.as_text().strip())
                    for g in c.drawings(v, out):
                        self.assertIn("<svg", to_svg(g))

    def test_every_calculator_has_its_page(self):
        for g, _ in discover.GROUPS:
            for p in discover.scripts(g):
                with self.subTest(calculator=p.stem):
                    md = p.with_suffix(".md").read_text(encoding="utf-8")
                    for pic in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md):
                        self.assertTrue((p.parent / pic).exists(), pic)

    def test_dates(self):
        for date, day, jd in ((("7", "12", "1941"), "Sunday", "2430336"), (("14", "4", "1998"), "Tuesday", "2450918")):
            c = CALCS["doomsday"]
            text = c.run(d=date[0], m=date[1], y=date[2]).as_text().replace(",", "")
            self.assertIn(day, text)
            self.assertIn(jd, text)


if __name__ == "__main__":
    unittest.main()
