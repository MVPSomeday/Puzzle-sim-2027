# Change log

What changed and how it was checked. Newest first. Add an entry with every change.

## 9 December 2026: Repo reorganised and project set-up added

**What changed:** the game, screenshots and tests moved from `puzzle-sim-2027/puzzle-sim-2027/` to the top of the repo, so GitHub shows the README and GitHub Pages can serve the game. Test scripts and screenshots got descriptive names. Added `tests/run_all.py`, `.gitignore`, `CLAUDE.md`, this change log, a pull request template and GitHub checks (`.github/workflows/ci.yml`). The README gained the GitHub Pages play link and four more screenshots. Removed three unused imports from the tests. `index.html` did not change.

**How it was checked:** `python tests/run_all.py` passed all 13 scripts from the new layout, and `ruff check tests --select F` passes. The slow `big_puzzles.py` was not run, and the GitHub checks have not yet run on GitHub itself.

## Version 1.1 (December 2026)

The release as first uploaded to GitHub. No change log was kept before this.
