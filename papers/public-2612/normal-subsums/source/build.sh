#!/usr/bin/env bash
# Linux. Run with bash build.sh from Paper/. No network or shell escape.
set -euo pipefail
umask 077
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797292800 FORCE_SOURCE_DATE=1
if ! command -v pdflatex >/dev/null; then
  for bin in "$HOME"/.TinyTeX/bin/*; do
    if [[ -x "$bin/pdflatex" ]]; then export PATH="$bin:$PATH"; break; fi
  done
fi
printf 'Start UTC %s | bash build.sh\n' "$(date -u +%FT%TZ)"
trap 'printf "Exit %s | UTC %s\n" "$?" "$(date -u +%FT%TZ)"' EXIT
dir=$(mktemp -d build.XXXXXXXX)
echo "Working directory $dir"
pdflatex --version | sed -n '1p'
pdftoppm -v 2>&1 | sed -n '1p'
sha256sum Iterated.tex Extensions.tex Joint.tex Referee.tex build.sh
for doc in Iterated Referee; do
  for pass in 1 2 3; do
    if ! pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error \
      -file-line-error -output-directory="$dir" "$doc.tex" > "$dir/$doc-$pass.log"; then
      tail -20 "$dir/$doc-$pass.log"
      exit 1
    fi
    if [[ $pass == 2 ]]; then cp "$dir/$doc.pdf" "$dir/$doc-resolved.pdf"; fi
  done
  cmp "$dir/$doc-resolved.pdf" "$dir/$doc.pdf"
  echo "$doc passes 2 and 3 agree."
  if grep -E 'Warning:|Overfull|Underfull|Missing character|Rerun to get' "$dir/$doc.log"; then
    exit 1
  fi
  pdftotext -layout "$dir/$doc.pdf" "$dir/$doc.txt"
  pdfinfo "$dir/$doc.pdf" | grep -E '^(Title|Author|Pages|Page size|File size|PDF version):'
  pdftoppm -png -scale-to 1200 "$dir/$doc.pdf" "$dir/$doc"
done
pdfinfo "$dir/Referee.pdf" | grep -Eq '^Pages: +1$'
cp "$dir/Iterated.pdf" "$dir/Referee.pdf" .
sha256sum Iterated.pdf Referee.pdf
