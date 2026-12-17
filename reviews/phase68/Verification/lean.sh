#!/usr/bin/env bash
set -euo pipefail
base=$(cd "${1:?pass the built project root at the frozen revision}" && pwd)
shift
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
cd "$base"
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
git rev-parse HEAD HEAD^{tree}
git -C .lake/packages/mathlib rev-parse HEAD
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
test "$ELAN_TOOLCHAIN" = leanprover/lean4:v4.36.0
lean --version
export LEAN_PATH="$work:$(lake env printenv LEAN_PATH)"
cd "$work"
if [ "$#" -eq 0 ]; then
  set -- B/Sign.lean B/Support.lean C/Ramification.lean C/Golden.lean
  set -- "$@" C/Changes.lean Verification/Audit68.lean
fi
for path in "$@"; do
  src="$root/${path#"$root"/}"
  unit=$(basename "$src" .lean)
  echo "Input ${src#"$root"/}"
  cp "$src" "$unit.lean"
  sha256sum "$unit.lean"
  if grep -nE '^[[:space:]]*(axiom |unsafe |sorry\b|admit\b)|\b(native_decide|implemented_by|sorryAx)\b' "$unit.lean"; then exit 1; fi
  lean --deps "$unit.lean" > "$unit.deps"
  while read -r path; do
    test -f "$path"
    if [[ $path == */NormalityChecker/* ]]; then
      test "$(realpath "$path")" = "$(realpath "$base/.lake/build/lib/lean/NormalityChecker/${path#*/NormalityChecker/}")"
    fi
    if [[ "$path" == "$work/"* ]]; then
      echo "resolved local $(basename "$path")"
    else
      echo "resolved ${path##*/lib/lean/}"
    fi
  done < "$unit.deps"
  echo "lean -o $unit.olean $unit.lean"
  lean -o "$unit.olean" "$unit.lean" 2>&1 | tee "$unit.log"
  if grep -E 'sorryAx|declaration uses .sorry.|error:' "$unit.log"; then exit 1; fi
  echo "lean exit 0"
  echo "leanchecker $unit"
  leanchecker "$unit"
  echo "leanchecker exit 0"
done
echo "PASS"
