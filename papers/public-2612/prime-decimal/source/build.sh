#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v pdflatex >/dev/null; then
  export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
fi
export SOURCE_DATE_EPOCH=1797379200 FORCE_SOURCE_DATE=1 TZ=UTC LC_ALL=C
mkdir -p build
{
  date -u +%FT%TZ
  uname -sm
  python3 --version
  pdflatex --version | head -n 1
  sha256sum Primes.tex Constants.py verify.py build.sh > build/inputs.sha256
  cat build/inputs.sha256
  for script in verify.py Constants.py; do
    echo "python3 -I -B -S $script"
    python3 -I -B -S "$script" > "build/$script.normal"
    cat "build/$script.normal"
    echo "python3 -I -B -S -O $script"
    python3 -I -B -S -O "$script" > "build/$script.optimized"
    cmp "build/$script.normal" "build/$script.optimized"
    echo "Both modes passed with identical output."
  done
  for pass in 1 2; do
    echo "pdflatex pass $pass"
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build Primes.tex >"build/pass$pass.txt" 2>&1 || { tail -n 30 "build/pass$pass.txt"; exit 1; }
    if grep -Ei 'warning|overfull|underfull|missing character|^!' build/Primes.log "build/pass$pass.txt"; then exit 1; fi
    sha256sum build/Primes.pdf
    if [ "$pass" = 1 ]; then cp build/Primes.pdf build/first.pdf; fi
  done
  cmp build/first.pdf build/Primes.pdf
  echo 'Two warning-free passes, identical PDFs.'
  cp build/Primes.pdf Primes.pdf
  pdfinfo Primes.pdf | grep -E '^(Title|Author|Pages|Page size|File size)'
  pdftotext -layout Primes.pdf build/Primes.txt
  pdftoppm -scale-to 1150 -png Primes.pdf build/page
  sha256sum --check build/inputs.sha256
  sha256sum Primes.pdf build/page-*.png
  date -u +%FT%TZ
} | tee receipt.txt
