# Test scripts

Playwright (Python) scripts that drive `../index.html` in Chromium. Each prints `errors []` when no JavaScript errors were thrown, and saves screenshots into the current folder.

| Script | What it checks |
| --- | --- |
| t1.py | Demo puzzle: placing pieces, snapping, the tools, the win screen and back to the office |
| t7.py | Gallery: captions, collections, favourites |
| t8.py | Medals and the trophy cabinet |
| t13.py | Resuming a puzzle from the office computer and the My puzzles list |
| t16.py | Banker's lamp on and off, and waking the monitor |
| t18.py | The NANNY / GRANDAD mug swapping each time you go in and out of the menu |
| t19.py | Sort pieces: edges apart, colour mats, joined pieces |
| t20b.py | Peak level of every sound at Soft, Normal and Loud (renders the audio offline) |
| t21.py | Every menu screen at 1366×768, 1280×1024 and 1920×1080 |
| t22.py | Making a puzzle from a photo, solving it, the win screen and the gallery |
| t23.py | 2,000 and 10,000 piece puzzles: cut time, drag frame time, save, sort |
| t25.py | Extra-large text on a small laptop screen |
| t26.py | Puzzle folders: setup, saving, moving to Finished, restoring from disk, deleting |
| t29.py | "Where does it go?" hint |

`t26.py` uses the browser's private file system as a stand-in for a real folder, because the folder picker window can't be opened in automated tests.
