"""Builds "Mklotz Calculators.exe" for Windows.

    python -m pip install pyinstaller
    python tools/build_exe.py

The exe carries Python, every calculator, its data, notes and pictures, so it runs on a PC without Python.
"""
import pathlib
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = "Mklotz Calculators"
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True


def modules():
    """Library modules the calculators import. PyInstaller cannot see these, as the calculators are bundled as data."""
    import ast
    found = set()
    for g in GROUPS:
        for p in (ROOT / g).rglob("*.py"):
            for n in ast.walk(ast.parse(p.read_text(encoding="utf-8"))):
                if isinstance(n, ast.Import):
                    found |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom) and n.module:
                    found.add(n.module)
    return sorted(found) + [f"mklotz.{p.stem}" for p in (ROOT / "mklotz").glob("[a-z]*.py")]


def main():
    import PyInstaller.__main__
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        args = [str(ROOT / "calculators.py"), "--onefile", "--windowed", "--noconfirm", "--clean", "--name", NAME,
                "--icon", str(ROOT / "mklotz" / "icon.ico"), "--paths", str(ROOT),
                "--add-data", f"{ROOT / 'mklotz' / 'icon.png'};mklotz",
                "--distpath", str(ROOT), "--workpath", str(t / "work"), "--specpath", str(t)]
        for g in GROUPS:
            # the .svg files are only for reading the notes outside the program, which draws its own
            shutil.copytree(ROOT / g, t / g, ignore=shutil.ignore_patterns("__pycache__", "*.svg"))
            args += ["--add-data", f"{t / g};{g}"]
        for m in modules():
            args += ["--hidden-import", m]
        PyInstaller.__main__.run(args)
    exe = ROOT / (NAME + ".exe")
    print(f"\nBuilt {exe}  ({exe.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    from mklotz.discover import GROUPS as _groups
    GROUPS = [g for g, _ in _groups]
    main()
