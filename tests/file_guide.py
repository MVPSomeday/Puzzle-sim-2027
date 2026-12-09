"""Check that docs/FILE_GUIDE.md mentions every file in the project.

A file counts as mentioned if its full path appears in backticks, e.g. `tests/hint.py`.
Files in the folders named in FOLDERS (just pictures) only need the folder listed.
Prints "errors []" when every file is listed, like the other test scripts.
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
FOLDERS = ["docs/screenshots/"]
guide = (ROOT / "docs" / "FILE_GUIDE.md").read_text(encoding="utf-8")

run = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
if run.returncode != 0:
    print("Could not list the project's files with git:", run.stderr.strip())
    sys.exit(1)


def listed(path):
    if f"`{path}`" in guide:
        return True
    return any(path.startswith(f) and f"`{f}`" in guide for f in FOLDERS)


missing = [p for p in run.stdout.splitlines() if p and not listed(p)]
for p in missing:
    print(f"Not in docs/FILE_GUIDE.md: {p}")
print("errors", missing)
sys.exit(1 if missing else 0)
