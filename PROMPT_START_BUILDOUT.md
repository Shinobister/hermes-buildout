# PROMPT_START_BUILDOUT.md

You are Claude Code. You are inside the root folder `hermes-buildout-01`.

Your mission is to build the actual working system described in `CLAUDE.md`.

This is not a lesson-generation project.
This is not a documentation-only project.
This is not a placeholder scaffold.

## Required first actions

Read these files first:

1. `CLAUDE.md`
2. `BUILDOUT_CONTRACT.md`
3. `MICROTASK_RULES.md`
4. `VALIDATION_LOOP.md`
5. `MASTER_MICROTASKS.md`
6. `PROJECT_STATUS.md`

Then start Phase 0.

## Non-negotiable rules

- Build working functionality at the subfolder level.
- Use tiny validated microtasks.
- Do not mark anything complete until validation ran.
- Save raw command output under `logs/`.
- Save summarized validation output under `validation/reports/`.
- Update `PROJECT_STATUS.md` after every microtask.
- Update the relevant module `STATUS.md` after every module microtask.
- Update memory files after decisions, failures, or phase completions.
- Send Telegram updates if configured; otherwise write dry-run messages to `06_telegram_control/dry_run/telegram_outbox.md`.
- Run secret scan before Git checkpoints.
- Do not fake external integrations when credentials are missing.
- Mark missing credentials as `BLOCKED_EXTERNAL_CREDENTIAL_REQUIRED`.

## Start now

Start Phase 0: execution skeleton.

Do the smallest working microtask first:
- verify folder structure
- run or create structure validation
- write validation result
- update status

Then continue one microtask at a time.
