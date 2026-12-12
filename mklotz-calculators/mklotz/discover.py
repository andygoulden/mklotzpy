"""Finds the calculators and reference pages in the three group folders."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(getattr(sys, "_MEIPASS", pathlib.Path(__file__).resolve().parent.parent))
GROUPS = [("home_shop_software", "Home shop"), ("mathematical_software", "Mathematical"), ("miscellaneous_software", "Miscellaneous")]


class Page:
    """A reference page: a Markdown file with no calculator beside it."""

    def __init__(self, path):
        self.path, self.folder, self.name, self.group = path, path.parent, path.stem, path.parent.parent.name
        lines = path.read_text(encoding="utf-8").split("\n")
        self.title = lines[0].lstrip("# ").strip()
        self.summary = next((l for l in lines[1:] if l.strip()), "")


def load(path):
    """The Calculator described by one .py file."""
    path = pathlib.Path(path)
    name = f"mklotz_{path.parent.name}_{path.stem}"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        try:
            spec.loader.exec_module(mod)
        except BaseException:
            del sys.modules[name]
            raise
    return sys.modules[name].calc


def scripts(group, root=ROOT):
    return sorted((root / group).glob("*/*.py"), key=lambda p: p.stem)


def calculators(group, root=ROOT):
    return [load(p) for p in scripts(group, root)]


def pages(group, root=ROOT):
    return [Page(p) for p in sorted((root / group).glob("*/*.md")) if not any(p.parent.glob("*.py"))]
