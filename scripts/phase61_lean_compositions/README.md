# Closed Lean compositions for π and rational logarithms

In each radix `b ≥ 2`, the normalized gap `N (1 − D_N) / (log N)²` tends to positive infinity for the constants and affine images below. Here `D_N` is the extreme interval discrepancy of the fractional parts of `bⁿ x` for `0 ≤ n < N`, measured on half-open intervals in `[0, 1)`.

- [π driver](pi_composition/Phase61PiComposition.lean) imports Yu’s `PiPower.prime_support_bound` and the repository’s `NormalityChecker.Phase60AllRadixDiscrepancy` in Lean 4.36.0. It proves the all-radix discrepancy limit for π and every nonconstant rational-affine image of π. It also proves divergence of the base-four hit counts in each fixed proportional window at thresholds 1/5 and 4/17.
- [Logarithm driver](log_composition/Phase61LogComposition.lean) imports Krisman’s `MuBLog.Final` in Lean 4.34.1. It proves the same all-radix limit for ln 2 and for `u * log s + v` with rational `s, u, v`, `s > 0`, `s ≠ 1` and `u ≠ 0`. Its base-four one-fifth hit counts diverge in every fixed proportional window, including `W_q = (q/2, ⌊5q/8⌋]`.

The logarithm driver ports the discrepancy definitions, arc geometry, Phase 56 packing, and Phase 60 nonhit recurrence and window counting. The runner compares the ported definitions with the repository source before compiling. Every named-constant theorem imports its approximation proof in the same Lean environment.

## Replay with built checkouts

On Linux with Elan, Git, Python 3 and GNU `time`, run the following. The fourth argument defaults to the repository containing the script.

```bash
bash scripts/phase61_lean_compositions/run_compositions.sh \
  /path/to/work /path/to/built/yu /path/to/built/krisman /path/to/built/normality
```

Use a work directory outside the checkouts. The runner checks their toolchains and pins, creates fresh directories under `WORK_DIR/pi` and `WORK_DIR/krisman`, and reads the built imports in place. In each directory it saves the compiled module, the complete Lean and `leanchecker` logs, and a transcript with the commands, timings and hashes. It requires all requested axiom reports to contain exactly `[propext, Classical.choice, Quot.sound]`.

For a fresh setup, use the following commands from a Linux workspace. Build MathematicsResearch at a revision containing `NormalityChecker.Phase60AllRadixDiscrepancy` with Lean 4.36.0 and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

```bash
export PATH="$HOME/.elan/bin:$PATH"
git clone https://github.com/YinkaiYu/pi-base-b-irrationality-exponent yu
git -C yu switch --detach 96ae451c6e9d88c68289832334c981ebd6b1bf74
(cd yu && lake exe cache get && lake build)

git clone https://github.com/telaviv/log-base-b-irrationality-exponent krisman
git -C krisman switch --detach 7c531763a45e8d40ad13b902afd3579614e035c6
(cd krisman && lake exe cache get && lake build)

(cd /path/to/MathematicsResearch && lake exe cache get && lake build)
```

The [Hail receipt](../../notes/phase61/w1-f1-lean-compositions-sol.md) records the exact revisions, commands, results and discrepancy definition comparison.
