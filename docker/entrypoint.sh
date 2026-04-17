#!/usr/bin/env bash
set -euo pipefail

cd /workspace
uv sync --all-extras --frozen

exec "$@"