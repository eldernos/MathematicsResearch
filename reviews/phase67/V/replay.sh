#!/usr/bin/env bash
# Run from any location. Pass the matching built Phase 65 checkout as the first argument.
set -euo pipefail
base=$(cd "${1:?expected path to built input checkout}" && pwd)
source_root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
cd "$base"
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
echo "Input, toolchain, mathlib"
git rev-parse HEAD 'HEAD^{tree}'
git -C .lake/packages/mathlib rev-parse HEAD
lean --version
python3 --version
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
test "$(cat lean-toolchain)" = leanprover/lean4:v4.36.0
export LEAN_PATH="$work:$(lake env printenv LEAN_PATH)"
cd "$work"
for file in "$source_root"/*/*.lean; do
  unit=$(basename "$file" .lean)
  echo "Lean ${file#"$source_root"/}"
  cp "$file" "$unit.lean"
  sha256sum "$unit.lean"
  if grep -nE '^[[:space:]]*(axiom |unsafe |sorry\b|admit\b)|\b(native_decide|implemented_by|sorryAx)\b' "$unit.lean"; then exit 1; fi
  lean --deps "$unit.lean" > "$unit.deps"
  while read -r path; do
    test -f "$path"
    if [[ $path == */NormalityChecker/* ]]; then
      test "$(realpath "$path")" = "$(realpath "$base/.lake/build/lib/lean/NormalityChecker/${path#*/NormalityChecker/}")"
    fi
    echo "  resolved ${path##*/lib/lean/}"
  done < "$unit.deps"
  echo "lean -o $unit.olean $unit.lean"
  lean -o "$unit.olean" "$unit.lean" 2>&1 | tee "$unit.log"
  if grep -E 'sorryAx|declaration uses .sorry.|error:' "$unit.log"; then exit 1; fi
  echo "lean exit 0"
  echo "leanchecker $unit"
  leanchecker "$unit"
  echo "leanchecker exit 0"
done
echo "PASS standalone Lean"
cd "$source_root"
for file in */*.py; do
  args=()
  if [[ "$file" == E/e_checks.py ]]; then args=(full); fi
  if [[ "$file" == R4/r4_arith.py ]]; then args=(400 150 1500 1500); fi
  echo "python3 -I -B $file${args[*]:+ ${args[*]}}"
  sha256sum "$file"
  python3 -I -B "$file" "${args[@]}" > "$work/plain" 2> "$work/err" || { cat "$work/err" "$work/plain"; exit 1; }
  echo "exit 0"
  echo "python3 -I -B -O $file${args[*]:+ ${args[*]}}"
  python3 -I -B -O "$file" "${args[@]}" > "$work/opt" 2> "$work/opterr" || { cat "$work/opterr" "$work/opt"; exit 1; }
  echo "exit 0"
  (cd "$work"; cmp plain opt; cmp err opterr; test ! -s err; sha256sum plain opt err opterr; cat plain)
  echo "PASS $file"
done
echo "PASS standalone checks"
