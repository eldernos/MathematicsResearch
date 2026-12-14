#!/usr/bin/env bash
# Standalone review only. No repository file is a build output.
set -euo pipefail
cd "$HOME/p66review"
test "$(git -C "$HOME/phase38-full-gate" rev-parse 'HEAD^{tree}')" = 6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd
cp D-Markov.lean Markov.lean
units=(R1 AllBases Density Limit TwoLags Markov)
for name in "${units[@]}"; do
  if grep -nE '^[[:space:]]*(axiom |unsafe |sorry\b|admit\b)|\b(native_decide|implemented_by|sorryAx)\b' "$name.lean"; then exit 1; fi
done
bash compile.sh "${units[@]}"
bash replay.sh "${units[@]}"
bash verify-python.sh check.py D-certificate.py
echo 'PASS standalone review'
