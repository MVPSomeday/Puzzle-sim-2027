# Puzzle Sim 2027

A jigsaw puzzle game made as a Christmas present for Nanny & Grandad. The whole game is one file, `index.html`, and it runs by opening that file in Chrome or Edge, or from GitHub Pages. See `README.md` for what the game does.

## Rules the game follows

- **One self-contained file.** Everything lives in `index.html`: HTML, CSS (lines ~8–198) and one `<script>` (lines ~338–2544). Don't split it into separate files, and don't add libraries, frameworks, a build step or a CDN link.
- **Works offline.** No network requests. Images are embedded as base64 data URLs, and sounds are synthesised with the Web Audio API, so there are no audio files.
- **Made for older players.** Mouse only, with no keyboard shortcuts needed to play. Text scales with the `--s` CSS variable (`settings.textSize`; `extra_large_text.py` tests it at 1.3), and pop-ups must keep their buttons on screen at extra-large text on a 1366×768 laptop. Use plain, friendly wording in anything the player sees.
- **British English** in all player-facing text (colour, favourite).

## Who works on this

The people asking for changes may not be programmers. They describe what they want; you make the change, check it and explain it. `docs/BUILDING_WITH_CLAUDE.md` is their guide to working with you, and `docs/FILE_GUIDE.md` explains every file. Keep both true.

- Explain in plain British English, as you would to someone who has never seen code. Define any technical word the first time you use it, or avoid it.
- Before a big change, or when a request could mean several things, set out the plan in a few lines and wait for a yes.
- When you finish, say in a few lines what changed for the player, what was tested, what was not, how to try it, and give the pull request link.
- Offer to put the changed game up as a page in the Claude app so they can try it before merging.

## How to work

- Make a branch for each change and open a pull request. Never push straight to `main`.
- Keep each pull request to one change, and fill in every section of the template in plain words. Under **Files changed**, list every file the pull request touches, each with one sentence on what changed in it and why.
- The project's to-do list is GitHub Issues. When asked to add a task, open an issue saying what, why, the steps and how to tell it's done. When a pull request does a task, write `Closes #N` in its description so the issue closes when it's merged. The repo is public, so nothing private goes in an issue.
- Add a short entry at the top of `docs/CHANGELOG.md` in the same pull request (what changed, how it was checked).
- Update `README.md` when what the player sees, how to play or how to test changes.
- Update `docs/FILE_GUIDE.md` when a file is added, renamed or removed, or a file's job changes. `tests/file_guide.py` fails if a file isn't listed in it.
- GitHub runs `ruff check tests --select F` and `python tests/run_all.py` on every pull request. Keep them passing.
- Say plainly what was and was not tested. Never claim something works if it has not been run.
- Ask before deleting files or adding anything the game would download.

## Finding your way around `index.html`

The file is about 1 MB, but most of that is three base64 images, each on a single line:

| Line | Constant | What it is |
| --- | --- | --- |
| ~373 | `EMBED_WOOD_TILE` | table wood texture |
| ~374 | `EMBED_DESK_WOOD` | desk wood texture |
| ~1614 | `EMBEDDED_VIEW` | the London night view from the window (photo by Jordan Ryskamp, Unsplash) |

**Never read or print those lines whole.** Use `grep -n` with `cut -c1-200`, or read line ranges that skip them, so the base64 doesn't flood the context. When editing, don't touch them unless you're replacing an image.

To find a part of the code, search for the section headers, e.g. `grep -n "/\* ---" index.html`. The main ones are:

- `settings` (stored in localStorage under `puzzlesim2027.settings`)
- `jigsaw geometry`, `colour trays`
- `sound (synthesised, no files)`: `sndClick`, `sndJoin`, `sndWin`, etc.
- `storage (IndexedDB)`: database `puzzlesim2027`, store `puzzles`
- `puzzle folders on this computer`: the File System Access sync (`FS`)
- the office scene: `executive suite`, `noir: grading + a living city`, `Fleet Street desk`
- the table: `layouts`, `the sorting tool`, `moving, joining, placing`, `camera`, `picking`, `input`, `winning`
- `the terminal menu inside the monitor`

The version number is `APP_VERSION` (currently `'1.1'`). Update it, and the Version line in `README.md`, when making a release.

Saved data has to keep loading. Players have puzzles saved in IndexedDB and in their `Puzzle Sim 2027` folder (`puzzle.json` per puzzle), so any change to the saved format must still read the old format.

## Testing

Setup (once):

```
pip install playwright
python -m playwright install chromium
```

Run from the top of the repo:

```
python tests/run_all.py                 # all scripts except the slow stress test
python tests/run_all.py --all           # include big_puzzles.py (2,000 and 10,000 pieces)
python tests/run_all.py hint mug        # just the named scripts
```

A script passes when it exits cleanly and prints `errors []` (no JavaScript errors). Screenshots go to `tests/output/<script>/`, which is ignored by git. Look at them when a change affects how something looks. `tests/README.md` says what each script checks.

The tests reach into the game through `window.__ps` (defined at the end of the script): `P` (the current puzzle), `cam`, `dropGroup`, `saveNow`, `settings`, `renderTable`, `markDirty`, `FS`. They also call some globals directly, such as `settings`, `saveSettings`, `homeView`, `LAMP`, `mugName`, `toggleLamp`, `mergeGroups`, `DB` and the `snd*` functions. Renaming any of these, or element ids like `#btnDemo`, `#cGo` and `#tSort`, will break tests, so update the tests in the same change.

Before calling a change done, run `run_all.py` and make sure everything passes. Run `--all` too if the change touches cutting, rendering, dragging, saving or sorting. The folder picker can't open in automated tests, so `puzzle_folders.py` uses the browser's private file system instead. Real folder syncing still needs a quick check by hand in Chrome.
