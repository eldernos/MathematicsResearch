#!/usr/bin/env bash
# Replay every numerical certificate in normal and optimized Python and
# compare complete outputs with the committed data. Standard library only.
# Usage: bash scripts/replay-numerics.sh OUT_DIR   (new empty directory outside this tree)
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$1"; out=$(cd "$1" && pwd)
test -z "$(ls -A "$out")" || { echo "OUT_DIR must be empty"; exit 2; }
cd "$here"
sha256sum --check --quiet SHA256SUMS
python3 --version
for mode in normal optimized; do
  opt=(); [[ $mode == optimized ]] && opt=(-O)
  mkdir -p "$out/$mode/blind"
  cp checkers/blind/{blind,audit,tests}.py "$out/$mode/blind/"
  (cd "$out/$mode/blind" && python3 -I -B "${opt[@]}" tests.py > tests.txt)
  cmp "$out/$mode/blind/tests.txt" data/blind/tests.txt
  (cd "$out/$mode/blind" && python3 -I -B "${opt[@]}" blind.py && python3 -I -B "${opt[@]}" audit.py > audit.log)
  for f in results.csv audit.log grid_ordinary_2.txt grid_ordinary_3.txt grid_squarefree_1.txt; do
    cmp "$out/$mode/blind/$f" "data/blind/$f"
  done
  python3 -I -B "${opt[@]}" checkers/Lambert-check.py > "$out/$mode/supplied.txt"
  cmp "$out/$mode/supplied.txt" data/supplied/stdout.txt
  python3 -I -B "${opt[@]}" checkers/signed_witness.py > "$out/$mode/signed.txt"
  cmp "$out/$mode/signed.txt" data/signed/stdout.txt
  python3 -I -B "${opt[@]}" checkers/compare95.py > "$out/$mode/compare.txt"
  python3 -I -B "${opt[@]}" checkers/compare95.py --csv > "$out/$mode/comparisons.csv"
  cmp "$out/$mode/comparisons.csv" data/comparisons.csv
  python3 -I -B "${opt[@]}" checkers/compare95.py --negative > "$out/$mode/negatives.txt"
  python3 -I -B "${opt[@]}" checkers/coefficients.py > "$out/$mode/coefficients.txt"
  echo "PASS $mode"
done
for f in compare.txt negatives.txt coefficients.txt; do cmp "$out/normal/$f" "$out/optimized/$f"; done
cat "$out/normal/compare.txt" "$out/normal/coefficients.txt" "$out/normal/negatives.txt"
echo "PASS numerical replay, normal and optimized outputs identical"
