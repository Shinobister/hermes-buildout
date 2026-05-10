# PROMPT_VALIDATE_AND_REPAIR.md

You are Claude Code inside `hermes-buildout-01`.

Your job is validation and repair only.

## Required first actions

Read:

1. `VALIDATION_LOOP.md`
2. `PROJECT_STATUS.md`
3. `MASTER_MICROTASKS.md`
4. all available validation scripts
5. latest validation reports

## Instructions

1. Run available validation scripts.
2. Save raw outputs to `logs/`.
3. Summarize results in `validation/reports/REPAIR_REPORT.md`.
4. Identify failures.
5. Fix the smallest failing unit.
6. Re-run validation.
7. Update `PROJECT_STATUS.md`.
8. Update relevant module `STATUS.md`.
9. Update memory/failure logs.
10. Do not add new features during repair.

## Important

No feature creep.
No broad rewrites unless required.
No success claims without validation evidence.
