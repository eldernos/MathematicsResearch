#!/usr/bin/env bash
set -euo pipefail
cd "$HOME/p66review"
python3 --version
for input in "$@"; do
  echo "python3 -I -B $input and python3 -I -B -O $input"
  out="${input%.py}"
  python3 -I -B "$input" > "$out.txt" 2> "$out.err"
  python3 -I -B -O "$input" > "$out.opt" 2> "$out.opt.err"
  cmp "$out.txt" "$out.opt"
  cmp "$out.err" "$out.opt.err"
  test ! -s "$out.err"
  sha256sum "$input" "$out.txt" "$out.err"
  echo "PASS"
done
