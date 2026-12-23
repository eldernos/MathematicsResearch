set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=2
modules=(Tree Bin Energy Grid Mesh Mean Fourier Normal Controls)
for suffix in "${modules[@]}"; do
  f=NormalityChecker/Phase86Det$suffix
  echo "$f"
  git hash-object --no-filters "$f.lean"
  lake env lean -j2 -DwarningAsError=true -o ".lake/build/lib/lean/$f.olean" "$f.lean"
done
lake env lean -j2 -DwarningAsError=true --stdin < notes/phase86/Deterministic/audit.lean.txt
for suffix in "${modules[@]}"; do
  lake env leanchecker -v "NormalityChecker.Phase86Det$suffix"
done
echo "Bin audit passed"
