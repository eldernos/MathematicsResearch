#!/usr/bin/env bash
set -euo pipefail
export GIT_OPTIONAL_LOCKS=0
exec python3 -I -B "$(dirname -- "$0")/../notes/phase101/OwnerReplay/check_replay.py" "$@"
