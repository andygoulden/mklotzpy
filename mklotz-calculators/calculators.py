"""Opens the window with every calculator.    python calculators.py [name]"""
import sys

sys.dont_write_bytecode = True
from mklotz import capture  # noqa: E402,F401  (named here so that the Windows build includes it)
from mklotz.gui import App  # noqa: E402

if __name__ == "__main__":
    App(sys.argv[1] if len(sys.argv) > 1 else None).run()
