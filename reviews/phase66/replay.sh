#!/usr/bin/env bash
# Run in standalone scratch directory on Hail after copying supplied files there.
set -euo pipefail
cd "$HOME/p66review"
export PATH="$HOME/.elan/bin:$PATH"
export ELAN_TOOLCHAIN="$(cat "$HOME/phase38-full-gate/lean-toolchain")"
export LEAN_PATH="$PWD:$(cat paths)"
for unit in "$@"; do
  echo "leanchecker $unit"
  leanchecker "$unit" 2>&1
  echo "PASS $unit"
done
