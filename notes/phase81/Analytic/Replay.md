# Phase 81 F verification receipt

The starting commit was `9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a` (tree `0076eecae3c80de586a741cadef2c5a9de17d09a`); the initial Package F commit on `research/phase-81-block-permutations` was `63f7735d415ad11b7cfbb520e0a79da42f849962` (Wave 2 reviewed in `reviews/phase81/F-review.md` at `c3ed2016`), and minor documentation revisions M1–M6 were applied centrally in Wave 3 without altering `check.py`, `expected_output.txt`, or `Candidates.lean`. The worktree was clean at entry.

On host `Hail`, Python 3.14.4 produced identical LF bytes in both isolated interpreter modes. All three `cmp` calls succeeded. Lean 4.36.0 elaborated both candidate proposition types with exit code 0. The Lean command used the existing Phase 80 project's dependency environment and the candidate source in private temporary storage. This checks the types of the proposed statements.

From this directory, in a shell with binary pipes, the replay is

~~~sh
tar -cf - check.py expected_output.txt Candidates.lean | ssh -o BatchMode=yes hail '
set -eu
work=$(mktemp -d /tmp/phase81-F.XXXXXXXX)
trap '\''rm -f -- "$work/check.py" "$work/expected_output.txt" "$work/Candidates.lean" "$work/plain" "$work/opt"; rmdir -- "$work"'\'' EXIT
cd "$work"
tar -xf - check.py expected_output.txt Candidates.lean
hostname
python3 --version
python3 -I -B check.py > plain
python3 -I -B -O check.py > opt
cmp expected_output.txt plain
cmp expected_output.txt opt
cmp plain opt
sha256sum check.py expected_output.txt plain opt Candidates.lean
cd "$HOME/phase80-hail"
PATH="$HOME/.elan/bin:$PATH" lake env lean --root="$work" "$work/Candidates.lean"
'
~~~

| File | SHA-256 |
| --- | --- |
| `check.py` | `b2909e8e21812f5849ee45f976fcc4914f3739093639b14efcfa6aa7ef8365cd` |
| `expected_output.txt`, `plain`, `opt` | `33c9ac0a0d46c2605eb5324a5dc03b5ca667d82846609ed21d25ae10e9e2f889` |
| `Candidates.lean` | `f471dc37baf6544d00b79d0c95db3930c9b4439aaea6f2f185e23b288cf9f50c` |

The successful replay used `/tmp/phase81-F.fhTr7pnI` and removed it on exit. The commands above reproduce the replay, with a fresh temporary directory.

The repository's `scripts/github_render.py` checked the README with GitHub GFM and MathJax on Hail. All 10 displayed equations typeset without clipping or literal TeX at 390 and 1280 pixels in light and dark modes.
