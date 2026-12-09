# Test scripts

Playwright (Python) scripts that drive `../index.html` in Chromium. Each prints `errors []` when no JavaScript errors were thrown, and saves screenshots into the folder it is run from.

The easiest way to run them is `python tests/run_all.py` from the top of the repo. It runs each script in its own folder under `tests/output/` and prints a pass/fail summary. Add `--all` to include the slow `big_puzzles.py`, or name scripts to run just those (`python tests/run_all.py hint mug`).

| Script | What it checks | Was |
| --- | --- | --- |
| demo_puzzle.py | Demo puzzle: placing pieces, snapping, the tools, the win screen and back to the office | t1 |
| gallery.py | Gallery: captions, collections, favourites | t7 |
| medals.py | Medals and the trophy cabinet | t8 |
| resume_puzzle.py | Resuming a puzzle from the office computer and the My puzzles list | t13 |
| lamp.py | Banker's lamp on and off, and waking the monitor | t16 |
| mug.py | The NANNY / GRANDAD mug swapping each time you go in and out of the menu | t18 |
| sort_pieces.py | Sort pieces: edges apart, colour mats, joined pieces | t19 |
| sound_levels.py | Peak level of every sound at Soft, Normal and Loud (renders the audio offline) | t20b |
| screen_sizes.py | Every menu screen at 1366×768, 1280×1024 and 1920×1080 | t21 |
| photo_to_finish.py | Making a puzzle from a photo, solving it, the win screen and the gallery | t22 |
| big_puzzles.py | 2,000 and 10,000 piece puzzles: cut time, drag frame time, save, sort (slow) | t23 |
| extra_large_text.py | Extra-large text on a small laptop screen | t25 |
| puzzle_folders.py | Puzzle folders: setup, saving, moving to Finished, restoring from disk, deleting | t26 |
| hint.py | "Where does it go?" hint | t29 |
| file_guide.py | `docs/FILE_GUIDE.md` lists every file in the project (doesn't open the game) | new |

`puzzle_folders.py` uses the browser's private file system as a stand-in for a real folder, because the folder picker window can't be opened in automated tests. `photo_to_finish.py` and `puzzle_folders.py` use `docs/screenshots/menu.jpg` as their test photo.
