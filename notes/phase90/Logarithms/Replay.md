# Replay record · Phase 90 Package C (Logarithms)

[Mathematical note and stop decision](README.md) · [Exact checker](checker.py) · [Expected LF stdout](expected.txt)

Execution base commit `f519356f63835d3eddab59d200c8699a36070ed0` (tree `73417f251a19b666e83309ada015ba1aa0049dfa`), dispatch commit `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5` (tree `d18cd57273e27dca62b833947f9021c218ab1d03`), repaired from `718c04d75c17a78ecedf718ffca3e48774bee32f`. All arithmetic in [`checker.py`](checker.py) uses Python standard-library exact integers and `fractions.Fraction`, with `sys.stdout.reconfigure(newline="\n")` and `sys.stderr.reconfigure(newline="\n")` for native LF output across platforms, zero floating-point literals, and zero removable `assert` statements so every check executes identically under `-O`. Finite replay establishes finite arithmetic and combinatorial identities only; the infinite exclusions, asymptotic comparisons, and open-boundary statements in [`README.md`](README.md) are paper arguments. Cross-model review is not independent human peer review.

## Clean replay commands (with exact negative-control `stderr` verification)

From a directory containing [`checker.py`](checker.py) and [`expected.txt`](expected.txt) (replace `python` with `python3` where appropriate):

~~~sh
python -I -B checker.py > ordinary.txt
python -I -B -O checker.py > optimized.txt
cmp expected.txt ordinary.txt
cmp expected.txt optimized.txt
for pair in \
  "incomplete-wait:REJECT omitted incomplete wait" \
  "shifted-center:REJECT shifted phase lost ECT positivity" \
  "sign-reset:REJECT sign-reset failed to cancel leading monomial" \
  "sturmian-onset:REJECT unconditional pre-onset Sturmian claim"
do
  case="${pair%%:*}"
  expected_err="${pair#*:}"
  for flag in "" "-O"; do
    set +e
    if [ -z "$flag" ]; then
      python -I -B checker.py --negative "$case" > neg.out 2> neg.err
    else
      python -I -B -O checker.py --negative "$case" > neg.out 2> neg.err
    fi
    rc=$?
    set -e
    test "$rc" -eq 1
    test ! -s neg.out
    printf '%s\n' "$expected_err" | cmp - neg.err
  done
done
sha256sum checker.py expected.txt ordinary.txt optimized.txt
~~~

Equivalent platform-independent Python verification one-liner (verifying byte-exact LF `stdout`, empty positive `stderr`, exit status `1`, empty negative `stdout`, and byte-exact LF `stderr` across all eight negative-control runs):

~~~sh
python -I -B -c "import pathlib, subprocess, sys; exp = pathlib.Path('expected.txt').read_bytes(); assert b'\r' not in exp; [((r := subprocess.run([sys.executable, '-I', '-B', *opt, 'checker.py'], capture_output=True)), assert_ok := (r.returncode == 0 and r.stderr == b'' and r.stdout == exp), None if assert_ok else (_ for _ in ()).throw(AssertionError(opt))) for opt in ([], ['-O'])]; negs = {'incomplete-wait': b'REJECT omitted incomplete wait\n', 'shifted-center': b'REJECT shifted phase lost ECT positivity\n', 'sign-reset': b'REJECT sign-reset failed to cancel leading monomial\n', 'sturmian-onset': b'REJECT unconditional pre-onset Sturmian claim\n'}; [((r := subprocess.run([sys.executable, '-I', '-B', *opt, 'checker.py', '--negative', k], capture_output=True)), ok := (r.returncode == 1 and r.stdout == b'' and r.stderr == v), None if ok else (_ for _ in ()).throw(AssertionError((k, opt, r.returncode, r.stdout, r.stderr)))) for k, v in negs.items() for opt in ([], ['-O'])]; print('REPLAY_OK', len(exp))"
~~~

## Verified execution (CPython 3.13.13)

Executed with CPython 3.13.13 (`python -I -B` and `python -I -B -O`). Both positive runs exited `0` with empty `stderr` and byte-identical 599-byte native LF `stdout` matching [`expected.txt`](expected.txt):

~~~text
c1_operational: chg_160=71 tm257_160=26 pos_gaps=69 span=1..158 excess_L4=13
c2_rejections: bg_flip=[0] bit93_cut93=PASS bit93_cut112=FAIL s52_splice=FAIL disp_init=FAIL pade_U3=378*ln2-262>0
c3_attempt1: cleared4=41660974 cleared6_nz=True ln3_pi_disc=PASS bg48_inside=IDENTICAL sign_reset_floor_ratio=10009/10000 relaxed_inc_gap_A=10379/144000 relaxed_inc_gap_B=0
c3_attempt2: carry_alt=PASS fib_comp=PASS fib_chg200=153 fib_tm200=47 fib_pairs=1778 crossbase_min_delta=1 bezout_j1_delta=1
stop_decision: slow_alt_gaps=PASS slow_prefix_post_onset=920 slow_shell_post_onset=22 slow_excess_L2=231/516
~~~

All eight negative-control invocations (four corrupt-certificate modes across standard and `-O` execution) exited with status `1`, empty `stdout` (0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`), and the exact expected LF `stderr` diagnostic (checking exact `stderr` ensures a negative run cannot pass silently via `REJECT negative control unexpectedly passed`):

| Negative control flag | Mode(s) | Exit status | Exact `stderr` diagnostic (without trailing `\n`) | Finite check rejected |
| --- | --- | --- | --- | --- |
| `--negative incomplete-wait` | `-I -B` and `-I -B -O` | `1` | `REJECT omitted incomplete wait` | Omitting the incomplete wait $r_N = N - n_J$ when inverting gap sums at cutoffs $N \in (n_J, n_{J+1}]$ |
| `--negative shifted-center` | `-I -B` and `-I -B -O` | `1` | `REJECT shifted phase lost ECT positivity` | Claiming $M_4$ positivity survives the coarse shift $x + 1/2$ with unshifted center $y_1 = 2$ |
| `--negative sign-reset` | `-I -B` and `-I -B -O` | `1` | `REJECT sign-reset failed to cancel leading monomial` | Claiming the 8 sign resets cancel the finite $6 \times 6$ perturbation sample at $z_0 = 693147/10^6$ and $(2^{-11}, 2^{-24}, 2^{-38})$ (finite sample only; equal-weight ties remain possible in general) |
| `--negative sturmian-onset` | `-I -B` and `-I -B -O` | `1` | `REJECT unconditional pre-onset Sturmian claim` | Dropping the onset $v \ge 20 d(1 + \log_2 D)$ in the Fibonacci Sturmian exclusion (tested at pre-onset triple $d = 2, D = 6, v = 2$) |

## File digests (LF)

| File | Bytes | SHA-256 |
| --- | --- | --- |
| [`checker.py`](checker.py) | `42869` | `bdd1b0c078ac64ba681975b687a142febdfc9bd697c4f9b8356a182d2a7340ac` |
| [`expected.txt`](expected.txt), `ordinary.txt`, `optimized.txt` | `599` | `b6f47bf08193963d0e885802ecd3906e4925ba329223c528720c818c132913cc` |
