# Docker Setup Guide — Hermes Buildout

## Overview

Docker Desktop for Windows with WSL2 backend. This document covers configuration for full resource access.

## Required Docker Desktop Settings

Open Docker Desktop → **Settings** and configure:

### General
- [x] **Start Docker Desktop when you log in** — ensures daemon is always running
- [x] **Use WSL 2 based engine** — better performance (default)
- [ ] **Expose daemon on tcp://localhost:2375 without TLS** — needed for git-bash/CLI connectivity

### Resources → Advanced
- **CPUs**: 4+ (half of available cores)
- **Memory**: 8 GB minimum (16 GB recommended)
- **Swap**: 2 GB
- **Disk image size**: 64 GB+

### Resources → File Sharing
Add these paths for volume mounts to work:
- `C:\` — required for `- /c:/c:ro` mounts in compose

### Resources → WSL Integration
- Enable integration with your WSL distro if using WSL2

### Docker Engine
The daemon.json at `%USERPROFILE%\.docker\daemon.json` has been configured with:
- TCP host for git-bash compatibility
- JSON-file logging with 10m/3-file rotation
- overlay2 storage driver
- Experimental features enabled

## Git-Bash PATH Setup

Added to `~/.bashrc`:
```bash
export PATH="$PATH:/c/Program Files/Docker/Docker/resources/bin:/c/Program Files/Docker/Docker/resources/cli-plugins"
export DOCKER_HOST="tcp://localhost:2375"
```

## Compose Services

| Service | Image | Ports | Purpose |
|---------|-------|-------|---------|
| sandbox-shell | ubuntu:22.04 | — | Interactive sandbox with C drive mount |
| validation-runner | python:3.11-slim | — | Run validation scripts with full repo access |
| redis-cache | redis:7-alpine | 6379 | Prompt/response cache |
| postgres-pgvector | pgvector/pg16 | 5432 | Vector memory storage |

## Networks

Custom bridge `hermes_lab_net` (subnet 172.28.0.0/16) with DNS 8.8.8.8 / 1.1.1.1 for internet access.

## Volume Mounts

- `sandbox_workspace/` → `/workspace` (sandbox)
- `logs/` → `/logs` (shared logging)
- `../../` (project root) → `/repo` (validation-runner)
- `C:\` → `/c` (read-only, both services)
- `redis_data` → persistent Redis append-only file
- `pgvector_data` → persistent Postgres data

## Troubleshooting

### Docker CLI not found in git-bash
Run: `export PATH="$PATH:/c/Program Files/Docker/Docker/resources/bin"`

### "Cannot connect to the Docker daemon"
Ensure Docker Desktop is running (check system tray).

### Volume mount fails
Verify the path is added in Docker Desktop → Settings → Resources → File Sharing.

### Internet not working in containers
The compose sets explicit DNS (8.8.8.8, 1.1.1.1). If behind a corporate proxy, update the `dns:` entries.
