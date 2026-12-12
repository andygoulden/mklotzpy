"""Running one calculator on its own: a window by default, or --cli for the terminal."""
import pathlib
import sys

from .util import CalcError

USAGE = """usage: python {name}.py [--cli] [--defaults] [name=value ...]

  (no options)   open the calculator in its own window
  --cli          ask for each input in the terminal, like the original DOS program
  --defaults     print the answer without asking anything
  name=value     preset an input (implies --defaults unless --cli is given)

inputs:"""


def ask(calc, preset):
    """Original-style prompts: 'Label [default unit] ?' - Enter accepts the default."""
    given = dict(preset)
    v = calc.resolve({})
    for f in calc.fields:
        v = calc.resolve(given)
        if f.name in preset or not f.visible(v):
            continue
        while True:
            if f.kind == "data":
                s = input(f"{f.label} - data file [{f.file or 'built-in example'}] ? ").strip()
                if s:
                    try:
                        given[f.name] = pathlib.Path(s).read_text(encoding="utf-8", errors="replace")
                    except OSError as e:
                        print("  ", e)
                        continue
                break
            if f.kind == "choice":
                print(f.label + ":")
                for i, (_, l) in enumerate(f.options, 1):
                    print(f"  {i} - {l}")
            d = f.text(getattr(v, f.name))
            s = input(f"{f.label} [{d}{' ' + f.unit if f.unit else ''}] ? ").strip()
            if not s:
                break
            if f.kind == "choice" and s.isdigit() and 1 <= int(s) <= len(f.options) and s not in [k for k, _ in f.options]:
                s = f.options[int(s) - 1][0]
            try:
                f.parse(s)
            except CalcError as e:
                print("  ", e)
                continue
            given[f.name] = s
            break
    return given


def main(calc, argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    flags = {a for a in argv if a.startswith("--")}
    preset = dict(a.split("=", 1) for a in argv if "=" in a and not a.startswith("--"))
    if "--help" in flags or "-h" in argv:
        print(calc.title + "\n" + calc.summary + "\n")
        print(USAGE.format(name=calc.name))
        calc.resolve({})                                   # fills in labels and options that depend on data
        for f in calc.fields:
            extra = " | ".join(k for k, _ in f.options) if f.kind == "choice" else f.kind
            print(f"  {f.name:<10} {f.label} ({extra})")
        return
    if not (flags & {"--cli", "--defaults"} or preset):
        from .gui import run_single
        run_single(calc)
        return
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print(calc.title.upper() + "\n")
    try:
        if "--cli" in flags:
            preset = ask(calc, preset)
            print()
        print(calc.compute(calc.resolve(preset)).as_text())
    except CalcError as e:
        print("ERROR:", e)
        sys.exit(1)
    except (EOFError, KeyboardInterrupt):
        print()
        sys.exit(1)
