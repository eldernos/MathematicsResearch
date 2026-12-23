# Deterministic transfer for the cube-root schedule

**Kernel-verified implication.** Fix any labelling λ of the positive odd integers,
any integer pattern *c* with |*cᵢ*| ≤ *H* for all *i*, and any integer base *b* ≥ 2.
Extend λ arbitrarily to the even integers and zero. Write *e*(*x*) = exp(2π*i x*) and

$$
X_u=\sum_{1\le m\le u,\ m\ \mathrm{odd}}
\frac{2c_{\lambda(m)}}{m3^m},\qquad X=\lim_{u\to\infty}X_u.
$$

Absolute convergence follows from the bound on the pattern and the
geometric majorant. Grouping terms by label therefore gives exactly
A's sum Σ *cᵢWᵢ*, where *Wᵢ* is the sum of the unweighted logarithm
terms with label *i*.

[normal_of_truncated](../../../NormalityChecker/Phase85Deterministic.lean#L276)
proves that *X* is normal in base *b* under the following one hypothesis for
each nonzero integer *h*. Use [A §§1–2](../Efficient/README.md#1-the-finite-family)
with the projection template and zero center.

* Put α = log₃ *b*, *N* = 3ʳ, *K* = max(3, ⌊∛*r*⌋), *w* = ⌊*K*/3⌋ and
  *E* = 3*N* − 2(*N* mod *w*). Let *aᵣ* = ⌈*N*/α⌉.
* For *aᵣ* ≤ *n* < *aᵣ₊₁*, put *Bₙ* = 2⌊(α*n* − *r*)/2⌋ and *uₙ* = *Bₙ* + *K*.
  Retain *n* exactly when *Bₙ* ≥ *N* + 2*K* and *uₙ* < *E*.
* For every ε > 0, eventually in *r*, **every** integer *M* from *aᵣ*
  through *aᵣ₊₁* must satisfy the following bound. Let *T* be the retained
  starts in [*aᵣ*, *M*).

$$
\left|\sum_{n\in T}e(hb^n X_{u_n})\right|\le\varepsilon 3^r.
$$

This is [PrefixSmall](../../../NormalityChecker/Phase85Deterministic.lean#L213).
The threshold may depend on λ, *c*, *b*, *h* and ε. The sum uses the true
uncentered observations, including all earlier terms through the inclusive
cut, even when a block straddles it. It allows raw prefixes ending in a run
of discarded starts. No hypothesis on the discarded phases is needed.
Use [radix](../../../NormalityChecker/Phase85Mesh.lean#L19) at each base
to deduce absolute normality if the premise holds at every base.
The implication also admits constant patterns. For the all-ones
pattern the sum is ln 2. Establishing the premise would prove its
normality in the chosen base, which remains open.

## Proof

[upper_eq](../../../NormalityChecker/Phase85Deterministic.lean#L53) identifies the
integer cut computed from ⌊α*n*⌋ with A's real-clock formula. For *r* ≥ 12,
4*K* ≤ *r* and *N* mod *w* < *w* ≤ *K*/3. Hence even the largest
possible *uₙ* ≤ 3*N* − 1 − *r* + *K* lies below *E*. Every start with
α*n* ≥ *N* + *r* + 2*K* + 1 passes the lower test. The Phase 83
[exclusion count](../../../NormalityChecker/Phase83ShellAssembly.lean#L111)
therefore bounds the omissions in **any** subset of the shell by
(*r* + 2*K* + 1)/α + 1, which is *o*(*N*).

The [series tail](../../../NormalityChecker/Phase85Deterministic.lean#L130)
is bounded by *H*/((*u* + 1)3ᵘ) by summing the geometric majorant with
1/*m* ≤ 1/(*u* + 1). For retained starts *uₙ* ≥ *N* and
⌊α*n*⌋ + *K* ≤ *uₙ* + *r* + 1. Hence

$$
b^n3^K \le 9(u_n+1)3^{u_n}.
$$

[restore](../../../NormalityChecker/Phase85Deterministic.lean#L184) gives
the following bound for the full sum on *S* = [*aᵣ*, *M*).

$$
\left|\sum_{n\in S}e(hb^nX)\right|
\le \left|\sum_{n\in T}e(hb^n X_{u_n})\right|
 + |S\setminus T| + |S|\frac{18\pi |h| H}{3^K}.
$$

There are at most 5*N* starts and *K* tends to infinity.
[transfer](../../../NormalityChecker/Phase85Deterministic.lean#L238)
uses [shell assembly](../../../NormalityChecker/Phase83ShellAssembly.lean#L619)
to obtain a zero Cesàro limit. The [Fourier criterion](../../../NormalityChecker/Correlations.lean#L113)
then gives the overlapping word frequencies.

## Scope of the A/B connection

This resolves the schedule mismatch in [R2](../../../reviews/phase85/B-review.md#7-required-repairs)
for the pathwise transfer. The [earlier transfer](../../../NormalityChecker/Phase85Patterns.lean#L633)
quantifies over the Phase 84 space with width 18 at shell 216. Here the width
is 2 there. Only the label function enters the series. No permutation law
or identification of the two partitions is required.

**Paper proof for A's selection.** The first remaining Lean obligation for
A's chosen labels is `∀ h : ℤ, h ≠ 0 → PrefixSmall B label c h` for the
desired bounded nonconstant pattern. A next test is to prove separate bounds
for the true centered prefixes and the restored conditional means on precisely
these retained starts. The centered surrogate estimate alone cannot supply
this hypothesis. The module leaves A's selection algorithm, forecast tables,
cost, nonlinear and rational conclusions outside the formal claim.

For R3, [greedy_step_of_min](../../../NormalityChecker/Phase85Deterministic.lean#L16)
compares any minimizing child to the witness from
[greedy_step](../../../NormalityChecker/Phase85Potential.lean#L40).
It covers lexicographic ties. For each test, the zero-sum premise on the
increments means the **equally weighted** child forecasts average to the
parent. With increment bound 32*K*, every minimizer increases the potential
by at most 1024 times the number of tests times *K*². Instantiating both
premises with A's forecasts remains open in Lean.

## Hail replay

Use an isolated checkout with its own copy of `.lake`. The commands
write build files, so a symlink to another checkout would modify it.

Base `9a6996b3483af4746026f9347a9f550b2ef4bad6`. On Hail, Lean 4.36.0,
in an isolated copy of `~/phase85-lean-B` with the new source added,
the five source blobs in replay order were `3682e4e4`, `9110f835`,
`8ccfa65f`, `ff1e8e1c` and `33a4166e`. The commands below assume the
pre-85 dependencies are built. Compilation and kernel replay succeeded.
All 45 declarations including generated names passed the axiom allowlist.
The examples check the width transition, both sides of the first retained
tick at shell 216 and the quantifiers for all bases. This is a module replay.
The integrated Hail build at `91de66b9` also passed the full audit.
See the [independent review](../../../reviews/phase85/B-recheck-1.md).
Cross-model review is not independent human peer review.

```bash
set -e
lake build Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas
for m in Phase85Normality Phase85Mesh Phase85Patterns Phase85Potential Phase85Deterministic; do
  f=NormalityChecker/$m
  git hash-object --no-filters $f.lean
  lake env lean -DwarningAsError=true -o .lake/build/lib/lean/$f.olean $f.lean
done
lake env leanchecker NormalityChecker.Phase85Deterministic
lake env lean -DwarningAsError=true --stdin <<'LEAN'
import NormalityChecker.Phase85Deterministic
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let m := `NormalityChecker.Phase85Deterministic
  let some i := env.getModuleIdx? m | throwError "Missing module {m}"
  let names := env.header.moduleData[i.toNat]!.constNames
  if names.isEmpty then throwError "Empty module {m}"
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for n in names do
    unless env.contains n do throwError "Missing declaration {n}"
    let axs ← collectAxioms n
    if axs.any (fun a => !allowed.contains a) then
      throwError "Unexpected dependency for {n}: {axs}"
  logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase85Deterministic
#print axioms normal_of_truncated
#print axioms greedy_step_of_min
example : K 24 = 3 ∧ width 24 = 1 ∧ K 215 = 5 ∧ width 215 = 1 ∧
    K 216 = 6 ∧ width 216 = 2 ∧ Phase84ConcreteMean.wc 216 = 18 := by decide
example (B : Phase85Mesh.Mesh) (n : ℕ) (hn : B.tick n = 3 ^ 216 + 228) :
    ¬ retained B 216 n := by
  unfold retained upper
  rw [hn]
  decide
example (B : Phase85Mesh.Mesh) (n : ℕ) (hn : B.tick n = 3 ^ 216 + 229) :
    retained B 216 n ∧ upper B 216 n = 3 ^ 216 + 19 := by
  unfold retained upper
  rw [hn]
  decide
example (label : ℕ → ℕ) {H : ℕ} {c : ℕ → ℤ}
    (hc : Phase85Patterns.bounded H c)
    (hp : ∀ b : ℕ, ∀ hb : 2 ≤ b, ∀ h : ℤ, h ≠ 0 →
      PrefixSmall (Phase85Mesh.radix b hb) label c h) :
    ∀ b : ℕ, 2 ≤ b → NormalIn b (value label c) :=
  fun b hb => normal_of_truncated (Phase85Mesh.radix b hb) label hb hc (hp b hb)
LEAN
```
