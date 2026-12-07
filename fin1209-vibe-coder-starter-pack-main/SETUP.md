# SETUP.md

This page is written as instructions for Codex CLI (or another terminal coding agent) to carry out on a student's own machine, before the FIN1209 onboarding in `START_HERE.md` begins. A student reached this page by pasting its link into Codex, as `README.md` describes.

If you are the agent reading this: work through the five sections below in order. For each tool, check whether it is already present before installing anything, use only the commands given here (each one is copied from that tool's own official page, linked next to it), and print the version you found or installed so the student can see it worked.

This page gives macOS and Windows commands only, since that is what this course assumes students are on. If you find yourself running on Linux instead, use that distribution's own package manager for git, GitHub CLI, and Python, and say plainly to the student that this page did not cover your exact case.

Sign-ins are never yours to do. For GitHub, stop, tell the student the exact command to type and what they should expect to see (a browser window), and wait for them to confirm it worked. Never ask for, type, store, or repeat a password, token, or code.

## 0. Codex itself

The student already installed Codex and signed in before reaching this page, since that is how they got here, so nothing below should ask you, the agent, to sign in to Codex itself. If something unexpected does ask you to, stop and tell the student to run `codex login` themselves in their own terminal, then wait for them to confirm before continuing.

## 1. git

What it does: tracks every change so the team can review before anything ships.

Check: run `git --version`.

Install if missing:
- macOS: run `xcode-select --install`, which opens Apple's installer for the Command Line Tools and includes git. If Homebrew is already on the machine, `brew install git` also works. Source: git-scm.com's own macOS download page, https://git-scm.com/downloads/mac.
- Windows: download and run the installer linked from https://git-scm.com/downloads/win, or in a PowerShell window run `winget install --id Git.Git -e --source winget`. git-scm.com's own page notes that the winget package is not maintained by the Git for Windows project and can lag behind the latest release, so the downloaded installer from the same page is the official build. Source: https://git-scm.com/downloads/win.

Confirm: run `git --version` again and show the output.

## 2. GitHub CLI (gh)

What it does: lets the agent open pull requests, manage issues, and set branch protection from the terminal, instead of the student clicking through the GitHub website.

Check: run `gh --version`.

Install if missing:
- macOS: `brew install gh`. Homebrew is GitHub CLI's own recommended method. Source: https://github.com/cli/cli/blob/trunk/docs/install_macos.md.
- Windows, in PowerShell: `winget install --id GitHub.cli --source winget`. Source: https://github.com/cli/cli/blob/trunk/docs/install_windows.md. The same page notes that Windows Terminal needs a new window, not just a new tab, for the change to take effect.

Confirm: run `gh --version` again and show the output.

Sign in (the student does this, not you): stop and tell the student to run `gh auth login` themselves, choose GitHub.com, choose to log in with a web browser, and complete the sign-in there. Wait for them to say it is done before continuing.

## 3. Python

What it does: runs the toolbox and any strategy code the team writes. The toolbox needs Python 3.9 or newer (see `toolbox/setup_check.py`).

Check: macOS, run `python3 --version`. Windows, run `py --version`.

Install if missing:
- macOS: download and run the official installer from https://www.python.org/downloads/macos/, or if Homebrew is already on the machine, `brew install python3`. Source: https://www.python.org/downloads/macos/.
- Windows: download and run the official installer from https://www.python.org/downloads/windows/, or in PowerShell run `winget install --id Python.Python.3.13 -e`, which installs the current Python 3.13 release. Source: https://www.python.org/downloads/windows/.

Confirm: run `python3 --version` (or `py --version` on Windows) again and show the output.

## 4. Superpowers

What it does: a skills package for coding agents, at https://github.com/obra/superpowers, that makes the agent ask what the team is building, plan before it codes, and work in small reviewable steps.

Before installing anything, confirm you are looking at https://github.com/obra/superpowers and not a similarly named project.

Install for Codex CLI using that repository's own documented steps for Codex, from its README under "Codex CLI". `/plugins` is a Codex screen command: only the student at the keyboard can type it, you cannot run it as a tool call. Stop and tell the student exactly what to type:
1. Type `/plugins`.
2. Search for `superpowers`.
3. Choose "Install Plugin" and follow the prompts.

Wait for the student to say it is done, then continue. This is Superpowers' own official Codex plugin marketplace route. Do not substitute a manual clone or any other method. If this fails, say so plainly to the student, show them the error, and point them at https://github.com/obra/superpowers instead of inventing a workaround.

## 5. Codex status line

What it does: a one-line footer in Codex that shows the folder, branch, model, context used, tokens used, and usage limits remaining. This is the last step of this page: install it for every student.

Install it exactly as its own README says, from https://github.com/benjiesotelo-sudo/codex-status-line:
1. Find the Codex config file (normally `~/.codex/config.toml`, or `$CODEX_HOME/config.toml` if that variable is set).
2. Make a dated backup copy of it next to the original, for example `config.toml.bak.2026-12-07`.
3. Add or update a `[tui]` section so it contains exactly these two keys, leaving every other key in the file as it is:
   ```toml
   status_line = ["current-dir", "git-branch", "model-with-reasoning", "context-used", "used-tokens", "five-hour-limit", "weekly-limit"]
   status_line_use_colors = true
   ```
4. Show the student the diff before saving it, and tell them to restart Codex for it to take effect.

That repository's own instructions, including a Windows config path its authors have not tested themselves, are at https://github.com/benjiesotelo-sudo/codex-status-line.

## What has not been tested

Every command on this page is copied from the linked tool's own official documentation, not run by the people who wrote this page. In particular:
- No Windows command on this page has been run end to end on a Windows machine.
- The `--id Python.Python.3.13` and `--id Git.Git` winget package names come from each project's own docs but are maintained by third parties (the Windows Package Manager community repository), not by git-scm.com or python.org directly; if a winget command fails or installs something unexpected, use the linked installer download instead.

If a command on this page fails, stop, show the student the exact error, and point them at the linked official page rather than guessing a fix.

## Checklist to report back

When every section above is done, print this checklist with what you found or did for each line. Every line is required.
- [ ] git: version confirmed or installed
- [ ] GitHub CLI: version confirmed or installed
- [ ] GitHub sign-in: student confirmed signed in
- [ ] Python: version confirmed or installed (3.9 or newer)
- [ ] Superpowers: installed through Codex's own `/plugins` route, or a plain explanation of what failed
- [ ] Codex status line: added

## Hand off

Once the checklist above is done, continue with `START_HERE.md` in this same repository: clone the pack if it is not already cloned, read it, and begin the onboarding questions one at a time.
