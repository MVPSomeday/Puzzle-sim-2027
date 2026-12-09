# Building with Claude

How to change Puzzle Sim 2027 with Claude's help if you're not a programmer. You describe what you want in plain words; Claude makes the change, checks it, and explains it. Your job is to say what you want, read Claude's explanation, try the result, and decide whether to keep it.

To see what each file is for, read the [File guide](FILE_GUIDE.md).

**Contents:** [Words you'll see](#words-youll-see) · [What you need](#what-you-need) · [How a change happens](#how-a-change-happens) · [The to-do list](#the-to-do-list) · [Asking for a change](#asking-for-a-change) · [Reading a pull request](#reading-a-pull-request) · [Trying a change yourself](#trying-a-change-yourself) · [Saying yes or no](#saying-yes-or-no) · [If something goes wrong](#if-something-goes-wrong) · [Things Claude should always do](#things-claude-should-always-do)

## Words you'll see

| Word | What it means |
| --- | --- |
| **Repository** (or "repo") | The project's folder on GitHub, with every file and the full history of changes |
| **GitHub** | The website that stores the repository: github.com/MVPSomeday/Puzzle-sim-2027 |
| **`main`** | The official copy of the game. GitHub Pages plays whatever is in `main` |
| **Branch** | A separate working copy for one change, so `main` isn't touched until the change is approved. Like drafting a letter before sending it |
| **Commit** | A saved step on a branch, with a note saying what it did |
| **Pull request** (or "PR") | A request to copy a branch's changes into `main`. It shows exactly what changed, line by line, with an explanation, so someone can check it before it goes in |
| **Issue** | One task on the project's to-do list, kept in the **Issues** tab on GitHub. It can be a job to do, an idea or something that's broken |
| **Merge** | Saying yes to a pull request: its changes go into `main` and the game is updated |
| **Diff** | The before-and-after view of a file. Removed lines are red with a `-`; added lines are green with a `+` |
| **Checks** (or "CI") | GitHub's automatic tests, run on every pull request. A green tick means they passed; a red cross means something failed |
| **Test script** | A small program that plays part of the game automatically and reports any errors |
| **Change log** | `docs/CHANGELOG.md`, the diary of what changed and how it was checked |
| **`CLAUDE.md`** | The briefing Claude reads at the start of every session: the game's rules and how to work |

## What you need

| What | Why |
| --- | --- |
| A GitHub account with access to the repository | To see and approve pull requests. Ask the owner (MVPSomeday) to add you |
| Claude, with GitHub connected | So Claude can read the project and open pull requests. In Claude, connect GitHub and choose this repository |
| Google Chrome or Microsoft Edge | To try the game |

You don't need to install anything else. Claude runs the tests on its own computer, and GitHub runs them again on every pull request.

## How a change happens

| Step | Who | What happens |
| --- | --- | --- |
| 1 | You | Tell Claude what you want, in your own words |
| 2 | Claude | Asks any questions it needs, then makes a **branch** for this one change |
| 3 | Claude | Changes the files, updates the change log and any guides, and runs the tests |
| 4 | Claude | Opens a **pull request** explaining what changed, every file touched and why, what was tested and what wasn't |
| 5 | GitHub | Runs the **checks** on the pull request: wait for a green tick |
| 6 | You | Read the pull request, and try the change if it affects the game (see [Trying a change yourself](#trying-a-change-yourself)) |
| 7 | You | Ask Claude for any changes, or **merge** it. GitHub Pages updates within a few minutes |

`main` is never changed directly. Nothing reaches the game until a person merges a pull request, so you can't break the game just by asking Claude for something.

## The to-do list

The project's to-do list is the **Issues** tab at the top of the repository on GitHub. Each task is one **issue**, with a number such as #3. Pull requests share the same numbering, so #1 and #2 are pull requests and #3 is the first issue.

| You want to… | Do this |
| --- | --- |
| See what's left to do | Open the **Issues** tab. It shows open tasks first |
| Add a task | Ask Claude ("Add a task to make the hint glow brighter"), or press **New issue** on GitHub. Write what you want and why, and how you'll know it's done |
| Get Claude to do a task | Give Claude the link or number: "Please do issue #5." |
| Tick a task off | Open it and press **Close issue**. If a pull request does the task, Claude writes "Closes #5" in its description, and the issue closes by itself when the pull request is merged |

The repository is public, so anyone can read the issues. Don't put anything private in them, such as email addresses or family details.

## Asking for a change

Say **what** you want and **why**, as you'd say it to a person. You don't need to know which file or line. Keep to one change per request: two small requests are easier to check than one big one.

Good requests:

- "Grandad finds the Sort pieces button hard to spot. Can you make it bigger and a brighter colour?"
- "Add a 50-piece option for quick puzzles."
- "When a puzzle is finished, the message should say 'Well done, Nanny and Grandad!' if their names are set."
- "The mug sometimes shows the wrong name. Can you find out why?"
- "Explain what happens when someone clicks Start the demo, step by step."

Questions are fine too. You can ask Claude to explain any file, any pull request or any part of the game before changing anything: "What does `tests/run_all.py` do?", "What would this change affect?"

Useful things to add to a request:

| Add… | When |
| --- | --- |
| "Show me the plan before you start." | For anything big, or if you're not sure what you want |
| "Explain it as if I've never seen code." | Whenever an explanation is too technical |
| "Send me a screenshot." | For anything visual |
| "Let me play it here first." | Claude can put the changed game up as a page in the Claude app for you to try |

## Reading a pull request

Open the link Claude gives you. A pull request page has these tabs:

| Tab | What's there | What to look at |
| --- | --- | --- |
| **Conversation** | Claude's explanation and any comments | Read the description. Does "What changed" match what you asked for? Is "What was not tested" acceptable? |
| **Commits** | Each saved step | Usually nothing |
| **Checks** | GitHub's automatic tests | A green tick. If it's a red cross, ask Claude to fix it |
| **Files changed** | Every changed line, red for removed and green for added | Skim the file names against the list in the description. You don't need to read the code |

Every pull request description has the same sections (from `.github/pull_request_template.md`):

| Section | What it tells you |
| --- | --- |
| **What changed** | In plain words, what's different for the player or the project |
| **Why** | The reason, if it isn't obvious |
| **Files changed** | Every file touched, each with one sentence on why. Check it against the File guide |
| **How it was checked** | Which tests were run and what was looked at by hand |
| **What was not tested** | What nobody has checked yet. Anything listed here, you may want to try yourself |
| **How to try it yourself** | Steps to see the change in the game |

If any of it doesn't make sense, ask Claude in the chat: "Explain the Files changed section of the pull request in simpler words."

## Trying a change yourself

Three ways, easiest first:

1. **Ask Claude to put it up as a page** in the Claude app, then play it in your browser.
2. **Download the changed file.** On the pull request, open **Files changed**, find `index.html`, click the `…` menu, choose **View file**, then **Download raw file**. Double-click the downloaded file to play it.
3. **After merging**, play it at https://mvpsomeday.github.io/Puzzle-sim-2027/ (allow a few minutes, then refresh).

Test puzzles you make in a downloaded copy are saved in your browser alongside any others, so use a computer that isn't Nanny & Grandad's.

## Saying yes or no

| You want to… | Do this |
| --- | --- |
| Keep the change | Press the green **Merge pull request** button on GitHub, then **Confirm**. Then press **Delete branch** |
| Change something | Tell Claude in the chat what to change. It will update the same pull request |
| Throw it away | Press **Close pull request**. Nothing in the game changes |

## If something goes wrong

| Problem | What to do |
| --- | --- |
| A red cross on the pull request | Tell Claude: "The checks failed on the pull request. Please fix them." |
| A merged change broke something | Tell Claude what's wrong. It can undo the change with a new pull request (called a "revert") |
| Claude can't push or open a pull request | GitHub access isn't set up for this repository. Ask the owner to give Claude access |
| Claude's explanation is too technical | Say so. `CLAUDE.md` tells Claude to use plain British English |
| You're not sure a change is safe | Don't merge it. Ask Claude: "What could this break, and what wasn't tested?" |

## Things Claude should always do

These are written in `CLAUDE.md`, so Claude follows them in every session. If one is missed, point it out.

- Make a branch and a pull request for every change, one change at a time, and never change `main` directly.
- Write "Closes #N" in a pull request that does a task from the Issues tab, so the task ticks itself off when it's merged.
- Fill in every section of the pull request, including every file touched and why, in plain words.
- Add an entry to the change log, and update the README and the File guide when they're affected.
- Run the tests, and say plainly what was and wasn't tested.
- Ask before deleting files or adding anything the game would download.
- Keep the game working offline, mouse-only and readable at extra-large text, and keep old saved puzzles opening.
