# Spaced displacement hits and extreme discrepancy

**Kernel-verified implication.** Fix an integer radix *b* ≥ 2, a real *x*, and a positive threshold *c*. At index *n* the displacement is the distance of (b − 1)bⁿx to the nearest integer. The finite theorem applies whenever finitely many indices with displacement at least *c* are spaced by at least *K*. If the *J* length-*K* windows immediately preceding those indices lie in the sample, the deficit from maximum discrepancy satisfies

```math
N(1-D_N) \ge \min\{Nc/(2b^K),\ J\lfloor K/2\rfloor\}.
```

The displacement equals the distance of the difference between adjacent orbit points to the nearest integer. If two consecutive points lie within a circular half-open arc of length ℓ, the displacement at the first index is at most ℓ. After at most *K* shifts it is at most bᴷℓ. For ℓ ≤ *c*/(2bᴷ), this contradicts the hit at the end of the window. Pairing offsets (0, 1), (2, 3), and so on gives at least ⌊*K*/2⌋ misses in each window. For a long arc the length term alone suffices. The complement of the arc starting at *a* with length ℓ starts at *a* + ℓ and has length 1 − ℓ. The half-open convention partitions the indices even at wrapped endpoints and for ℓ = 0 or 1. The signed excess changes sign under this operation, so the estimate applies to absolute interval discrepancy before taking the supremum.

The Lean definitions and theorems are in [Phase88Discrepancy.lean](../../../NormalityChecker/Phase88Discrepancy.lean). The finite bound uses the repository’s `radixDiscrepancy` and `interval_eq_arc_excess`.

## Greedy extraction and the budget

Let *n* be a strictly increasing sequence of positive hit indices and let *G*(*j*, *e*) be the sum for *i* < *j* of the positive parts of log *n*(*i* + 1) − log *n*(*i*) − *e*. Suppose *G*(*j*, *e*) ≤ *E* for every *j*. Given *n*(0) ≤ *P* ≤ *N*, the algorithm takes the first hit at or after *P* and restarts *K* positions after each selected hit, where *K* > 0. Stop at the first hit at or beyond *N*. The count *J* comprises only hits strictly below *N*.

```math
\log N-\log P \le J K/P+(J+1)e+E.
```

The logarithmic time from a chosen hit *t* to *t* + *K* is at most *K*/*t* ≤ *K*/*P*. A wait for the earliest hit is inside its preceding gap, unless the initial wait reaches hit zero immediately. Consecutive charged gaps have distinct indices because the successive search indices strictly increase. The proof telescopes differences of *G*, keeping the gap that may cross *N*. Bounding log *N* by the log of the stopping hit covers an empty selection and allows a hit at *P* or at a restart. The extraction theorem accepts any strictly increasing sequence of threshold hits, including a subsequence of all hits. [Phase88DiscrepancyExtraction.lean](../../../NormalityChecker/Phase88DiscrepancyExtraction.lean)

For *e* = *C*/*d* with *C*, *d* positive, the finite transfer imposes *K*/*P* ≤ *C*/*d* and *E* + *C*/*d* ≤ (log *N* − log *P*)/2. The first condition is exactly *dK* ≤ *CP*. The extraction inequality gives at least *d*(log *N* − log *P*)/(4*C*) hits, and the window estimate multiplies this lower bound by ⌊*K*/2⌋ subject to the long-arc cost. The geometric restriction *K* ≤ *P* puts the first preceding window inside the sample. [Phase88DiscrepancyTransfer.lean](../../../NormalityChecker/Phase88DiscrepancyTransfer.lean)

## Asymptotic theorem and its premises

`eventually_radix_deficit_log_squared` quantifies over an integer radix *b*, a real *x*, real constants *c* and *C*, natural-valued functions *n* and *d*, and a real budget function *E* on the naturals. Its premises are the following.

- *b* ≥ 2, *c* > 0, *C* > 0, *n* is strictly increasing, and *n*(0) > 0.
- At every index *n*(*j*), the displacement is at least *c*.
- For every sufficiently large natural *N*, 0 < *d*(*N*) ≤ *N*<sup>1/4</sup>.
- For every sufficiently large *N* and **every** prefix length *j*, *G*(*j*, *C*/*d*(*N*)) ≤ *E*(*d*(*N*)).
- For every sufficiently large *N*, *E*(*d*(*N*)) + *C*/*d*(*N*) ≤ (log *N*)/4.

Then for every sufficiently large *N*,

```math
\frac{d(N)(\log N)^2}{96 C\log b}\le N(1-D_N).
```

The proof takes *P* = ⌊√*N*⌋ and *K* = ⌊(log *N*)/(2 log *b*)⌋. Rounding *P* down gives log *P* ≤ (log *N*)/2 and still leaves *P* ≥ √*N*/2 eventually. The parameter cutoff *d*(*N*) ≤ *N*<sup>1/4</sup> ensures *dK* ≤ *CP* eventually and makes the proposed bound smaller than the long-arc floor *c*√*N*/2. The onset depends on the fixed *b*, *c*, *C*, the first hit and the onsets of the assumed eventual inequalities. [Phase88DiscrepancyRate.lean](../../../NormalityChecker/Phase88DiscrepancyRate.lean)

**Paper deduction from the Lean transfer.** If the all-prefix budget holds at every sufficiently large integer *d* with *E*(*d*) ≤ *B* *d*ᵅ(log *d*)ᵝ, where α > 0, choose

```math
d(N)=\left\lfloor\lambda\frac{(\log N)^{1/\alpha}}
 {(\log\log N)^{\beta/\alpha}}\right\rfloor .
```

For fixed λ > 0, *d* tends to infinity and log *d*/log log *N* tends to 1/α. The budget divided by log *N* has upper limit at most *B*λᵅα⁻ᵝ. Choosing this constant strictly below 1/4 yields the budget premise eventually, and *d* is eventually below *N*<sup>1/4</sup>. The resulting lower bounds have orders (log *N*)¹⁺¹⁄ᵅ/(log log *N*)ᵝ⁄ᵅ for the selected count and (log *N*)²⁺¹⁄ᵅ/(log log *N*)ᵝ⁄ᵅ for the discrepancy deficit. In particular the parameters α = 4 and β = 3 give discrepancy exponent 9/4 and log-log denominator exponent 3/4. A classical constant needs its own arithmetic budget with the stated quantifiers. The bound concerns the gap from maximum discrepancy.

## Controls and replay

The exact Lean controls include inclusion at zero and exclusion at the right endpoint for a wrapped dyadic arc, empty and full arcs, an alternating pattern at both parities, a binary single spike and an empty greedy selection in a window crossed by a gap. The ternary fixed point 1/2 supplies an occupied short arc away from zero. [Phase88DiscrepancyControls.lean](../../../NormalityChecker/Phase88DiscrepancyControls.lean)

Replay in an isolated Hail directory containing the base archive from
`fa73d60f7b49455953a164a74c8ae4d362bd58f6`, these five new sources, and a
`cp -a --reflink=auto` copy of the build cache from
`~/p87-coord-fb8d7fbe/final-664479299f/.lake`. The toolchain is Lean 4.36.0.

```sh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
modules=(Phase88Discrepancy Phase88DiscrepancyExtraction Phase88DiscrepancyTransfer
  Phase88DiscrepancyRate Phase88DiscrepancyControls)
for m in "${modules[@]}"; do
  lake env lean -DwarningAsError=true \
    -o ".lake/build/lib/lean/NormalityChecker/$m.olean" "NormalityChecker/$m.lean"
done
{
  printf '%s\n' 'import NormalityChecker.Phase88DiscrepancyRate' \
    'import NormalityChecker.Phase88DiscrepancyControls' '' \
    'open NormalityChecker.Phase88Discrepancy' ''
  for m in "${modules[@]:0:4}"; do
    sed -nE 's/^theorem ([A-Za-z0-9_]+).*/#check @\1/p' "NormalityChecker/$m.lean"
  done
  for m in "${modules[@]}"; do
    sed -nE 's/^theorem ([A-Za-z0-9_]+).*/#print axioms \1/p' "NormalityChecker/$m.lean"
  done
} > Phase88Audit.lean
lake env lean -DwarningAsError=true Phase88Audit.lean > Phase88Audit.log
for m in "${modules[@]}"; do
  lake env leanchecker -v "NormalityChecker.$m" > "$m.kernel.log" 2>&1
done
sha256sum Phase88Audit.log NormalityChecker/Phase88Discrepancy*.lean
```

The five compilations succeeded without diagnostics, and all five `leanchecker`
replays exited successfully. The audit printed 11 theorem
types and checked 17 axiom sets, each containing only `propext`,
`Classical.choice` and `Quot.sound`. The SHA-256 of the audit output was
`d8c2560fd2a83d0775fdf0b04a57c54cb225c2e55cd4fea0cce700f89fb684ca`.

## Reviewed sources

The [type audit](../../../reviews/phase88/AE-types.md) records the Lean blobs. In the single-spike control the numerical bound comes from the long-arc term. These are the SHA-256 hashes of the repository sources with LF line endings.

- Phase88Discrepancy.lean · 38e362f47d718a96fb11e5354cc9229a72e58741122f9962fda3fb224239cadc
- Phase88DiscrepancyControls.lean · 070d2fcbce4c538ef6e9d4238025725685ba09a569ec8f4a4302763c74d1e50f
- Phase88DiscrepancyExtraction.lean · 92a506fb4fca3132a65fda0a552cfbbae63376d7ddfa2b2b629745e8d0911d01
- Phase88DiscrepancyRate.lean · fed7d36e158042eccded3fb8e78ad45652f5694f10ec9bd4e33c013c01a13545
- Phase88DiscrepancyTransfer.lean · 3c606ad1cc3fe1c57dae386f6e3325ece6c8a4c37ec96ef1a86f633ca7e9f815
