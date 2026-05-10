# START HERE — Hermes Buildout 01 Final Validated Package

This is the final buildout package for Claude Code.

This package is for the **rubber-meets-the-road implementation project**, not the education-only project.

## What you do first

1. Unzip this package.
2. Open the folder `hermes-buildout-01/` in Claude Code.
3. In Claude Code, paste the entire contents of:

```text
PROMPT_START_BUILDOUT.md
```

4. Let Claude Code work one phase at a time.
5. When Claude Code stops or loses context, paste:

```text
PROMPT_CONTINUE_NEXT_MICROTASK.md
```

6. If Claude Code says something is complete but you want verification, paste:

```text
PROMPT_VALIDATE_AND_REPAIR.md
```

7. When the build reaches the end, paste:

```text
PROMPT_GENERATE_HANDOFF.md
```

## Do not run every markdown file

Only paste these into Claude Code manually:

- `PROMPT_START_BUILDOUT.md`
- `PROMPT_CONTINUE_NEXT_MICROTASK.md`
- `PROMPT_VALIDATE_AND_REPAIR.md`
- `PROMPT_GENERATE_HANDOFF.md`

Claude Code should read the rest of the project files itself.

## What this package includes

- Full `CLAUDE.md` execution contract
- Buildout contract
- Microtask rules
- Validation loop
- Handoff prompt
- Runtime CLI skeleton
- Docker Compose foundation
- SQLite memory skeleton
- Cache skeleton
- Router skeleton
- Telegram dry-run/live notification skeleton
- GitHub checkpoint/secret-scan skeleton
- MCP Playwright and Gmail module scaffolds
- AGX/Ollama bridge module
- Security/recovery module
- Validation scripts
- Final manifest and self-validation report

## Important

This package has been validated for:
- ZIP readability
- required root files
- required module folders
- required prompt files
- required referenced files
- no broken references to key markdown files
- required scripts/config files present
