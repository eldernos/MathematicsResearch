#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
work=$(mktemp -d)
python3 --version
if [ "$#" -eq 0 ]; then set -- */*.py; fi
for file in "$@"; do
  echo "INPUT $file"
  sha256sum "$file"
  echo "python3 -I -B $file"
  python3 -I -B "$file" > "$work/out" 2>"$work/err" || { tail -24 "$work/out"; cat "$work/err"; exit 1; }
  echo "exit 0"
  echo "python3 -I -B -O $file"
  python3 -I -B -O "$file" > "$work/opt" 2>"$work/err_opt" || { tail -24 "$work/opt"; cat "$work/err_opt"; exit 1; }
  echo "exit 0"
  (cd "$work"; cmp out opt; cmp err err_opt; test ! -s err; sha256sum out opt err err_opt; cat out)
  echo "PASS $file"
done
