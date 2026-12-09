# Puzzle Sim 2027

A cosy jigsaw puzzle game made as a Christmas present for my grandparents, Nanny & Grandad. It turns any photo into a jigsaw of 100 to 10,000 pieces, set in a 1990s Fleet Street newspaper office high above London at night.

![The office when the game opens](docs/screenshots/office-standing.jpg)

**Play it:** open **https://mvpsomeday.github.io/Puzzle-sim-2027/** in your browser, or download `index.html` and double-click it. There's nothing to install, and the downloaded file works without the internet. It works best in Google Chrome or Microsoft Edge.

## What it does

- **Photo to puzzle:** pick any photo, then choose the piece count (100–10,000), the piece shape (classic, big knobs or square), the piece size and the table finish.
- **Mouse-only, large text:** made for older players. Text size goes up to extra large, and pop-ups always keep their buttons on screen.
- **Helpful sounds:** a click when a piece is placed, a softer click when two pieces join on the table, and a "ding-ding" when you are close. There is also a fanfare when you finish, and the volume can be set to Soft, Normal or Loud.
- **Help when stuck:**
  - **Sort pieces:** moves loose pieces onto labelled mats, with the edges on one mat and the rest grouped by colour.
  - **Where does it go?:** makes the selected piece's spot on the board glow.
  - **Colour palette, magnifier and box-lid picture.**
  - **Generous snapping** and a **faint picture** on the board.
- **The office:** the menu lives on a CRT computer on Grandad's desk, and the office has:
  - a banker's lamp you can switch on and off;
  - a mug that alternates between NANNY and GRANDAD;
  - a cigar that smoulders in a crystal ashtray;
  - the city outside, with searchlights, planes and the odd police light.
- **Gallery and trophies:** finished puzzles hang in a gilded gallery with captions and collections, and a medal is earned every 10 puzzles, up to 1,000.
- **Saving:** progress saves automatically in the browser. In Chrome or Edge it can also be kept in a real folder on the computer:

  ```
  Puzzle Sim 2027/
     Pictures to puzzle/          <- photos to make puzzles from
     Puzzle gallery/In progress/  <- one folder per puzzle: picture + puzzle.json
     Puzzle gallery/Finished/
  ```

  <img src="docs/screenshots/folders.jpg" alt="The game offering to keep puzzles in a folder" width="600">

| Sort pieces | Where does it go? | Well done! |
| --- | --- | --- |
| ![Sort pieces](docs/screenshots/sort-pieces.jpg) | ![Hint](docs/screenshots/hint.jpg) | ![Win screen](docs/screenshots/well-done.jpg) |
| **The menu** | **Making a puzzle** | **The gallery** |
| ![The menu on the office computer](docs/screenshots/menu.jpg) | ![Choosing pieces, shape, size and table](docs/screenshots/puzzle-maker.jpg) | ![A finished puzzle framed in the gallery](docs/screenshots/gallery.jpg) |

## How it's built

Everything is in one self-contained file, `index.html` (about 1 MB). It uses plain HTML, CSS and JavaScript, with no libraries, frameworks or build step.

- **Rendering:** the puzzle table and the office are drawn on `<canvas>`. Pieces are cut with Bézier edge curves and pre-rendered into sprite atlases, so even 10,000 pieces drag smoothly. While a piece is dragged, everything else is cached.
- **Office scene:** the office is drawn from code in layers: the room, the desk, then live props. A colour-grading pass gives it the "noir" look. The window view is an embedded photo with animated lights on top.
- **Sound:** every sound effect is synthesised with the Web Audio API, so there are no audio files.
- **Storage:** IndexedDB keeps a working copy of each puzzle. The File System Access API (`showDirectoryPicker`) mirrors it into the folders above, syncing both ways in Chrome and Edge.
- **Window photo:** "London from the Shard" by Jordan Ryskamp, via [Unsplash](https://unsplash.com), embedded as base64 in `index.html`. The desk and table wood textures are embedded the same way.

The quickest way to find your way around `index.html` is to search for the `/* ----- ... ----- */` section headers.

## Tests

The `tests/` folder holds the [Playwright](https://playwright.dev/python/) scripts used to check each release. They cover:

- playing a puzzle through to the win screen;
- the gallery, medals and resuming a saved puzzle;
- the sort tool and the hint;
- the folder sync;
- three screen sizes and extra-large text;
- sound levels;
- a 10,000-piece stress test.

To run them:

```
pip install playwright
python -m playwright install chromium
python tests/run_all.py              # every script except the slow 10,000-piece test
python tests/run_all.py --all        # include it
python tests/run_all.py photo_to_finish   # just one: make a puzzle, solve it, check the win screen and gallery
```

Each script prints `errors []` when the page threw no JavaScript errors. `run_all.py` gives each script its own folder under `tests/output/` for the screenshots it saves; that folder is ignored by git. See [tests/README.md](tests/README.md) for what each script checks.

## What's in this repo

```
index.html                     the whole game: open it in a browser to play
docs/BUILDING_WITH_CLAUDE.md   how to change the game with Claude if you're not a programmer
docs/FILE_GUIDE.md             what every file is for, in plain English
docs/CHANGELOG.md              what changed in each update and how it was checked
docs/screenshots/              pictures used in this README (menu.jpg is also the test photo)
tests/                         Playwright scripts that check each release
.github/                       the pull request template and the checks GitHub runs on every pull request
CLAUDE.md                      notes for working on the code with Claude (layout of index.html, rules, testing)
```

**Want to change something but don't write code?** Read [Building with Claude](docs/BUILDING_WITH_CLAUDE.md). It explains the words, the steps and how to check a change before it goes into the game. The [File guide](docs/FILE_GUIDE.md) explains what each file does.

## Version

1.1 (December 2026). Made with love for Nanny & Grandad.
