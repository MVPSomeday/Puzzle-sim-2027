"""Run every test script, one after another.

Each script gets its own folder under tests/output/ so the screenshots it
saves don't end up scattered around the repo.

    python tests/run_all.py            # everything except the slow stress test
    python tests/run_all.py --all      # include big_puzzles.py (2,000 and 10,000 pieces)
    python tests/run_all.py hint mug   # just the scripts you name
"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
SLOW = {"big_puzzles"}

args = [a for a in sys.argv[1:] if not a.startswith("--")]
everything = "--all" in sys.argv

scripts = sorted(p for p in HERE.glob("*.py") if p.name != "run_all.py")
if args:
    scripts = [p for p in scripts if p.stem in args]
elif not everything:
    scripts = [p for p in scripts if p.stem not in SLOW]

failed = []
for script in scripts:
    folder = OUT / script.stem
    folder.mkdir(parents=True, exist_ok=True)
    print(f"--- {script.stem}", flush=True)
    run = subprocess.run([sys.executable, str(script)], cwd=folder, capture_output=True, text=True)
    print(run.stdout.rstrip())
    # A script fails if it crashed, or if it reported any JavaScript errors.
    js_errors = re.search(r"errors? \[(?!\])", run.stdout)
    if run.returncode != 0 or js_errors:
        failed.append(script.stem)
        print(run.stderr.rstrip()[-2000:])
        print("    FAILED")
    else:
        print("    ok")

print()
print(f"{len(scripts) - len(failed)} of {len(scripts)} passed. Screenshots are in {OUT}")
if failed:
    print("Failed:", ", ".join(failed))
    sys.exit(1)
