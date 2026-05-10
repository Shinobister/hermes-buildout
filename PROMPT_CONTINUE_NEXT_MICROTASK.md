# PROMPT_CONTINUE_NEXT_MICROTASK.md

You are Claude Code inside `hermes-buildout-01`.

Continue the buildout from the next incomplete microtask.

## Required first actions

Read:

1. `PROJECT_STATUS.md`
2. `MASTER_MICROTASKS.md`
3. latest reports in `validation/reports/`
4. latest logs in `logs/`
5. the current module `STATUS.md`

## Instructions

- Continue only the next smallest incomplete microtask.
- Do not jump phases unless all prior validations passed or are explicitly blocked.
- Build real functionality.
- Run validation.
- Save logs.
- Update status.
- Update memory.
- Telegram notify if configured; otherwise dry-run outbox.
- Git checkpoint if safe.

Do not create broad placeholder documentation instead of implementation.
