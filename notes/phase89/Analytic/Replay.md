# Phase 89 E · Hail replay

**Finite certificate.** Clean Hail scratch on Python 3.14.4, with `python3 -I -B` and `python3 -I -B -O`. Both positive invocations exited 0. Their saved stdout matched [expected_output.txt](expected_output.txt) byte for byte across 26 lines and 1,989 LF bytes. Both deliberate rejection invocations exited 1 and returned `certificate error: enclosure straddles an integer seam`. The scratch directory was empty on entry, empty after removing the two outputs, and removed at exit. The checker has no Python `assert` statements. Python was run only on Hail.

| LF bytes | SHA-256 |
| --- | --- |
| [checker.py](checker.py) | `72d365f2975eb52130dbfbbaaac413943f49a1165786431929b5c4d2eff0858f` |
| [expected_output.txt](expected_output.txt) and both actual stdout files | `9967313d16eed787ddc9e135296311adfdb7ac0f7726bae87c6d7255d333b9fe` |

The exact inputs are literals in the checker. It certifies 444 initialized carry states and 432 digit updates over the logarithm, factorial and Machin heads. The terminal places are 48, 24 and 24 for bases 2, 3 and 10. In base 2 it repeats each series with zero mandatory guard digits and refines a closed interval at a seam. Logarithm and factorial recurrence heads are checked against direct sums. Independent endpoint enclosures use the atanh expansion at 1/3, the square of a positive enclosure for exp(1/2), and the arctangent pair 1/2 and 1/3. The quadratic checks independently use integer square roots at 192 digit updates. The finite controls also include seven reduced-denominator checks, factor complexity through length 128, all 4,093 internal length-three starts of the periodic delay, a 65-digit zero-tail sample and a same-prefix rational splice.

The finite refinement budget is 128 terms. The initial replay wrapper sent a mangled import line, detected as a Python import error. The verified wrapper normalizes CRLF before SSH and avoids the shell quoting that caused that error. Source and expected text are provided to the verifier through SSH stdin, with no remote checkout or uploaded files. No Lean or repository-wide check falls within this notes-only package.

The source base is `44e76ecf6e7057de095171fda54229e70e298da3`, tree `045d59237d26884a4271377d211244062034fa08`, descended from the Phase 88 receipt `75c0243a559623b3b23e68ced9c41fbc029798be`, tree `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`. Cached `origin/main` at inspection was `3e93272f23a0cbbb05ea41b0cbbae4b2e45eadba`. The standalone finite computation depends on the pinned checker bytes and Python's standard library. Cross-model review is not independent human peer review.

From the repository root in PowerShell, replay with the following commands.

~~~powershell
$source = (Get-Content -Raw -Encoding utf8 -LiteralPath 'notes/phase89/Analytic/checker.py').Replace("`r`n", "`n")
$expected = (Get-Content -Raw -Encoding utf8 -LiteralPath 'notes/phase89/Analytic/expected_output.txt').Replace("`r`n", "`n")
$begin = @'
set -euo pipefail
phase89_work=$(mktemp -d /tmp/phase89-e.XXXXXXXX)
phase89_clean() {
  rm -f -- "$phase89_work/plain" "$phase89_work/opt"
  rmdir -- "$phase89_work"
}
trap phase89_clean EXIT
cd "$phase89_work"
test -z "$(ls -A)"
phase89_source=$(cat <<'PHASE89_PY'
'@
$middle = @'
PHASE89_PY
)
phase89_expected=$(cat <<'PHASE89_EXPECTED'
'@
$end = @'
PHASE89_EXPECTED
)
python3 -I -B --version
printf '%s\n' "$phase89_source" | python3 -I -B - > plain
printf '%s\n' "$phase89_source" | python3 -I -B -O - > opt
printf '%s\n' "$phase89_expected" | cmp - plain
printf '%s\n' "$phase89_expected" | cmp - opt
cmp plain opt
printf 'positive exits=0,0 lines=%s bytes=%s\n' "$(wc -l < plain)" "$(wc -c < plain)"
for phase89_mode in plain optimized; do
  phase89_flags=()
  if test "$phase89_mode" = optimized; then phase89_flags=(-O); fi
  set +e
  phase89_negative=$(printf '%s\n' "$phase89_source" | python3 -I -B "${phase89_flags[@]}" - --reject-seam 2>&1)
  phase89_status=$?
  set -e
  test "$phase89_status" -eq 1
  test "$phase89_negative" = 'certificate error: enclosure straddles an integer seam'
  printf '%s negative exit=%s\n' "$phase89_mode" "$phase89_status"
done
for phase89_item in source expected; do
  phase89_var=phase89_$phase89_item
  printf '%s ' "$phase89_item"
  printf '%s\n' "${!phase89_var}" | sha256sum
done
sha256sum plain opt
rm -f -- plain opt
test -z "$(ls -A)"
cd /tmp
phase89_clean
trap - EXIT
test ! -e "$phase89_work"
printf '%s\n' 'scratch clean on entry and exit, removed'
exit 0
'@
$OutputEncoding = [Text.UTF8Encoding]::new($false)
(($begin, $source.TrimEnd(), $middle, $expected.TrimEnd(), $end | ForEach-Object { $_.Replace("`r`n", "`n") }) -join "`n") + "`n" | ssh -o BatchMode=yes -o ConnectTimeout=12 hail 'bash -s'
if ($LASTEXITCODE -ne 0) { throw "Hail replay failed with status $LASTEXITCODE" }
~~~
