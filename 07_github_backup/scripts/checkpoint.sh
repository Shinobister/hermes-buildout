#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
python 07_github_backup/scripts/secret_scan.py
git status >/dev/null 2>&1 || git init
git add .
git commit -m "checkpoint: hermes buildout $(date -Iseconds)" || echo "Nothing to commit"
