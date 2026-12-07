# START_HERE.md

This file repeats the agent-first process in `AGENTS.md` as plain steps, for an agent that does not load repository skills automatically. If your agent already read `AGENTS.md` and `.agents/skills/`, you do not need this file separately, it covers the same ground.

If git, GitHub CLI, Python, or superpowers are not on this machine yet, see `SETUP.md` first, then come back here.

## Step 1: read the pack

Read, in this order:
1. `AGENTS.md`
2. Every file in `docs/`
3. `starter/` (the files you will create in the team's repo)
4. `toolbox/README.md`

## Step 2: summarize to the team

Tell the team, in plain language:
- The challenge: build a program that can be profitable on US stocks, tested honestly.
- The fair-play rules: free data, forecasting not describing, an honest backtest, documented strategy rules, roles for every member, pull requests only.
- The two rubrics and their weights.
- The checkpoints and dates, from 3 December to 12 December 2026.

## Step 3: onboarding questions, one at a time

Ask these questions one at a time. Wait for an answer before moving to the next one. Save each answer to the team file (`TEAM.md` at the root of the team's repository; if it is not there yet, copy it from `starter/TEAM.md` in this pack first) as you go.

1. Do you already have your team's repository link? If yes, check that it opens, that it is public, and that every member has access. If no, help them create it with `gh repo create`.
2. What is your team called, and what is your project called? (See `docs/naming.md`. The project name can change later as long as it fits what you build; `docs/naming.md` has a rename checklist.)
3. Who are the members, and who takes which role? (Roles: frontend, backend, data pipeline, backtesting and analytics, video and presentation, PR reviewer and QA. See `docs/roles.md`. Roles can be shared or doubled to fit your team size.)
4. What is your idea? Brainstorm here, hackathon style, with a few bold options. `docs/idea-sparks.md` is inspiration only, not a menu to copy.
5. What does your program call, and what counts as a win for you? (A buy or sell signal, a price target, a ranking, a portfolio choice, your call.)
6. Which stocks will you track, and which data source will you use? (See `docs/data.md`. The recommended sources are recommendations, not requirements.)

## Step 4: set up the team's repository, one step at a time

Do this inside the team's own repository. Never push to, or open a pull request in, any repository other than the team's own.

Tick the matching box in `TEAM.md`'s "Onboarding status" list as soon as each step below is done, before you start the next one, not only at the very end.

1. Copy the contents of `starter/` (`TEAM.md`, `STRATEGY.md`, `ROLES.md`, `RESULTS.md`) to the ROOT of the team's repository, not into a `starter/` subfolder. These four files live at the repository root from now on, everywhere else in this pack that is the one place they mean. Then fill them in from what you learned in onboarding: put the team and member/role answers into `TEAM.md` and `ROLES.md`, and start `STRATEGY.md` with the chosen idea. `RESULTS.md` is filled in later, after the honest test runs.
2. Copy `docs/` into the team's repo too, so the skills, templates, and README all still resolve from inside the team's own repository.
3. Copy `.agents/skills/` into the team's repo so the three skills keep working there.
4. Copy `.github/` (pull request template, issue templates, CI workflow) into the team's repo.
5. If the team's repo is empty, make the first commit on `main` yourself: a README with the project name and the "educational project, not financial advice" disclaimer visible in it. Only then set up branch protection on `main` through `gh`, following `docs/workflow.md`. With the lock on, the person who opened a pull request cannot approve their own, a second member has to.
6. Everything after that first commit goes in through a pull request from a branch, never a direct push.
7. Set up a task board using GitHub Issues and Projects. Commands are in `docs/workflow.md` under Task board.
8. Open the team's first pull request, following the branch naming and commit conventions in `docs/workflow.md`.
9. If the team wants it, copy `toolbox/` and the root `pyproject.toml` (the lint config) into their repo. Tell them plainly: everything in the toolbox is optional, and the sample strategy must be replaced before submission, not submitted unchanged.

## Step 5: ongoing status checks

Any team member can ask their agent "where are we". The agent should read the team file, name the current checkpoint from `docs/checkpoints.md`, and give the next step.

## Step 6: before submission

Run the submission check against `docs/rubric-repo.md`, `docs/rubric-video.md`, and `docs/submission-checklist.md`. List anything missing in plain language before the team submits.
