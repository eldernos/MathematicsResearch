#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$HOME/phase38-full-gate"
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
git rev-parse HEAD 'HEAD^{tree}'
lake env printenv LEAN_PATH > "$HOME/p66review/paths"
cd "$HOME/p66review"
export LEAN_PATH="$PWD:$(cat paths)"
lean --version
for unit in "$@"; do
  sha256sum "$unit.lean"
  lean -o "$unit.olean" "$unit.lean" 2>&1 | tee "$unit.log"
done
