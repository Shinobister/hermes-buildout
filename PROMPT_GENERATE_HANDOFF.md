# PROMPT_GENERATE_HANDOFF.md

You are Claude Code inside `hermes-buildout-01`.

Generate a final operator handoff after validating the project.

## Required first actions

Read:

1. `PROJECT_STATUS.md`
2. `MASTER_MICROTASKS.md`
3. all module `STATUS.md` files
4. all files in `validation/reports/`
5. all final reports under `reports/`

## Generate these files

Create or update:

```text
HANDOFF.md
reports/final/FINAL_BUILDOUT_REPORT.md
reports/final/WHAT_WORKS.md
reports/final/WHAT_IS_BLOCKED.md
reports/final/NEXT_STEPS.md
reports/final/OPERATOR_COMMANDS.md
reports/final/VALIDATION_SUMMARY.md
```

## Handoff must include

- what was built
- what actually works
- what was tested
- what failed
- what is blocked by credentials or environment
- what commands the operator should run
- how to restart services
- how to check health
- how to send Telegram test
- how to run memory test
- how to run cache test
- how to run router dry-run
- how to run Docker validation
- how to checkpoint to GitHub
- how to recover from failure
- what not to touch yet

Do not claim full completion unless all validations pass or blocked items are clearly labeled.
