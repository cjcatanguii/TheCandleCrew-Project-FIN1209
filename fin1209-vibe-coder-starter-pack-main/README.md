# FIN1209 vibe coder starter pack

A starter pack for FIN1209 final project teams who are building their project with an AI coding agent (for example Codex CLI).

It gives your team:
- A fixed challenge and fair-play rules, so every team is tested the same honest way.
- Entry points for an AI agent to read first: `AGENTS.md` and `START_HERE.md`.
- Docs for naming your project, your strategy, your backtest, your data, your roles, and your workflow.
- Both grading rubrics, so you know exactly what is scored.
- Ready-to-copy GitHub files: pull request template, issue templates, and a CI workflow.
- Starter files: the few files every team repo needs, copied to the root of the team repo.
- An optional toolbox: a data loader, a backtest script, a sample strategy, and a Streamlit app template. All optional. Use them, replace them, or ignore them.

This is not a finished app. It is scaffolding and rules. The build is yours.

## Disclaimer

This is an educational project. Nothing produced by this pack, or by any project built from it, is financial advice.

## Start here

Before anything else, get these six things on your machine. One line each on what it is for:

- **git** - tracks every change your team makes, so nothing is lost and everyone can review before it ships.
- **GitHub CLI (`gh`)** - lets your coding agent open pull requests and set up branch protection from the terminal, instead of you clicking through the GitHub website.
- **A Codex account** - signs you in to Codex CLI, the agent that will do this setup and the rest of the build. Codex accepts two sign-in methods: signing in with your ChatGPT account, or signing in with an API key. Source: OpenAI's own Codex authentication page, https://learn.chatgpt.com/docs/auth.
- **Python** - runs the toolbox and any strategy code your team writes; the toolbox needs Python 3.9 or newer.
- **Superpowers** - a skills package for your coding agent, at https://github.com/obra/superpowers, that makes it ask what you are building, plan before it codes, and work in small reviewable steps.
- **Codex status line** - a one-line footer in Codex, from https://github.com/benjiesotelo-sudo/codex-status-line, that shows your folder, branch, model, and usage limits; Codex adds it as the last setup step.

Then install Codex and let it do the rest:

1. Open a terminal. On macOS, that is the Terminal app (search for "Terminal" in Spotlight). On Windows, that is PowerShell (search for "PowerShell" in the Start menu). Make or pick a folder for your project, and in the terminal move into it, for example `cd Desktop/my-project`.
2. Install Codex CLI, from OpenAI's own install page, https://developers.openai.com/codex/cli:
   - macOS or Linux: `curl -fsSL https://chatgpt.com/codex/install.sh | sh`
   - Windows, in a new PowerShell window: `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`
3. From inside that same project folder, start Codex in yolo mode right away: `codex --yolo` (the flag's full name is `--dangerously-bypass-approvals-and-sandbox`). The first time you run it, Codex opens a browser window and asks you to sign in, with either your ChatGPT account or an API key; sign in there, and Codex continues straight into yolo mode once you are done. Yolo mode lets Codex run commands and edit files without stopping to ask you first, which is exactly why you only run it inside a project folder you are fine letting it change, never from your home folder or anywhere with files you have not backed up.
4. Paste this one line into Codex:
   ```
   Read https://github.com/benjiesotelo-sudo/fin1209-vibe-coder-starter-pack/blob/main/SETUP.md and follow it to set up my machine for the FIN1209 starter pack.
   ```
5. Codex checks what is already installed, installs what is missing, asks you to sign in wherever a sign in is needed, and then continues on to the onboarding steps below on its own. For one step, installing Superpowers, Codex will stop and ask you to type a command yourself, since that step only works when you type it; it will tell you exactly what to type and wait for you to confirm before moving on.

## The challenge, in one line

Build a program that can be profitable on US stocks, using free data, and prove it with an honest test.

Read the full challenge in `docs/challenge.md` and the fair-play rules in `docs/fair-play-rules.md` before you start.

## How your team starts

1. Clone this pack somewhere on your machine, outside your team repo: `git clone https://github.com/benjiesotelo-sudo/fin1209-vibe-coder-starter-pack`
2. Point your AI coding agent at this pack and give it the copy-paste prompt below.
3. Let the agent read `AGENTS.md`, summarize the pack to your team, and ask the onboarding questions one at a time.
4. The agent saves your answers to one team file, then sets up your team's repo one step at a time: folders, branch protection, your task board, and your first pull request.
5. From there, build. Ask your agent "where are we" any time you want a status check. Run the submission check before you submit.

## Copy-paste prompt for your AI agent

Give your agent this prompt after cloning the pack:

```
I am starting my FIN1209 final project with my team.
Clone https://github.com/benjiesotelo-sudo/fin1209-vibe-coder-starter-pack to a folder outside my team repo, if it is not already cloned.
Read the whole fin1209-vibe-coder-starter-pack repo: AGENTS.md first, then every file in docs/.
Summarize the pack to me and my team in plain language: the challenge, the fair-play rules, the two rubrics, and the checkpoints.
Then run the onboarding process one question at a time, waiting for my answer before asking the next question.
Save our answers to the team file as you go.
Once onboarding is done, set up our team's own repository one step at a time: the starter files, branch protection on main, our task board, and our first pull request.
Our team repository is: <paste your repo link here>
```

## What this pack does not do for you

- It does not pick your strategy, your data source, or your app design. Those are yours.
- It does not write your prediction logic. The sample strategy in the toolbox is a placeholder, not a submission.
- It does not touch your team repository remotely. Your agent applies the pack locally, inside your own repo, on your own machine.

## Where things live

| What | Where |
|---|---|
| Agent entry points | `AGENTS.md`, `START_HERE.md` |
| Machine setup for a new student (git, GitHub CLI, Python, superpowers, status line) | `SETUP.md` |
| The challenge and rules | `docs/challenge.md`, `docs/fair-play-rules.md` |
| Checkpoints with dates | `docs/checkpoints.md` |
| Project naming | `docs/naming.md` |
| Strategy template | `docs/strategy.md` |
| Backtest rules | `docs/backtesting.md` |
| Data sources | `docs/data.md` |
| Roles | `docs/roles.md` |
| Git workflow, PRs, branch protection | `docs/workflow.md` |
| Video guide | `docs/video-guide.md` |
| Idea sparks (inspiration only) | `docs/idea-sparks.md` |
| Repository rubric | `docs/rubric-repo.md` |
| Video rubric | `docs/rubric-video.md` |
| Submission checklist | `docs/submission-checklist.md` |
| Starter files (go to your repo's root, not a subfolder) | `starter/` |
| Optional toolbox | `toolbox/` (see `toolbox/README.md`) |
| Onboarding, status, and submission-check skills | `.agents/skills/` |

## Grading context

This project is the second of two exams, which together are 50% of the course grade. This project is 25% of the course grade. The repository and the video are each half of the project grade. There are no award categories. The rubrics in `docs/rubric-repo.md` and `docs/rubric-video.md` are what gets scored.

## Sample video

Watch this video as a quality reference before you record your own: https://fb.watch/Lg0yVsFvIm/

What stood out in it: clear explanation. Your video must end differently from the sample: with a short live demo, then your numbers. See `docs/video-guide.md`.

## Dates

Due 12 December 2026: your team repository and your 5-minute video. See `docs/checkpoints.md` for the full schedule from 3 December to 12 December.
