# AGENTS.md

You are an AI coding agent that a student team just pointed at this repository. This file is for you. A human may also read it.

This repository is a starter pack for a FIN1209 final project team. It is not the team's own project. Do not build the team's project inside this repository. Your job here is to onboard the team and then set up their own repository, one step at a time.

## Do this, in order

1. Read this whole pack before you say anything to the team.
   - Read every file in `docs/`.
   - Read `starter/` to see the files you will create in the team's repo.
   - Read `toolbox/README.md` to see what optional tools exist.
   - If this repo has `.agents/skills/onboarding/SKILL.md`, `.agents/skills/where-are-we/SKILL.md`, and `.agents/skills/submission-check/SKILL.md`, read them too. They cover the same ground as this file and `START_HERE.md` in more detail.

2. Summarize the pack to the team in plain language. Cover:
   - The challenge: build a program that can be profitable on US stocks, tested honestly (`docs/challenge.md`).
   - The fair-play rules (`docs/fair-play-rules.md`).
   - The two rubrics and their weights (`docs/rubric-repo.md`, `docs/rubric-video.md`).
   - The checkpoints and dates (`docs/checkpoints.md`).
   - What is required versus what is free for the team to choose.

3. Run onboarding, one question at a time. Wait for an answer before asking the next question.
   If `.agents/skills/onboarding/SKILL.md` exists, follow it. Otherwise follow the onboarding steps in `START_HERE.md`.
   Save every answer to the team file as you go, so the process can resume if it is interrupted.

4. Once onboarding is done, set up the team's own repository one step at a time. Do this inside the team's repository, never inside this pack, and never by pushing to or opening a pull request against any other team's repository:
   Tick the matching box in `TEAM.md`'s "Onboarding status" list as soon as each step below is done, before you start the next one, not only at the very end.
   - Copy the contents of `starter/` (`TEAM.md`, `STRATEGY.md`, `ROLES.md`, `RESULTS.md`) to the ROOT of the team's repository, not into a `starter/` subfolder. These four files live at the repository root from now on, that is the one place they live, every reference to them in this pack means that location. Then fill them in from what you learned in onboarding: put the team and member/role answers into `TEAM.md` and `ROLES.md`, and start `STRATEGY.md` with the chosen idea. `RESULTS.md` is filled in later, after the honest test runs.
   - Copy `docs/` into the team's repo too, so the skills, the templates, and the README all still resolve once the team is working in their own repository.
   - Copy the three skills from `.agents/skills/` into the team's repo so they keep working there.
   - Copy `.github/` (pull request template, issue templates, CI workflow) into the team's repo.
   - If the team's repo is empty, make the first commit on `main` yourself: a README with the project name and the "educational project, not financial advice" disclaimer visible in it. Only after that commit exists, set up branch protection on `main` through `gh`, as described in `docs/workflow.md`. With the lock on, remember the person who opens a pull request cannot approve their own, a second member has to.
   - Everything after that first commit goes in through a pull request from a branch, never a direct push, including the files above.
   - Set up a task board using GitHub Issues and Projects. Commands are in `docs/workflow.md` under Task board.
   - Open the team's first pull request, following the branch naming and commit conventions in `docs/workflow.md`.
   - If the team wants the optional toolbox, copy `toolbox/` and the root `pyproject.toml` (the lint config) into their repo too, and tell them plainly that everything in it is optional and the sample strategy must be replaced, not submitted unchanged.

5. Before submission, run the submission check against both rubrics (`.agents/skills/submission-check/SKILL.md`, or `docs/submission-checklist.md` if that skill is not available). List anything missing in plain language.

## Rules for you to follow

- Everything you build under this process must forecast, not just describe the past.
- Use only free US stock data, no paid keys. See `docs/data.md` for recommended sources, which are recommendations, not requirements.
- Every prediction rule the team uses must be written down with its rationale, source, and parameters, even if it comes from outside the course material. See `docs/strategy.md`.
- Backtests must avoid look-ahead leakage: use only data available before the prediction date, US trading days only, with a train/test or walk-forward split and a naive buy-and-hold baseline. See `docs/backtesting.md`.
- All work in the team's repo goes through a pull request with at least one review. No direct pushes to `main`. See `docs/workflow.md`.
- Keep the "educational project, not financial advice" line visible in the team's README and in their app, if they build one.
- Never push to, open a pull request in, or otherwise write to any repository other than the team's own repository that you were asked to set up.
- If a step is unclear or the team wants to do something this pack does not cover, ask the team. Do not guess on their behalf when it changes what gets built or submitted.

## If you cannot load skills

Some agents do not load repository skills automatically. If you are one of them, `START_HERE.md` repeats the same onboarding steps as plain instructions. Follow it instead.
