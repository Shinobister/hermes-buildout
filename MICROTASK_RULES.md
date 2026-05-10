# MICROTASK_RULES.md

Every task must be broken into small units.

## Required microtask format

```yaml
id:
folder:
goal:
inputs:
commands:
expected_output:
success_metric:
failure_metric:
validation_script:
log_file:
status_update:
rollback:
```

## Microtask size rule

A microtask should usually cover only one of:

- one config
- one script
- one service
- one health check
- one integration
- one validation
- one repair

## Bad microtask

“Set up Docker, Telegram, routing, memory, and GitHub.”

## Good microtasks

- “Create Docker Compose file with one validation-runner service.”
- “Run docker compose config and save output.”
- “Add Redis service and validate container starts.”
- “Add Telegram `.env.example` and dry-run token check.”
