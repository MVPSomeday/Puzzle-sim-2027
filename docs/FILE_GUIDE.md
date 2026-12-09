# File guide

What every file and folder in this project is for, written for someone who doesn't write code. If you want to make a change with Claude, start with [Building with Claude](BUILDING_WITH_CLAUDE.md). For what the game does, see the [README](../README.md).

**Contents:** [The short version](#the-short-version) · [Every file](#every-file) · [Inside index.html](#inside-indexhtml) · [The test scripts](#the-test-scripts) · [Where the player's puzzles are kept](#where-the-players-puzzles-are-kept) · [Where to make a change](#where-to-make-a-change)

## The short version

The whole game is **one file**, `index.html`. Everything else in the project is there to explain the game, check it still works, or help people (and Claude) work on it safely.

| Kind of file | Files | Does the player ever see it? |
| --- | --- | --- |
| The game | `index.html` | Yes: this is the game |
| Explanations | `README.md`, `CLAUDE.md`, everything in `docs/` | No |
| Checks | everything in `tests/` and `.github/workflows/` | No |
| Housekeeping | `.gitignore`, `.github/pull_request_template.md` | No |

So a change the player will notice **always** changes `index.html`. If a pull request doesn't touch `index.html`, the game itself hasn't changed.

## Every file

### Top level

| File | What it is | When it changes |
| --- | --- | --- |
| `index.html` | **The game.** Words, layout, colours, pictures, sounds and all the rules of play, in one file of about 1 MB. Double-click it to play. See [Inside index.html](#inside-indexhtml). | Any change the player will see or hear |
| `README.md` | The project's front page on GitHub: what the game does, screenshots, how to play, how it's built and how to run the tests. | When what the player sees, how to play, or how to test changes |
| `CLAUDE.md` | Instructions Claude reads automatically at the start of every session in this project: the rules the game must follow, how to work (branches, pull requests, change log), a map of `index.html` and how to run the tests. Think of it as the briefing for a new helper. | When a rule or way of working changes |
| `.gitignore` | A list of files Git should never save: screenshots made by the tests, Python's temporary files and computer clutter such as `.DS_Store`. It keeps the project tidy. | Rarely |
| `puzzle-sim-2027/puzzle-sim-2027/.gitignore` | A leftover in the folder the game used to live in, added just before the reorganisation. It does nothing now: the `.gitignore` above already covers everything it lists. Safe to delete once the owner agrees. | When it's deleted |

### `docs/` (explanations)

| File | What it is | When it changes |
| --- | --- | --- |
| `docs/FILE_GUIDE.md` | This guide. | Whenever a file is added, renamed or removed, or a file's job changes. `tests/file_guide.py` fails if a file is missing from it |
| `docs/BUILDING_WITH_CLAUDE.md` | A step-by-step guide to making a change with Claude, with the words explained, the to-do list (GitHub Issues), example requests and how to read a pull request. | When the way of working changes |
| `docs/CHANGELOG.md` | A diary of changes, newest first: what changed and how it was checked. | With **every** change |
| `docs/screenshots/` | The pictures shown in the README. `menu.jpg` is also the photo two of the tests turn into a puzzle, so don't delete it. | When the game looks different |

### `.github/` (GitHub settings)

| File | What it is | When it changes |
| --- | --- | --- |
| `.github/workflows/ci.yml` | Instructions for GitHub's automatic checks. On every pull request, GitHub sets up a fresh computer, looks over the test scripts for mistakes and runs all the tests (except the slow 10,000-piece one). The green tick or red cross on a pull request comes from here. | Rarely |
| `.github/pull_request_template.md` | The form that appears when someone opens a pull request: what changed, every file touched and why, how it was checked, and what wasn't tested. | Rarely |

### `tests/` (automatic checks)

| File | What it is |
| --- | --- |
| `tests/run_all.py` | Runs every test script one after another and prints a pass or fail for each, then a summary. This is the one to run. |
| `tests/README.md` | A table of what each test script checks. |
| `tests/file_guide.py` | Checks that this guide mentions every file in the project. It doesn't open the game. |
| The other `tests/*.py` | One script per part of the game. Each opens the game in a hidden copy of Chrome, plays it like a person would (clicking, dragging), takes screenshots, and fails if anything goes wrong. See [The test scripts](#the-test-scripts). |

Screenshots the tests take go into `tests/output/`. That folder isn't saved in the project (see `.gitignore`), so it only exists on the computer that ran the tests.

## Inside index.html

`index.html` has three parts, one after another:

| Part | Lines (roughly) | What it does |
| --- | --- | --- |
| Styles (CSS) | 8 to 198 | How things look: colours, fonts, button shapes, sizes, pop-up layout. Text size scales with one setting, `--s`. |
| Page layout (HTML) | 199 to 337 | The buttons, menus and pop-ups that exist on the page, each with a name (an "id") such as `btnDemo` (the demo button) or `tSort` (the Sort pieces button). |
| Program (JavaScript) | 338 to 2544 | Everything the game *does*. Split into sections, listed below. |

Three lines are enormous because they hold pictures written out as text (called "base64"): line ~373 is the table's wood, line ~374 the desk's wood, and line ~1614 the photo of London from the window. **Claude is told never to read these lines whole**, because each is hundreds of thousands of characters of gibberish.

The program's sections, in order. Each starts with a heading like `/* ---- settings ---- */`, so you can ask Claude to "look at the settings section".

| Section | What it does |
| --- | --- |
| `settings` | Remembers the player's choices (text size, sound, volume, names, snap help) in the browser |
| `random + noise`, `table finishes` | Makes the wood grain and table colours |
| `jigsaw geometry` | Works out the shape of each piece: the knobs and holes |
| `colour trays` | Groups pieces by colour for the palette and the Sort tool |
| `sound (synthesised, no files)` | Makes every sound from scratch: the click, the join, the "ding-ding", the fanfare. There are no sound files |
| `storage (IndexedDB)` | Saves puzzles inside the browser |
| `puzzle folders on this computer` | The optional "keep puzzles in folders" feature (Chrome and Edge only) |
| `THE OFFICE` | Draws the home screen: the London skyline, the room, the desk, the lamp, the mug, the cigar and the moving city lights |
| `PUZZLE MODEL` | Cuts a picture into pieces, lays them out, the Sort tool, and joining pieces together |
| `TABLE RENDERING` | Draws the puzzle table, and handles the camera (zooming and moving around) and the mouse |
| `PALETTE` | The colour palette on the right-hand side and the "Where does it go?" hint |
| `HUD / UI` | The buttons along the top and bottom, pop-up messages, the help and Settings windows |
| `CREATOR` | The "make a puzzle" screen: piece count, shape, size, table |
| `ENTER / LEAVE / SAVE` | Starting a puzzle, going back to the office, saving progress, and the "Well done!" screen |
| `THE GALLERY` | The gilded gallery of finished puzzles, captions and collections |
| `ACHIEVEMENTS` | The 100 medals, one for every 10 finished puzzles |
| `MAIN LOOP` | Redraws the screen many times a second, and the menu on the office computer |

The very last line, `window.__ps`, is a back door the tests use to look inside the game. Renaming things it mentions will break the tests.

## The test scripts

Each script plays one part of the game automatically. A script **passes** when it finishes and reports `errors []` (meaning "no errors").

| Script | What it plays through |
| --- | --- |
| `tests/demo_puzzle.py` | The demo puzzle: placing pieces, snapping, the tools, the "Well done!" screen and back to the office |
| `tests/photo_to_finish.py` | Making a puzzle from a photo, solving it, and seeing it in the gallery |
| `tests/resume_puzzle.py` | Leaving a puzzle and picking it up again |
| `tests/gallery.py` | Captions, collections and favourites in the gallery |
| `tests/medals.py` | Earning medals and the trophy cabinet |
| `tests/sort_pieces.py` | The Sort pieces tool |
| `tests/hint.py` | The "Where does it go?" hint |
| `tests/lamp.py` | Switching the desk lamp on and off |
| `tests/mug.py` | The NANNY / GRANDAD mug swapping over |
| `tests/sound_levels.py` | How loud every sound is at Soft, Normal and Loud |
| `tests/screen_sizes.py` | Every menu on three screen sizes, from a small laptop up |
| `tests/extra_large_text.py` | Extra-large text on a small laptop, checking buttons stay on screen |
| `tests/puzzle_folders.py` | The "keep puzzles in folders" feature, using a pretend folder |
| `tests/big_puzzles.py` | 2,000 and 10,000 piece puzzles, to check they stay smooth. Slow, so only run with `--all` |
| `tests/file_guide.py` | Not a game test: checks this guide lists every file |

## Where the player's puzzles are kept

None of the player's puzzles are in this project. They live on the player's own computer:

| Where | What | Notes |
| --- | --- | --- |
| Inside the browser (IndexedDB) | Every puzzle: picture, piece positions, progress | Clearing the browser's data deletes these |
| Inside the browser (localStorage) | Settings and medals | Same |
| A `Puzzle Sim 2027` folder, if the player chose one | A copy of each puzzle: the picture and a `puzzle.json` file | Chrome and Edge only |

Because of this, any change to **how** puzzles are saved must still open puzzles saved the old way. Otherwise Nanny & Grandad would lose their progress.

## Where to make a change

| You want to change… | Files that change |
| --- | --- |
| Words the player reads | `index.html`; `README.md` if the README quotes them; `docs/CHANGELOG.md` |
| How something looks | `index.html` (the styles at the top, or the drawing code for the office and table); new screenshots in `docs/screenshots/` if the README's pictures are now out of date; `docs/CHANGELOG.md` |
| A sound | `index.html` (the `sound` section); `docs/CHANGELOG.md`. Run `sound_levels.py` |
| How the puzzle plays (cutting, dragging, snapping, sorting) | `index.html`; maybe a test in `tests/`; `docs/CHANGELOG.md`. Run the tests with `--all` |
| How puzzles are saved | `index.html` (`storage` and `puzzle folders` sections); `tests/puzzle_folders.py` and `tests/resume_puzzle.py`; `docs/CHANGELOG.md`. Old saves must still open |
| Add a new feature | `index.html`; a new test script in `tests/` and a row in `tests/README.md`; `README.md`; this guide if a file was added; `docs/CHANGELOG.md` |
| Add, rename or remove a file | That file; this guide; `README.md` ("What's in this repo"); `docs/CHANGELOG.md` |
| A new release | `APP_VERSION` in `index.html`; the Version line in `README.md`; `docs/CHANGELOG.md` |
| How Claude should work | `CLAUDE.md`; `docs/BUILDING_WITH_CLAUDE.md` if it affects the steps |
