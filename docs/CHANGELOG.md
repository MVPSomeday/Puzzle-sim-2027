# Change log

What changed and how it was checked. Newest first. Add an entry with every change.

## 9 December 2026: Plain-English guides for people who don't write code

**What changed:** added `docs/FILE_GUIDE.md` (what every file and every section of `index.html` is for) and `docs/BUILDING_WITH_CLAUDE.md` (the words explained, how a change happens, example requests, how to read and try a pull request, and using GitHub Issues as the to-do list). The pull request template now asks for every file touched and why, and how to try the change. `CLAUDE.md` tells Claude that the people asking may not be programmers, to explain everything plainly, and to use GitHub Issues as the to-do list. Added `tests/file_guide.py`, which fails if a file is missing from the File guide. The README links to both guides. `index.html` did not change.

**How it was checked:** `python tests/run_all.py` (all 14 scripts, including the new one) and `ruff check tests --select F`. `file_guide.py` was also run with a file left out of the guide, to show it fails. Nobody who doesn't write code has followed the guide yet.

## 9 December 2026: Repo reorganised and project set-up added

**What changed:** the game, screenshots and tests moved from `puzzle-sim-2027/puzzle-sim-2027/` to the top of the repo, so GitHub shows the README and GitHub Pages can serve the game. Test scripts and screenshots got descriptive names. Added `tests/run_all.py`, `.gitignore`, `CLAUDE.md`, this change log, a pull request template and GitHub checks (`.github/workflows/ci.yml`). The README gained the GitHub Pages play link and four more screenshots. Removed three unused imports from the tests. `index.html` did not change.

**How it was checked:** `python tests/run_all.py` passed all 13 scripts from the new layout, and `ruff check tests --select F` passes. The same checks then passed on GitHub. The slow `big_puzzles.py` was not run.

## Version 1.1 (December 2026)

The release as first uploaded to GitHub. No change log was kept before this.
