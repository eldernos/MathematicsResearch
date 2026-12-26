# Replay record · Phase 90 Package C (Logarithms)

[Mathematical note and stop decision](README.md) · [Exact checker](checker.py) · [Expected LF stdout](expected.txt)

Execution base commit `f519356f63835d3eddab59d200c8699a36070ed0` (tree `73417f251a19b666e83309ada015ba1aa0049dfa`), dispatch commit `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5` (tree `d18cd57273e27dca62b833947f9021c218ab1d03`). All arithmetic in [`checker.py`](checker.py) uses Python standard-library exact integers and `fractions.Fraction`, with zero floating-point operations and zero removable `assert` statements so every check executes identically under `-O`. Finite replay establishes finite arithmetic and combinatorial identities only; the infinite obstructions and asymptotic comparisons in [`README.md`](README.md) are paper proofs. Cross-model review is not independent human peer review.

## Clean replay commands

From an isolated scratch directory containing [`checker.py`](checker.py) and [`expected.txt`](expected.txt):

~~~sh
python3 -I -B checker.py > ordinary.txt
python3 -I -B -O checker.py > optimized.txt
cmp expected.txt ordinary.txt
cmp expected.txt optimized.txt
for case in incomplete-wait shifted-center sign-reset sturmian-onset; do
  for flag in "" "-O"; do
    set +e
    if [ -z "$flag" ]; then
      python3 -I -B checker.py --negative "$case" > neg.out 2> neg.err
    else
      python3 -I -B -O checker.py --negative "$case" > neg.out 2> neg.err
    fi
    rc=$?
    set -e
    test "$rc" -eq 1
    test ! -s neg.out
  done
done
sha256sum checker.py expected.txt ordinary.txt optimized.txt
~~~

## Verified Hail execution (Python 3.14.4)

Executed in a clean ephemeral `/tmp` scratch directory on `Hail` with Python 3.14.4. Both positive runs (`python3 -I -B` and `python3 -I -B -O`) exited `0` with empty `stderr` and byte-identical 508-byte LF `stdout` matching [`expected.txt`](expected.txt):

~~~text
c1_operational: chg_160=71 tm257_160=26 pos_gaps=69 span=1..158 excess_L4=13
c2_rejections: bg_flip=[0] post_prefix_taylor=FAIL disp_init=FAIL pade_U3=378*ln2-262>0
c3_attempt1: cleared4=41660974 cleared6_nz=True ln3_pi_disc=PASS bg48_inside=IDENTICAL sign_reset_ratio=10009/10000 inc_gap_A=10379/144000 inc_gap_B=0
c3_attempt2: carry_alt=PASS fib_chg200=153 fib_tm200=47 fib_pairs=1580 crossbase_min_delta=1 gf642_delta=1
stop_decision: OBSTRUCTION_PROVED missing_lemma=ORDINARY_TIME_CARRY_NONCONCENTRATION
~~~

All eight negative-control invocations (four corrupt-certificate modes across standard and `-O` execution) exited with status `1` and empty `stdout` (0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`):

| Negative control flag | Mode(s) | Exit status | Exact `stderr` diagnostic | What it rejects |
| --- | --- | --- | --- | --- |
| `--negative incomplete-wait` | `-I -B` and `-I -B -O` | `1` | `REJECT omitted incomplete wait` | Omitting the incomplete wait $r_N = N - n_J$ when inverting gap sums at general cutoffs $N \in (n_J, n_{J+1}]$ |
| `--negative shifted-center` | `-I -B` and `-I -B -O` | `1` | `REJECT shifted phase lost ECT positivity` | Claiming ECT positivity survives a phase shift $x + 1/2$ with unshifted centers $y_j = 2^j$ |
| `--negative sign-reset` | `-I -B` and `-I -B -O` | `1` | `REJECT sign-reset failed to cancel leading monomial` | Claiming sign resets $e_i \mapsto \pm e_i$ cancel the geometrically separated leading monomial |
| `--negative sturmian-onset` | `-I -B` and `-I -B -O` | `1` | `REJECT unconditional pre-onset Sturmian claim` | Dropping the linear onset $v \ge 20 d(1 + \log_2 D)$ in the Fibonacci Sturmian all-quality exclusion |

## File digests (LF normalized)

| File | Bytes | SHA-256 |
| --- | --- | --- |
| [`checker.py`](checker.py) | `31873` | `ceb38bd514727f6e4cecc97dbeb0ece299a3ce716eba82f413ff4271fab89e9f` |
| [`expected.txt`](expected.txt), `ordinary.txt`, `optimized.txt` | `508` | `1611be9279cdba559ae91367353d30fd00e6a4815618b80798581c9303e2d4f3` |
