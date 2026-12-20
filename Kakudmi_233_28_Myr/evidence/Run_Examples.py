"""Run the annotated chapter examples with the Python standard library.

Examples from the extracted book directory
    python -X utf8 Run_Examples.py 7
    python -X utf8 Run_Examples.py all
    python -X utf8 Run_Examples.py --list

Each example has its own numerical check. This launcher runs examples in
separate interpreters so one chapter cannot change the next chapter's
variables. It writes no study results and needs no internet access.
The larger calculations in Research have their own inputs and dependencies.
"""

import argparse
from pathlib import Path
import subprocess
import sys

# Resolve relative paths from this file so the command also works from a
# different working directory. Only numbered examples are eligible.
HOME = Path(__file__).resolve().parent
FILES = {int(p.name[:2]): p for p in sorted((HOME / "Examples").glob("[0-9][0-9]_*.py"))}


def main() -> int:
    """Select chapters, show their actual output and return a failing exit code on error."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", nargs="?", default="all", help="1 to 18, or all")
    parser.add_argument("--list", action="store_true", help="show the example filenames")
    args = parser.parse_args()
    if set(FILES) != set(range(1, 19)):
        parser.error("Extract the whole book before running the launcher.")
    if args.list:
        for number, path in FILES.items():
            print(f"{number:02d}   {path.name}")
        return 0
    if args.chapter == "all":
        selected = list(FILES)
    elif args.chapter.isdecimal() and int(args.chapter) in FILES:
        selected = [int(args.chapter)]
    else:
        parser.error("Choose a chapter number between 1 and 18, or all.")

    failed = []
    for number in selected:
        script = FILES[number]
        print(f"\n--- {script.name} ---", flush=True)
        # No shell is involved. In isolated mode each example uses the
        # standard library even if similarly named modules exist nearby.
        result = subprocess.run([sys.executable, "-I", "-X", "utf8", str(script)])
        if result.returncode:
            failed.append(script.name)
    if failed:
        print("Review the errors above for " + ", ".join(failed), file=sys.stderr)
        return 1
    print(f"\n{len(selected)} example(s) completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

