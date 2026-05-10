# BUILDOUT_CONTRACT.md

This is a working-system buildout project.

## Forbidden behavior

Claude Code must not:

- stop after generating markdown
- create TODO-only implementations
- create fake scripts that always print success
- mark completion without running validation
- install unsafe host-level tools without explicit approval
- mount the full host filesystem
- expose secrets
- commit secrets
- skip logs
- skip status updates
- claim “ready” based on file existence alone

## Required behavior

Claude Code must:

- work in microtasks
- build one small component at a time
- validate each component
- write test output to disk
- maintain machine-readable and human-readable status
- update memory files
- send Telegram update when available
- write Telegram dry-run messages when unavailable
- checkpoint with Git when safe
- repair failures before advancing

## Definition of done for one component

A component is done only when:

- implementation exists
- validation exists
- validation ran
- report was written
- logs were written
- `PROJECT_STATUS.md` was updated
- module `STATUS.md` was updated
- failure modes were documented
- rollback notes exist
