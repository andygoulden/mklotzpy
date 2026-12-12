"""
Collect the results of several calculations in one text file, ready to print, email or paste into something you are writing.

* In this program, press *Add to PHOTO file* under any calculator's results. They are added to the end of the file along with the calculator's name and the time.
* On this page, you can see what has been collected, add text from the clipboard, and open or clear the file.
* At a Windows command prompt, run `python photo.py` after any command. Whatever text is on the screen is added to the file, just as Marv's `PHOTO.COM` did. Add a file name to use a different file.

### How it works

The original was a 16-bit assembly-language program that copied the DOS text screen to `C:\\PHOTO`. Modern Windows can't run it, and does not let ordinary programs write there. This version reads the console window's contents through the Windows console functions and uses a file called `PHOTO.TXT` in your Documents folder.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz import capture


def compute(v, out):
    p = capture.path()
    out.value("PHOTO file", str(p))
    t = capture.read()
    if not t.strip():
        out.text("Nothing has been collected yet.")
        return
    out.value("Lines collected", len(t.splitlines()))
    out.text("")
    out.text(t.rstrip())


def panel(parent, app=None):
    """The page shown in the Windows application."""
    return capture.panel(parent, app)


def main(argv=None):
    """photo.py [file]: add the text on the console screen to the PHOTO file."""
    argv = sys.argv[1:] if argv is None else argv
    if "--window" in argv:
        from mklotz.gui import run_single
        return run_single(calc)
    if argv and argv[0].startswith("-"):
        print("usage: python photo.py [file]      add this screen's text to a file\n       python photo.py --window    show what has been collected")
        return None
    try:
        text = capture.screen()
    except OSError as e:
        print("ERROR:", e)
        sys.exit(1)
    p = capture.append(text, pathlib.Path(argv[0]) if argv else None)
    print("Added", len(text.splitlines()), "lines to", p)
    return None


calc = Calculator("Collect results in a file", "Gather the results of several calculations, or a console screen, in one text file.", [], compute, panel=panel)
calc.main = main


if __name__ == "__main__":
    calc.main()
