# VALIDATION_LOOP.md

Every small topic must use this loop:

1. Plan the microtask.
2. Implement only that microtask.
3. Run the smallest relevant validation.
4. Save raw output to `logs/`.
5. Save summarized result to `validation/reports/`.
6. If failed:
   - diagnose
   - repair
   - re-run
   - record failure and repair
7. If passed:
   - update `PROJECT_STATUS.md`
   - update module `STATUS.md`
   - update memory
   - optionally send Telegram status
   - optionally git checkpoint
8. Move to next microtask.

## Required validation report format

```markdown
# Validation Report

Microtask:
Date:
Status: PASS / FAIL / BLOCKED

Command run:
Raw log:
Expected:
Observed:
Decision:
Next action:
```

## Blocking rule

If secrets or external credentials are missing, mark the task as:

```text
BLOCKED_EXTERNAL_CREDENTIAL_REQUIRED
```

Do not fake success.
