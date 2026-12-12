# Phase 51 W1-B — Ostrowski and Zeckendorf automata on *b*ⁿ (Campaign II, Track B)

- **Lane:** W1-B (Sonnet 5.5). **Branch:** `research/phase-51-global-arithmetic-constraints`. **Date:** 2026-12-05.
- **Owned files:** this note and `scripts/phase51_b_ostrowski_automata_sonnet.py`. No Lean file, registry entry, benchmark status or Hail run was touched.
- **Verifier receipt (final):** 129 exact checks, 0 failures, about 11 s. stdout is byte-identical under `python -B` and `python -B -O`; stdout SHA-256 `339ea08218babced7259762b3a4a55efcce8e366683acf010e65d786ede03b14`; script SHA-256 `6b44aa5ec504167a74e41af2b7895ff49c98498f3b492b0b9fe3fa1f4cf2d474`. The script uses only `int`, `Fraction` and `math.isqrt`; it contains no floating-point literal, no `/` on integers and no assertion statement.
- **Evidence labels** are used exactly as in `AGENTS.md`. Nothing here is `Kernel-verified` by this lane; the only kernel-verified antecedents are existing repository theorems, cited as such. Cross-model review is not independent human peer review.

## 0. Bottom line

1. **B1.** For φ and √2 and every base *b*, I give two exact automata with complete proofs for *all* integers (hence all *n* ≥ 0). **Automaton A** reads Ost(*M*) and outputs ⌊*M*λ⌋ mod *b* (where λ = φ − 1 or √2 − 1, so for *M* = *b*ⁿ⁺¹ it equals ⌊*b*ⁿ⁺¹α⌋ mod *b* = digit *n* of α); it is a closed formula. **Automaton B** reads Ost(*b*ⁿ) and outputs digit *n*; this is the Barnoff–Bright–Shallit (BBS) input convention. Both were built from first principles, not by Walnut or SAT, and checked against two independent exact expansions. Exact minimal sizes are tabulated in §2.4.
2. **B2.** The multiplication-by-*b* relation automaton *R*_b is built exactly (with explicit finiteness box bound |*v*| < 3*b*, |*u*| < 4*b* added below). The digit is the **final real carry** of *R*_b: *J*ₙ = *b*Φₙ − Φₙ₊₁ is an integer, digitₙ ≡ *J*ₙ − [lowest index of Ost(*b*ⁿ⁺¹) odd] (mod *b*), and *J*ₙ is a function of the lowest *K* Ostrowski digits of two consecutive powers with explicit *K* (Theorem C; note that when the lowest *K* digits of Ost(*b*ⁿ⁺¹) vanish, the parity bit is still needed—e.g. φ in base 2 at *n* = 2 and *n* = 53 share windows `(101, 000)` at *K* = 3 and carry *J* = −1 yet have digits 0 and 1). Eventual absence of a digit is equivalent to a regular constraint on Ost(*b*ⁿ) and forces an explicit list of low-end patterns to occur only finitely often (§3.4). In every scanned finite relaxation graph and individual residue-product graph tested (Theorem D, `Finite certificate`), avoiding walks survive.
3. **B3.** I found **no new obstruction**. Combining the automaton constraints with the Lucas/Pell–Lucas identities, residues of *b*ⁿ modulo *q*_K, the Liouville norm bound and the stationary-law (GF-405 type) viewpoint never removes a digit-avoiding relaxation that survives each constraint alone (§4). This is a barrier-type result, not a theorem about φ or √2.
4. **B4.** The adapter is built and verified (§5).
5. **Not claimed.** No normality, nonnormality, digit-frequency or discrepancy statement about φ, √2 or any classical constant. No benchmark status changes. No SAT minimality result.

## 1. Literature status (read this before citing)

- The verifiable source is **arXiv:2405.02727**, Barnoff–Bright–Shallit, *Using finite automata to compute the base-b representation of the golden ratio and other quadratic irrationals* (v1, 4 May 2024). Its arXiv page lists the related DOI 10.1007/978-3-031-71112-1_3, a Springer volume DOI that is probably the CIAA 2024 proceedings version. The repository already cites it (`notes/phase27/algebraic-quadratic-representations.md`, `notes/classical-discrepancy.md` §Quadratic irrationals) under the title *Computing the base-b representation of quadratic irrationals using automata*, which matches the task text.
- **Journal reference & SAT summary (verified in cross-provider review [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md)).** Shallit's publications page confirms the journal publication *Computing the base-b representation of quadratic irrationals using automata*, *Theoretical Computer Science* **1071** (2026), 115843, DOI `10.1016/j.tcs.2026.115843`. In `arXiv:2405.02727v1` (§5.3, Table 4), BBS report SAT minimality under their encoding for φ in bases 2 and 3 (8 and 13 states) and √2 in base 2 (6 states), and leave minimality undetermined for φ in base 4 (22 states) and √2 in base 3 (14 states). A finite UNSAT dictionary proves a lower bound for a fixed machine class even on a nonregular promise domain, whereas agreement on a finite dictionary proves no infinite upper bound by itself.
- The PDF was not readable as text; the arXiv HTML was read verbatim to about 60 % of the paper. State counts in BBS other than those below, and everything about their SAT tables, are summary-level and unchecked.
- What I could read (`External input`): Theorem 1 (for every *b* ≥ 2 there is a DFAO on Zeck(*b*ⁿ) computing the *n*-th digit of φ); digit formula *D*_b(*n*) = ⌊*b*ⁿ⁺¹φ⌋ − *b*⌊*b*ⁿφ⌋; proof by Walnut from a 7-state synchronized automaton for (*q*, ⌊*q*φ⌋) with ⌊*q*φ⌋ = [(*q*−1)_F 0]_F + 1, then substitution *q* = *b*ⁿ; MSD-first; indexing "the *n*-th digit is a₋ₙ₋₁", i.e. the (*n*+1)-th digit after the point; φ = 1.1001111000110111…₂ = 1.1212001122021210…₃ (both reproduced exactly by my script as test vectors). The digit automaton is *not* claimed minimal for the restricted input language {Zeck(*b*ⁿ)}.
- Repository antecedents: `NormalityChecker.golden_bit_readout` (`GoldenDigits.lean`, kernel-verified) is exactly Theorem A below for φ and *b* = 2. `PellOstrowskiOrbit.lean` carries the Pell analogue for *b* = 2, the doubling descent law and GF-68's 7-carry transducer. CC-07 is the Zeckendorf index criterion. Theorem A is the extension to every base and to both systems; I have not written it in Lean.

## 2. B1 — the automata

### 2.1 Set-up (all classical except where flagged)

Let *a* ∈ {1, 2} and λ = (−*a* + √(*a*²+4))/2, so λ = φ − 1 for *a* = 1 and λ = √2 − 1 for *a* = 2. It satisfies λ² + *a*λ − 1 = 0, λ = [0; *a*, *a*, …]. Put μ = −λ, *q*₀ = 1, *q*₁ = *a*, *q*_{k+1} = *a q*_k + *q*_{k−1}, *p*₀ = 0, *p*₁ = 1 with the same recurrence, so *q*_k = *p*_{k+1} (for *a* = 1: *q*_k = *F*_{k+1}, *p*_k = *F*_k; for *a* = 2: Pell numbers). By induction δ_k := *q*_kλ − *p*_k = (−1)^k λ^{k+1} = −μ^{k+1}, and δ_k > 0 iff *k* is even.

**Ostrowski numeration** (Ostrowski 1922, `External input`; checked by the bijection test in §0 of the script). Every integer *N* ≥ 0 has a unique expansion *N* = Σ_{k≥0} *c*_k *q*_k with 0 ≤ *c*₀ ≤ *a*−1, 0 ≤ *c*_k ≤ *a*, and *c*_k = *a* ⇒ *c*_{k−1} = 0. For *a* = 1 this forces *c*₀ = 0 and is the Zeckendorf representation on *F*₂, *F*₃, … (no two adjacent ones). For *a* = 2 it is the Pell–Ostrowski representation for √2. Let *i*₀ = 1 for *a* = 1, *i*₀ = 0 for *a* = 2; the *word* of *N* is *c*_{m−1} … *c*_{*i*₀} (MSD first).

**Lemma 1 (identity).** *N*λ = *P*(*c*) + Φ(*c*) with *P*(*c*) = Σ *c*_k *p*_k and Φ(*c*) = Σ *c*_k δ_k. (Immediate.) Hence Φ(*N*) ≡ *N*λ (mod 1) and, for *N* ≥ 1, Φ(*N*) is irrational.

**Lemma 2 (order lemma, exact certificate).** Let *x* ≠ *y* be admissible infinite strings that first differ at index *k* with *x*_k < *y*_k. Then Φ(*y*) − Φ(*x*) = δ_k · *u* with *u* ≥ 0.

*Proof.* Put *t* = Σ_{j≥0} *x*_{k+j} μ^j (normalised tail). Then Φ(*y*) − Φ(*x*) = −μ^{k+1}[(*y*_k − *x*_k) + μ(*t*_y′ − *t*_x′)] = δ_k *u*, where *t*′ are the normalised tails after position *k*. For each SFT state *s* ∈ {start, previous digit zero, previous digit nonzero} the exact tail extremes lo_s, hi_s are the unique fixed point of the contraction (hi_s = max_x (*x* + μ lo_{s′}), lo_s = min_x (*x* + μ hi_{s′}); contraction since |μ| < 1). The script solves these linear systems exactly in ℚ(√*D*) and verifies the Bellman equations:

| system | state | lo | hi |
| --- | --- | --- | --- |
| φ (ℚ(√5)) | prev zero | −1 | (1+√5)/2 |
| φ | prev nonzero | −1 | (−1+√5)/2 |
| √2 (ℚ(√2)) | start | −1 | √2 |
| √2 | prev zero | −1 | 1+√2 |
| √2 | prev nonzero | −1 | √2 |

Then *u* ≥ (*y*−*x*) + μ(hi_{s(y)} − lo_{s(x)}), and the script checks this is ≥ 0 for every state and every pair *x* < *y* of allowed digits (it is exactly 0 in 1 case for φ and 4 cases for √2, the usual non-uniqueness at infinite strings). ∎ (`Paper proof` for the argument; `Finite certificate` for the exact table.)

**Lemma 3 (gap-freeness).** For each SFT state the intervals *x* + μ[lo_{s′}, hi_{s′}] over allowed *x* cover [lo_s, hi_s] with no gap (certified exactly). Consequently every value in [lo_s, hi_s] has an admissible infinite expansion, obtained by choosing at each step any digit that keeps the remainder inside the next interval.

**Window.** Φ(*N*) lies in a window of length exactly 1: [(1−√5)/2, (3−√5)/2] ≈ [−0.618, 0.382] for φ and [1−√2, 2−√2] ≈ [−0.414, 0.586] for √2 (certified). So Φ(*N*) is the representative of {*N*λ} in a fixed unit window, and ⌊Φ⌋ ∈ {−1, 0}.

**Corollary 4 (sign).** For *N* ≥ 1 with lowest nonzero index *k*_min, sign Φ(*N*) = sign δ_{k_min}, i.e. Φ(*N*) < 0 iff *k*_min is odd. *Proof.* Compare *c* with the all-zero string (an admissible expansion of 0) by Lemma 2; Φ(*N*) ≠ 0. ∎

### 2.2 Automaton A (closed formula) — proved for all *N*, all bases

**Theorem A** (`Paper proof`, `Finite certificate` below). For *N* ≥ 1,

```math
⌊Nλ⌋ = Σ_k c_k p_k − [k_min odd],
```

so *A*_b(*N*) := ⌊*N*λ⌋ mod *b* = (Σ *c*_k (*p*_k mod *b*) − [*k*_min odd]) mod *b*, and the *n*-th digit of φ or √2 (BBS indexing, = (*n*+1)-th digit after the point) is *D*_b(*n*) = *A*_b(*b*ⁿ⁺¹).

*Proof.* Lemma 1 and Corollary 4 with ⌊Φ⌋ = −[Φ < 0]. Since ⌊*b*ⁿ⁺¹λ⌋ = *b*⌊*b*ⁿλ⌋ + *D*_b(*n*), the digit is the residue mod *b*. ∎

*Finite-state form.* Reading LSD-first from index *i*₀, keep (SFT state, (*p*_k, *p*_{k−1}) mod *b*, parity of *k*, running sum mod *b*, class of *k*_min ∈ {none, even, odd}). The pair (*p*_k, *p*_{k−1}) mod *b* is periodic (the recurrence matrix is invertible mod *b*; period = Pisano-type period). The MSD-first DFAO is obtained from the LSD-first one by the output-function reversal (states *h* : *Q* → outputs, *h*′(*q*) = *h*(δ(*q*, *x*))), an exact construction, followed by Moore minimisation. For φ and *b* = 2 this is `golden_bit_readout`.

*Checks* (script §2): *A* equals ⌊*N*λ⌋ mod *b* for all 0 ≤ *N* < 30000 (15000 for *b* = 4), in LSD form, MSD form and with two extra leading zeros; and *A*(Ost(*b*ⁿ⁺¹)) equals the independent `isqrt` expansion of φ or √2 for *n* < 600 (*n* < 300 for *b* = 4).

### 2.3 Automaton B (BBS convention, input Ost(*b*ⁿ))

**Theorem B** (`Paper proof` + `Finite certificate`). Let *B*_b(*N*) := ⌊*bN*λ⌋ − *b*⌊*N*λ⌋. Then *B*_b(*N*) = ⌊*b*Φ(*N*)⌋ mod *b*, *D*_b(*n*) = *B*_b(*b*ⁿ), and *B*_b is computed by the finite automaton below, for every *N* ≥ 0.

*Proof.* ⌊*b*{*x*}⌋ = ⌊*bx*⌋ − *b*⌊*x*⌋ ≡ ⌊*bx*⌋ (mod *b*), applied to *x* = Φ(*N*) ≡ *N*λ. Let *j*₀ = ⌊*b* Φ_lo⌋, *j*₁ = ⌊*b* Φ_hi⌋ (exact floors in ℚ(√*D*)). For *j*₀ < *j* ≤ *j*₁ the threshold *r*_j = *j*/*b* lies in the window, and ⌊*b*Φ⌋ = *j*₀ + #{*j* : *r*_j ≤ Φ}. By Lemma 3 each *r*_j has an admissible infinite expansion *w*_j; the script computes it with eventually periodic form (the orbit of (state, remainder) in ℚ(√*D*) repeats because the dual embedding contracts) and re-evaluates the periodic string exactly to confirm it equals *r*_j. Since *N* ≥ 1 gives Φ(*N*) ≠ *r*_j (irrational vs rational), Lemma 2 gives: at the first index *k* where *c* and *w*_j differ, Φ(*c*) > *r*_j iff (*c*_k > *w*_k and *k* even) or (*c*_k < *w*_k and *k* odd). If *c* agrees with *w*_j through its last digit, continue with *c*_k = 0 against the next nonzero digit of *w*_j; the all-zero expansion (*r* = 0) can only tie for *N* = 0, which counts as Φ ≥ *r*. This reads *c* LSD-first with the finite memory (SFT state, position in each periodic expansion, comparison status per threshold). ∎

Expansions found (LSD-first from index *i*₀, "pre | period"; certified to equal *j*/*b* exactly):

| system, *b* | *j*/*b* | pre | period |
| --- | --- | --- | --- |
| φ, 2 | −1/2 | 10 | 100 |
| φ, 3 | −1/3 | 10 | 00010100 |
| φ, 3 | 1/3 | (empty) | 01010000 |
| φ, 4 | −1/2 | 10 | 100 |
| φ, 4 | −1/4 | 10 | 010100 |
| φ, 4 | 1/4 | (empty) | 010000 |
| √2, 2 | 1/2 | 1 | 01 |
| √2, 3 | −1/3 | 02 | 00111021 |
| √2, 3 | 1/3 | 1 | 11021001 |

(*j* = 0 always expands to 0^∞.) **Observation (`Finite certificate`, no proof claimed):** in all five cases each period divides the Pisano period of *x*′ = *a x* + *x*_prev mod *b* (3, 8, 6 for φ with *b* = 2, 3, 4; 2 and 8 for √2 with *b* = 2, 3). This is what one expects from Theorem A and *B*(*N*) = *A*(*bN*), but I have not proved it.

*Checks* (script §3): *B* equals ⌊*bN*λ⌋ − *b*⌊*N*λ⌋ for all *N* < 30000 (15000 for *b* = 4); *B*(Ost(*b*ⁿ)) equals the independent `isqrt` digits for *n* < 600 (300 for *b* = 4); and *B*(*N*) = *A*(*bN*) for 1 ≤ *N* < 12000 in every case.

### 2.4 Sizes (exact, `Finite certificate`)

Minimal **complete** MSD-first DFAO over {0, …, *a*} for the *total* function (outputs ⊥ on non-admissible words), by the output-function reversal and Moore minimisation. "Valid" counts states with a numerical output; ⊥ states include the one true sink.

| input → output | system, *b* | total | valid | ⊥ (incl. sink) |
| --- | --- | --- | --- | --- |
| B: Ost(*b*ⁿ) → digit *n* | φ, 2 | 9 | 8 | 1 |
| | φ, 3 | 14 | 13 | 1 |
| | φ, 4 | 22 | 21 | 1 |
| | √2, 2 | 7 | 5 | 2 |
| | √2, 3 | 15 | 11 | 4 |
| A: Ost(*M*) → ⌊*M*λ⌋ mod *b* | φ, 2 | 14 | 13 | 1 |
| | φ, 3 | 29 | 28 | 1 |
| | φ, 4 | 50 | 49 | 1 |
| | √2, 2 | 14 | 9 | 5 |
| | √2, 3 | 29 | 19 | 10 |
| *R*_b (§3.1), accept/reject, incl. sink | φ, 2 / 3 / 4 | 11 / 24 / 41 | | |
| | √2, 2 / 3 | 11 / 23 | | |

Explicit transition tables for *B*(φ, 2) (9 states) and *B*(√2, 2) (7 states) are printed by the script (§3b) so they can be verified by hand. **Comparison with BBS** (`External input`, summary-level, unverified by me): they report 8 states for φ in base 2 and 13 in base 3 (equal to my valid-state counts 8 and 13), and 22 for base 4 (mine: 21 valid, 22 with the sink, so I cannot say whether the conventions agree); for √2 they report 6 (base 2) and 14 (base 3) in the Walnut `msd_pell` convention, which differs from my counts (5 and 11 valid). I did not investigate the `msd_pell` input-language convention, so I claim no agreement or disagreement for Pell.

**Which automata are proved and which are not.** Every automaton in §2 is proved correct for **all** *n* ≥ 0 and all words (Lemmas 2–3, Theorems A–B). Their sizes are exact minima of the total function on all strings. I ran **no SAT search** and make **no claim** about smaller automata that are correct only on the restricted language {Ost(*b*ⁿ)}: that minimisation problem (don't-care outside a non-regular set, see §3.5) is untouched, and agreement of any such SAT-inferred machine with the digits of α on a finite range would be `Finite certificate` at best, never a theorem.

## 3. B2 — the restricted input language {Ost(*b*ⁿ)} and the multiplication transducer

### 3.1 The relation automaton *R*_b (exact)

Let *R*_b = {(Ost(*N*), Ost(*bN*))}. Reading both words MSD-first in parallel with *e*_k = *b c*_k − *c*′_k, maintain Σ_{k≥K} *e*_k *q*_k = *u q*_K + *v q*_{K−1} with (*u*, *v*)′ = (*a u* + *v* + *e*, *u*), start (0, 0); accept iff *u q*_{i₀} + *v q*_{i₀−1} = 0 (and admissibility flags hold; for *a* = 2 the last digit must be < 2). This accepts exactly the admissible pairs with value(*c*′) = *b* value(*c*), i.e. the graph of ×*b*, by uniqueness of Ostrowski expansions.

*Finiteness* (`Paper proof`, explicit box cutoff). Put β = 1/λ and *t* = *q*_{K−1}/*q*_K ∈ [0, 1]. At any co-accessible state, the two unread low words have values below *q*_K, so |*u* + *t v*| ≤ *b*; the conjugate combination satisfies |*u* − β*v*| ≤ *a b*/(1 − λ) by geometric summation. Subtracting gives |*v*| ≤ (*b* + *a b*/(1 − λ))/β < 3*b* in both systems, hence |*u*| < 4*b*. Thus every accepting run fits strictly inside the smaller checked box |*u*|, |*v*| ≤ 8*b* + 12 (confirming all five reported relation sizes). **Finite certificate:** building with |*u*|, |*v*| ≤ 8*b*+12 and ≤ 16*b*+24 gives identical trimmed machines; the maximum live norm is *b*−1 in all five cases (not proved in general). Trimmed live states: 12, 27, 46 (φ, *b* = 2, 3, 4) and 12, 25 (√2, *b* = 2, 3). Checks: acceptance of (Ost(*N*), Ost(*bN*)) for *N* < 1500; for *N* < 90 exactly one same-length admissible second track is accepted (functionality).

### 3.2 The digit is the final real carry; two-power window theorem

For *N* ≥ 1 with *c* = Ost(*N*), *c*′ = Ost(*bN*): Φ(*c*′) ≡ *b*Φ(*c*) (mod 1) and both lie in the unit window, so

```math
J(N) := bΦ(c) − Φ(c′) = Σ_k (b c_k − c′_k) δ_k ∈ ℤ.
```

**Theorem C** (`Paper proof`; `Finite certificate` for the *K* values and the checks). (i) ⌊*b*Φ(*N*)⌋ = *J*(*N*) − [*k*_min(*c*′) odd], hence *B*_b(*N*) ≡ *J*(*N*) − [*k*_min(*c*′) odd] (mod *b*) and *D*_b(*n*) is the same expression at *N* = *b*ⁿ. (ii) Let *K* = *K*₀(*a*, *b*) be the least integer with *a b* λ^{*i*₀+*K*+1}/(1 − λ) < 1/2. Then *J*(*N*) is the nearest integer to the *window sum* Σ_{k<i₀+K} (*b c*_k − *c*′_k) δ_k, because |*e*_k| ≤ *a b* bounds the tail by < 1/2. So *J*(*N*), and with the lowest-index parity of *c*′ the digit, is a function of the lowest *K* Ostrowski digits of *c* and *c*′.

*Proof.* (i): Φ(*c*′) = *b*Φ(*c*) − *J*, and ⌊*J* + Φ(*c*′)⌋ = *J* + ⌊Φ(*c*′)⌋ = *J* − [Φ(*c*′) < 0]; use Corollary 4. (ii): the tail estimate above. ∎

*K* values: φ, *b* = 2, 3, 4 → *K* = 3, 4, 5; √2, *b* = 2, 3 → *K* = 2, 3. Checks: *J*ₙ is an exact integer for all tested *n* (< 160 for *b* ≤ 3, < 110 for *b* = 4, exact arithmetic in ℚ(√*D*)); window rounding equals the exact *J*ₙ; the true digit lies in the window label set (a two-element set only when the lowest *K* digits of *c*′ vanish and the sign is undetermined by the window); for all *N* < 12000 as well.

**Meaning (revised per R1-BC2W-Astra Finding 1).** The integer carry *J*(*N*) is a deterministic function of the two *K*-windows of Ost(*N*) and Ost(*bN*), and the digit is determined by those two windows *together with* the lowest-index parity bit [*k*_min(*c*′) odd] of Theorem C(i). Without the parity bit, the two *K*-windows alone do **not** determine the digit when the *K*-window of *c*′ is all zeros: for φ in base 2 (*K* = 3), zero-based indices *n* = 2 and *n* = 53 share identical LSD-first windows `(101, 000)` and identical carry *J* = −1, yet have lowest nonzero indices 5 and 6 in Ost(2ⁿ⁺¹) and therefore opposite binary digits 0 and 1. Thus the window graph carries *set-valued* edge labels (two digits on all-zero target windows), not a deterministic sliding-block code at this *K*. Conversely, a non-zero *K*-window of *c*ₙ fixes {*b*ⁿα} to precision about λ^{*K*}, so {Ost(*b*ⁿ)} encodes the orbit of α under ×*b* with the extra arithmetic input *N* = *b*ⁿ ∈ ℤ.

### 3.3 Reachable states, prefix/suffix invariants and congruence classes

- **Orbit census** (script §3; finite measurement): the states of the minimal *B* machine visited by Ost(*b*ⁿ) for *n* < 600 (*n* < 300 for *b* = 4) are 7 of 8 valid states (φ, 2), 12 of 13 (φ, 3), 20 of 21 (φ, 4), 4 of 5 (√2, 2), 10 of 11 (√2, 3). The digit histograms are close to uniform (φ, 2: 308 zeros and 292 ones for *n* < 600; φ, 3: 197, 221, 182; φ, 4 for *n* < 300: 85, 76, 62, 77; √2, 2: 299, 301; √2, 3: 208, 189, 203). These are finite measurements and say nothing asymptotic.
- **Lowest index** *k*_min(Ost(*b*ⁿ)) for *n* = 0..39 is printed for φ and √2 (e.g. φ, *b* = 2: 1, 2, 1, 5, 3, 3, 1, 4, 2, 1, 3, 1, 1, 5, 3, …; maximum 9 at *n* = 33, 34). Pell *k*_Pell(2⁶) = 1 and *k*_Pell(2⁷) = 5 agree with the kernel-verified `pell_orbit_jump_sixty_four` (√2, *b* = 2 list entries at *n* = 6, 7 are 0 and 4 in the 0-based convention here, equal to 1 and 5 in the 1-based Pell convention used there).
- **Congruence classes of *n*.** *b*ⁿ mod *q*_K is purely periodic when gcd(*b*, *q*_K) = 1; orders (script §9): for φ, *b* = 2: *F*₅ = 5 → 4, *F*₇ = 13 → 12, *F*₈ = 21 → 6; *b* = 3: 5 → 4, 13 → 3, 8 → 2; for √2: 29 → 28 (both bases), 169 → 156 (*b* = 2), 169 → 39 (*b* = 3). **The low-end window of Ost(*b*ⁿ) is not a function of *n* mod these orders**: for every tested modulus with order ≤ 40 each residue class of *n* < 260 contains at least 3 distinct *K*-windows (finite measurement; a bound for a class of 9 samples, not a proof for all *n*). The reason is structural: *N* mod *q*_K does not determine the lowest Ostrowski digits.

### 3.4 Exact intersection with digit-avoiding output languages; forcing prefixes

Let *L*_d = {*w* : *B*_b(*w*) ≠ *d*}, a regular language (complement of an output class of the minimal DFAO). "Digit *d* is absent from *D*_b(*n*) for all *n* ≥ *n*₀" is exactly "Ost(*b*ⁿ) ∈ *L*_d for all *n* ≥ *n*₀".

**d-forcing prefixes** (`Finite certificate`; each entry is an exact interval-arithmetic statement). A prefix of the LSD-first digits (*c*_{i₀}, *c*_{i₀+1}, …) is *d-forcing* when every admissible completion has ⌊*b*Φ⌋ ≡ *d* (mod *b*). If *d* is absent for *n* ≥ *n*₀ then no *d*-forcing prefix occurs at the low end of Ost(*b*ⁿ) for *n* ≥ *n*₀. Shortest ones (strings are *c*_{i₀}*c*_{i₀+1}… ; the script lists all up to length 6 and counts up to length 9, resp. 6 for √2):

| case | *d* | forcing prefixes of length ≤ 6 |
| --- | --- | --- |
| φ, *b* = 3 | 1 | 101, 10001, 010101, 100000 |
| φ, *b* = 4 | 0 | 0001, 01001, 000001 |
| φ, *b* = 2 | 0 | 01, 0001, 10101, 000001, 101000 |
| φ, *b* = 2 | 1 | 001, 100, 00001 |
| √2, *b* = 3 | 1 | 10, 0201, 0202, 02000, 111020 |
| √2, *b* = 2 | 0 | 11, 001, 002, 100, 1011, 00001, 00002, 10100, 101011 |

Example check by hand: φ, *b* = 3, prefix 101 means *c*₁ = *c*₃ = 1, so Φ = δ₁ + δ₃ + tail = −0.5279 + tail with tail ∈ [−0.090, 0.056] (from the certified extremes), so {Φ} = 1 + Φ ∈ [0.38, 0.53] ⊂ [1/3, 2/3), i.e. ternary digit 1.

**Answer to the B2 question.** Eventual absence of ternary 1 (resp. base-4 0, binary 00 or 11) for φ and √2 does **not** force an impossible condition on (Ost(*b*ⁿ)) at the level of any finite-state data I can build: it isolates the exact structural invariants above (low-end forbidden prefixes of an explicit finite list, plus the regular language *L*_d), and by Theorem D these are satisfiable.

### 3.5 Theorem D — window-level barrier (`Finite certificate`)

Let *G* be the *relaxation graph*: vertices are *K*-windows of Ost(*N*), edges (*w*, *w*′) are the pairs realised by some (Ost(*N*), Ost(*bN*)) (*N* < 12000 scanned; a lower bound for the full set of realisable pairs), each edge labelled with its digit set (two elements only for the all-zero window of *c*′). Every actual orbit (Ost(*b*ⁿ))ₙ gives a walk in *G* whose edge labels are the digits (Theorem C), so avoidance of a digit or of a word on the true orbit forces an avoiding walk in *G*. For *G* itself and for *G* × (*N* mod *M*) with *M* ∈ {5, 8, 13, 21} (φ) and {5, 12, 29} (√2) — deterministic residue update *r* ↦ *br* mod *M* — the script finds, in every case below, nontrivial strongly connected components in the avoiding graph and positive walk counts at length 40:

| case | avoided | nodes (windows × last digit) | nontrivial SCCs (max size) | survives all residue products tested |
| --- | --- | --- | --- | --- |
| φ, 2 | 00 | 15 | 1 (9) | yes |
| φ, 2 | 11 | 15 | 1 (9) | yes |
| φ, 3 | digit 1 | 32 | 1 (14) | yes |
| φ, 4 | digit 0 | 65 | 1 (33) | yes |
| √2, 2 | 00 | 15 | 1 (9) | yes |
| √2, 3 | digit 1 | 48 | 1 (18) | yes |

(The printed walk-count ratios exceed the digit-word growth because overlapping cells and ambiguous labels give multiplicity; they are **not** entropies and are not used.)

**Reading (scoped per R1-BC2W-Astra Finding 2).** The scan witnesses edges for 1 ≤ *N* < 12000, giving a subgraph of the full projected relaxation graph (any cycle found in the scanned subgraph survives in the full projected graph with the same labels, and independent reconstruction in [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md) restricting to vertices reachable from the window/residue of 1 before avoidance confirms surviving cycles in all 6 unaugmented cases and all 22 individual residue tests). Each residue product is tested individually without a common-witness constraint across multiple moduli, and individual lifted edges need not glue to a full consistent Ostrowski sequence or DFAO run. The certified conclusion is therefore existence of an avoiding walk in each listed window-relaxation graph and individual residue-product graph—not a universal impossibility for every finite-state constraint or joint multi-modulus compatibility. No statement is made about the existence of an avoiding actual orbit.

**Non-regularity of the input language** (`External input`, not re-proved): by the Bès/Cobham-type theorem for Fibonacci and base-2 recognisability and its Pisot generalisations (Durand–Rigo), {Zeck(2ⁿ)} is not regular, since the set {2ⁿ} is not ultimately periodic. So there is no regular restriction to minimise against; this is why SAT-style claims on the restricted language can only be finite certificates.

## 4. B3 — global arithmetic constraints

### 4.1 Lucas / Fibonacci / Pell identities (`Paper proof`, checked for *b*ⁿ, *n* < 40)

With *q*_k = *F*_{k+1} and *F*_m *F*_n = (*L*_{m+n} − (−1)ⁿ *L*_{m−n})/5,

```math
5N² = Σ_{k,l} c_k c_l ( L_{k+l+2} − (−1)^{l+1} L_{k−l} ),
```

and for Pell numbers (*q*_k = *P*_{k+1}, Pell–Lucas *Q*₀ = *Q*₁ = 2, *Q*_{n+1} = 2*Q*_n + *Q*_{n−1}) the same with 8*N*² and *Q*. The script verifies both for *N* = *b*ⁿ, *n* < 40, all five cases. First-order version (norm form): with Φᶜ = Σ *c*_k(*q*_kλ̄ − *p*_k) one has *N*√(*a*²+4) = Φ − Φᶜ. **Assessment:** these identities hold for every integer *N* with Ostrowski digits *c*; they re-express *N*² and *N*√(*a*²+4) as Lucas-weighted digit sums and add no constraint specific to powers of *b*. In particular they do not distinguish a digit-avoiding countermodel (an integer orbit with {*b*ⁱ*N*₀λ} avoiding *d* for finitely many steps; such *N*₀ exist at every finite horizon since {*N*λ} is dense) from the true orbit.

### 4.2 Residues of *b*ⁿ modulo *F*_k / Pell numbers

Covered by Theorem D's residue products and §3.3: the periodic residue of *b*ⁿ does not constrain the low-end window in any way that removes avoiding walks, for all moduli tested (5, 8, 13, 21 for φ; 5, 12, 29 for √2). Divisibility facts such as *F*₆ = 8 | 2ⁿ for *n* ≥ 3 are already captured by the *M* = 8 product.

### 4.3 The one genuinely arithmetic input: norm-form size bound (`Paper proof`, checked)

For *N* ≥ 1 with Φ = *N*λ − *A* (*A* ∈ ℤ): ΦΦᶜ = −*N*² + *a N A* + *A*² ∈ ℤ ∖ {0} and Φᶜ = Φ − *N*√(*a*²+4), so |Φ|(|Φ| + *N*√(*a*²+4)) ≥ 1; for |Φ| < 1 this gives |Φ(*b*ⁿ)|(*b*ⁿ√(*a*²+4) + 1) > 1. The script verifies the strict inequality exactly for *n* < 80 (*n* < 60 for *b* = 4). Consequence: the low end of Ost(*b*ⁿ) must contain a nonzero digit among its first about *n* log_{1/λ} *b* + O(1) positions. This excludes the trivial stay-at-the-fixed-point-0 walk and nothing else, and it is exactly the information that Theorem D lacks. Combining it with Theorem D cannot kill the nontrivial SCCs, whose windows are not all-zero.

### 4.4 Phase 50 / GF-461 and stationary/Markov (GF-405, GF-410)

- **GF-461 (quadratic carry/convolution; revised per R1-BC2W-Astra Finding 4).** Squaring *b*ⁿλ = *A*ₙ + Φₙ in *a*λ = 1 − λ² gives *a*Φ₂ₙ ≡ −2*A*ₙΦₙ − Φₙ² (mod 1) with *A*ₙ = *P*(Ost(*b*ⁿ)) huge (simplifying to Φ₂ₙ ≡ −2*A*ₙΦₙ − Φₙ² mod 1 for φ where *a* = 1, whereas for Pell *a* = 2 dividing by 2 requires the lost integer parity). The product *A*ₙΦₙ mod 1 is a quadratic form in the digits, not a finite-window functional, so it cannot be fed to a finite automaton. This is the digit-level obstruction already identified in GF-461 expressed on the Zeckendorf/Pell side. **Open / negative:** I found no way to turn it into a finite-state constraint linking *n* and 2*n*.
- **GF-405/GF-410.** A stationary law supported on an avoiding SCC of *G* assigns zero mass to digit *d*, and satisfies every row that holds for all stationary laws on *G*. Hence (LP duality, `Paper proof`, trivial) no rational certificate whose hypotheses are only such window-graph rows can force a positive lower frequency of *d*. This does not touch GF-405 certificates whose rows use extra information about the actual orbit.
- **Verdict.** No new obstruction. Neither the automaton states alone, nor Lucas/Pell identities, nor residues, nor Liouville, nor stationary-law constraints removes the avoiding relaxation, and I proved no constraint stronger than their conjunction.

## 5. B4 — the exact adapter

`scripts/phase51_b_ostrowski_automata_sonnet.py` implements: exact ℚ(√*D*) arithmetic (`D` = 5, 2) with exact sign, comparison and floor; Ostrowski encoders for φ and √2; the SFT and exact tail extremes with Bellman, gap-freeness and order-lemma certificates; exact eventually periodic threshold expansions with exact re-evaluation; automata *A* and *B* (LSD raw, LSD minimal, MSD raw, MSD minimal); the relation automaton *R*_b with box-stabilisation and functionality checks; Theorem C windows and exact integrality of *J*ₙ; the relaxation graphs and avoidance analysis (Tarjan SCC, exact walk counts); forcing-prefix enumeration; Lucas/Pell–Lucas and Liouville checks; and an independent `isqrt` expansion of φ and √2 in bases 2, 3, 4. Run `python -B scripts/phase51_b_ostrowski_automata_sonnet.py`; it prints PASS/FAIL per check and exits 1 on any failure.

## 6. Evidence ledger

| statement | label |
| --- | --- |
| Ostrowski numeration | External input (Ostrowski 1922) + Finite certificate (bijection test) |
| Lemma 1, Corollary 4, Theorem A, Theorem B, Theorem C(i)(ii) | Paper proof |
| exact tail extremes, gap-freeness, order lemma, threshold expansions, window **K** values | Finite certificate (exact arithmetic) |
| agreement of *A*, *B* with ⌊·⌋ definitions for *N* < 30000 and with `isqrt` digits for *n* < 600 | Finite certificate |
| automaton sizes | Finite certificate (exact Moore minima of the total function) |
| *R*_b finiteness bound | Paper proof (standard) + Finite certificate (box stabilisation) |
| forcing-prefix tables | Finite certificate |
| Theorem D (relaxation barrier) | Finite certificate (necessity of the relaxation: Paper proof) |
| Lucas / Pell–Lucas product identity; Liouville window | Paper proof, checked |
| Pisano-period observation for threshold expansions | Finite certificate only (no proof) |
| BBS counts, TCS 1071:115843 citation, SAT results | External input, unverified |
| `golden_bit_readout`, `pell_orbit_jump_sixty_four` | Kernel-verified (existing repository theorems, not by this lane) |
| non-regularity of {Zeck(2ⁿ)} | External input (Bès/Durand–Rigo) |
| any statement about normality or digit frequency of φ, √2 | Open |

## 7. Open items and honest limitations

1. Positive lower density of small *k*_min (CC-07) and the presence of any base-*b* digit in φ or √2 remain open.
2. Minimal DFAOs on the restricted language {Ost(*b*ⁿ)} (BBS's SAT question) were not attempted; my minima are for the total function.
3. The live-state bound max(|*u*|, |*v*|) = *b* − 1 of *R*_b and the Pisano divisibility of threshold periods are observations, not theorems.
4. Orbit censuses and residue-class window counts are finite measurements.
5. Theorem A is not in Lean beyond `golden_bit_readout` (φ, *b* = 2). A Lean version for general *b* needs the order lemma (Lemma 2); the exact certificate above is the finite check.
6. The TCS journal citation must be checked by a human before any registry text uses it.
7. No registry, benchmark or Lean statement was changed; candidate registry material is §0 items 1–2 and Theorems A–D.

Sources: [arXiv:2405.02727](https://arxiv.org/abs/2405.02727) (abstract and HTML v1), [CIAA 2024 preprint](https://cs.uwaterloo.ca/~cbright/reports/ciaa24.pdf) (located, not read as text).
