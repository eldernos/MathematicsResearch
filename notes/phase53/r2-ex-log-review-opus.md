# Phase 53 R2-Ex-Log · Cross-provider adversarial review of W2-Ex-Log (Opus)

**Reviewer.** R2-Ex-Log-Opus (Claude Opus 5.5, high effort), from a different provider than the builder (Astra 6.2 xhigh).
**Object.** [`w2-ex-log-3node-carry-astra.md`](w2-ex-log-3node-carry-astra.md) and [`scripts/phase53_w2_ex_log_astra.py`](../../scripts/phase53_w2_ex_log_astra.py).
**Scope.** I did not edit W2-Ex-Log's files or any benchmark or registry file. I ran no Hail or git commands. Cross-provider AI review is **not** independent human peer review.

## Verdict: **Accept with minor fixes**

The mathematics holds up. I checked every step of the two-difference joint-clock theorem, the prime-twist theorem, the collision lemma, the exact threshold (1), the common-tail chain and the 13/50 limit. None of them failed. The verifier replays exactly in both modes and matches the receipt byte for byte. The evidence labels are kept separate, and OB-12 and the third-recurrent-digit problem stay **Open**. No finding is Critical or Major. The minor fixes are about attribution and labels: the qualitative window estimate is already Kernel-verified as AC-04, OB-12 is described wrongly, and two imported W1-L1 inputs should be listed as dependencies.

| ID | Class | Summary |
|---|---|---|
| M1 | Minor | The qualitative estimate (2) is a corollary of the Kernel-verified AC-04, and global joint normality was already known (Phase 18 / SY-08). Only the direct second-difference proof and the explicit Q^(−1/96) rate are new. The headline should say so. |
| M2 | Minor | "Infinitely many zeros of *x* (OB-12)" misstates OB-12. Its registry target is *every* base-4 digit infinitely often. The error is inherited from W1-L2. |
| M3 | Minor | Two W1-L1 inputs are used but not proved here: the error constant 32/115 for all *q* = 3^m, and the claim that every prime in (*q*/10, *q*] qualifies. §1 and the §2 cylinder theorem should list them as explicit dependencies. |
| N1 | Nit | `lcm` is imported but never used. The AST audit does not reject two-argument `pow` with a negative exponent, which returns a float at runtime. No such call exists. |
| N2 | Nit | The verifier's "all head differences" check is tautological: *H*′ is *H* + 2^k Δ by definition. |
| N3 | Nit | The symbol ℓ is overloaded. The PNT use in §4 has no **External input** tag. |
| N4 | Nit | I did not check the external URLs (Vandehey, Evertse/Hermite, the GitHub two-sum guide). |
| N5 | Nit | Global joint normality could carry the label *Lean-supported paper proof* (Phase 18 plus AC-04). The current label, *Paper proof*, is conservative and acceptable. |

## 1. Joint-clock cancellation for N/Q^(1/3) → ∞ (§3) — verified

**Lifting the exponent.** Put *i* = ⌈*m*/(*d*+1)⌉, *j* = ⌈ℓ/(*d*+1)⌉ and *L* = 2·3^(i−1)·5^(j−1).
- Since 4 = 1 + 3, *v*₃(4^s − 1) = 1 + *v*₃(*s*), so *v*₃(4^L − 1) = *i*.
- Since ord₅(4) = 2 and *v*₅(15) = 1, *v*₅(4^(2t) − 1) = 1 + *v*₅(*t*), so *v*₅(4^L − 1) = *j*.
- With lags, *v*₃(4^(Ls) − 1) = *i* + *v*₃(*s*) and *v*₅(4^(Ls) − 1) = *j* + *v*₅(*s*). These are the stated formulas.
- Hence (4^L − 1)^(d+1) ≡ 0 mod *Q*. Since *i* − 1 < *m*/(*d*+1), we get *L* ≤ 2·*Q*^(1/(d+1)). Both bounds are correct.

**Reduced conductor.** Put *C* = *h·b·u*₃ + *g·a·u*₅. Then *v*₃(*C*) = *v*₃(*h*) whenever *h* ≠ 0 and *v*₃(*h*) < *m*, because *b* and *u*₃ are 3-adic units and *v*₃(*g·a·u*₅) ≥ *m*. The 5-adic case is the same.
- The exponents of *D* are *m* − *d·i* − *v*₃(*h*) − Σ*v*₃(*s*_ν), and the 5-adic analogue. Each is at most *m*/(*d*+1), so *D* ≤ *Q*^(1/(d+1)).
- For fixed lags and fixed (*h*, *g*), each active exponent is at least *m*/(*d*+1) − *d* − O(1), which tends to infinity. In particular every active depth is eventually at least 2.

**Complete period has mean zero.** The orbit of 4 modulo 3^v is the set of residues ≡ 1 mod 3, with order 3^(v−1). Modulo 5^w it is the set of residues ≡ ±1 mod 5, the index-2 subgroup, with order 2·5^(w−1).
- These orders are coprime, so by CRT the orbit modulo *D* is the product of the two local orbits.
- For a unit numerator *c* at depth *t* ≥ 2, sum over the *r* lifts of each residue modulo *D*/*r*. Each fiber contributes e(*c x*₀/*D*)·Σ_t e(*c t*/*r*) = 0.
- One active depth of at least 2 is enough for the whole mixed sum to vanish, so the coordinate axes are covered as well.
- Therefore |Σ over any interval| ≤ ord_D(4) ≤ *D*. This is correct.

**Weyl/van der Corput step.** I re-derived the inequality. Take H translates of stride L over a support of length *M* + (*H*−1)*L* and apply Cauchy–Schwarz.
- The diagonal contributes *HM*.
- The lag *Ls* occurs 2(*H*−*s*) times, and Σ_{s<H} 2(*H*−*s*) = *H*(*H*−1).
- With *HL* ≤ *M* this gives *U_t*² ≤ (1 + *HL*/*M*)/*H* + 2*U*_(t+1) ≤ 2/*H* + 2*U*_(t+1), exactly as stated.
- The differenced sequence z(n+Ls)·conj z(n) is again a character e(*C*′·4^n/*Q*) on an interval at most *HL* shorter. So *U_d* ≤ *Q*^(1/(d+1))/(*N* − *dHL*) → 0. Then let *H* → ∞.
- Hence (2) holds for every fixed *d* whenever *N*/*Q*^(1/(d+1)) → ∞, uniformly in the start and in the unit numerators.

**Rate.** Take *d* = 2, *H* = ⌊*Q*^(1/24)⌋ and *a* ≍ *b*.
- *HL* ≍ *Q*^(9/24) = o(√*Q*).
- Each active local prime power is at least c·3^(m/3)/(*s*₁*s*₂), which is ≫ *Q*^(1/6)/*H*² = *Q*^(1/12). The zero mean therefore survives for all lags.
- *U*₂ = O(*Q*^(−1/6)), then *U*₁ = O(*Q*^(−1/48)), then *U*₀ = O(*Q*^(−1/96)). This is correct.

**Does it break W1-L2's barrier?** Yes. W1-L2 Proposition 4.3 is a first-order (*d* = 1) obstruction: one difference needs *N* ≫ √*Q*, while shared windows have *N* = O(√*Q*). Two differences need only *N*/*Q*^(1/3) → ∞, which holds on proportional shared windows.
- The note sharpens *N* ≤ 2√*Q* to *N* ≤ √(5*Q*/3). I re-derived this: the ratio (min(3, 5*t*) − max(1, *t*))/(2√*t*) is maximal at *t* = *b*/*a* = 3/5.
- W1-L2's proof bounds the case *t* = *a*/*b* ∈ [1, 5] by (5 − *t*)/(2√*t*) and ignores the 3*a* cap. Its bound is loose but true.
- W1-L2 §(d) suggested that degree *r* ≥ 4 would be needed. Degree 2 suffices.

**Most-windows and global statements.**
- *N* < *Q*^(2/5) forces *b*/*a* → {1/5, 3}. The exceptional *m* have density zero by equidistribution of *m*·log₅3. This is correct.
- On dyadic shells there are O(1) pieces. Pieces shorter than *X*^(3/4) are discarded. The remaining pieces have *N*/*Q*^(1/3) ≫ *X*^(1/12), and the tail costs O(1/*X*) per shift. Global joint base-4 normality follows. This is correct.

**Phase 18 citation — correct.** The finite compatibility theorem in [`phase18/summation.md`](../phase18/summation.md#partitioning-the-logarithm) allows rays of distinct primes *p_i* ∤ *b*, insertion positions (*r_i p_i^j* − *a_i*)/*H* and coefficients *c_i*/*p_i^(sj)*.
- Specialize to *b* = 4, *H* = 2, *r_i* = *p_i*, *a_i* = 1, *c_i* = 1/(2*p_i*), *s* = 1 and *p_i* = 3, 5.
- Each term is (1/(2*p*))·*p*^(−j)·4^(−(p^(j+1)−1)/2), which equals *p*^(−(j+1))·2^(−p^(j+1)) for *j* ≥ 0.
- This is exactly α_(2,p), including the initial term. So joint normality of (*S*, *F*) was already a repository theorem, consistent with SY-08.
- The Phase 51 Theorem 3.9(b) premise and conclusion match the note's conditional with *m* = 2.

**Joint prime-twist theorem (§4) — verified.**
- *Case g = 0.* B meets O(1) 5-levels. Pieces of length at least √*N* ≥ *q*^(γ/2) satisfy *Q* ≍ *q*², and *d* + 1 > 4/γ in (2) gives cancellation.
- *Case g ≠ 0.* The phase is 4^n·*R* + (τ−1)·*a_n*/*p* with *a_n* = [2^(2n−p)]_p, because 2*n* − *p* ≥ 1 on *I_p*. The mean square over τ is at most ⌈*N*/*D_p*⌉/*N*, with *D_p* = ord_p(4) ≥ log₄(*p*+1). This tends to zero, and the bound needs nothing about β_n.
- *Conclusion.* For each fixed nonzero frequency the τ-mean square tends to 0. Trigonometric approximation and sandwiching boxes with Haar-null boundaries give convergence in probability to Haar measure on 𝕋³.
- *Conditioning on F.* The F-coordinate belongs to the torus. Each of the 16 conditioned 256-cell tables tends to mass 1/256 per cell, so each conditioned *Q_B* → 1/16 < 1/8. A finite union of 6 × 17 events each of probability 1 − o(1) still has probability 1 − o(1). Conditioning only selects shifts, and the collision lemma holds on any subset.
- So "1 − o(1) of twists pass all six tests, even conditioned on any F two-word" is **correct**, along every admissible sequence of prime windows.
- The note correctly stresses that this says nothing about τ = 1. The same average also holds for *y* = 2/5, which fails {1, 2} everywhere. The twist average is therefore a genuine barrier and not a route to the designated twist.

## 2. *Q_B* criterion and the 2/5 → 13/50 limit — verified

**Supports.** I enumerated V_A = W_A ∪ (W_A − 1) mod 16 by hand. The sizes are 6, 6, 6 for {0,1}, {1,2}, {2,3}; 7 for {0,3}; and 8, 8 for {0,2}, {1,3}. The thresholds are 1/6, 1/7 and 1/8. The verifier checks the sizes [6, 8, 7, 6, 8, 6] in lexicographic order.

**Collision lemma.** The word of *x* is *u* + *v* + *c* mod 16 with *c* ∈ {0, 1}. If no shift is protected, each occupied *v*-column is supported in V_A − *v*. Cauchy–Schwarz then gives Σ_u *n_uv*²/*n_v* ≥ *n_v*/|V_A|, so *Q_B* ≥ 1/|V_A|. The strict inequality *Q_B* < 1/(16 − *P_A*) is therefore sufficient for a protected shift, though not necessary. The finite window (243, 251) shows this: *Q_B* exceeds 1/6 there, yet every protected count is positive.

**Threshold (1) and the common-tail chain.**
- 16η ∈ (0, 1) gives the floor drop exactly when {16*T*} < 16η.
- The bounds 0 < ε_n < 1/(48*q*), *u_n* = ⌊16*c_n*/*q*⌋ (with a margin of 1/(16*q*)), 0 < *t_k* − ε_n and *v*₃(*D_n*) = −3*q* − *m* are all correct.
- The twist-change fraction is at most 16η_n + 1/*p*, because 16*a_n* is invertible mod *p*.
- The chain of tables over *l* < *e_q* < *u* is attained, and ties at interior breakpoints keep the preceding table. `common_tail_scores` implements this exactly, including cut ≤ *l* (decrement), *l* < cut < *u* (crossing) and cut ≥ *u* (never).

**Residue list.** I re-derived three cases by hand.
- *L_q* and *A_q*: the only pole is *j* = *p* in *H_k*, so the residue is −*a_n*.
- *A*_(2q−1): the residue is 2·2^k/3 − *a_n* ≡ *a_n*/3.
- *G_q*: the residue is 2^k·(1/2) − *a_n* ≡ 0.

The verifier checks all heads, including the twelve-node band at *q* = 9, where *p* ∈ (12*t*, 24*t*].

**At *q* = 729, *p* = 733.** *N* = |[367, 732]| = 366. The replay confirms the following.
- **All 733 twists pass 1/6, 1/7 and 1/8**, with `twist_pass_6_7_8=[733, 733, 733]`.
- ⌊10⁶·*Q_B*(1)⌋ = 101777, so *Q_B*(1) ≈ 0.1018 < 0.125.
- The rational common-tail chain has a single table, so the designated table is certified by rational data.
- The fine-bin twist sweep ⌊16*p*{4^n *R*}⌋ + 16(τ−1)*a_n*, divided by *p* and reduced mod 16, is exactly the floor of 16 times the twisted phase. Integer shifts preserve the fractional part, and Python's floor semantics handle τ = 0 correctly.

This is a finite certificate for that window only. It changes no status.

**13/50.** For *y* = 0.(12)₄ repeating = 2/5, θ₀ = 6/15 = 2/5 and θ₁ = 9/15 = 3/5. The words are 6 = 12₄ and 9 = 21₄, and {16θ_i} = θ_i.
- The allowed sums {5, 6, 8, 9} are distinct. In general {*w*₀, *w*₀−1, *w*₁, *w*₁−1} are distinct for all six pairs, because *w*₁ − *w*₀ = 3(*b* − *a*) ∈ {3, 6, 9} is never 0 or ±1 mod 16. Hence *Q_B* ≥ 1/4 on every subinterval.
- On each parity the core phase is uniform: base 16, *v*₃(15) = 1, and the same orbit image as for 4. Given *u*, there is no carry exactly when the fractional part is at most θ_i.
- The column conditionals are therefore θ₀/2, (1−θ₀)/2, θ₁/2, (1−θ₁)/2, which here are 1/5, 3/10, 3/10, 1/5.
- *Q* = (1/4)·Σ(θ_i² + (1−θ_i)²) = (1/4)(26/25) = **13/50**. I confirmed this independently with exact rationals. The verifier's 240-cell midpoint table is exact, because every breakpoint lies on the 1/240 grid.
- The finite values 288444 ppm at *q* = 243 and 267805 ppm at *q* = 729 are consistent with the limit 0.26. They are measurements, not proof.

**Other §1–§2 items.**
- The prime-window count is 2 + 5 + 13 + 31 + 2 = 53, with 6 empty windows (*p* ≥ 3*q* − 4). I checked this by hand.
- The cylinder construction needs 2^(K−s)·*V*/*M* → 0. This holds because *K* − *s* < (231/200)*q* and (231/200)·ln 2 ≈ 0.801 < 0.9.
- The forbidden-class count needs 5(*V*·Σ1/*b* + ω) + 1 < *V* with *V* = 10ω + 2. Both hold.
- The divisibility *D_k*·*H*′ ≡ *D_k*·*H* mod *b*² and the persistence of *v*₃(*Z_q* + 2) both hold.

## 3. Dual-mode replay and independent AST audit — passed

Replay on Windows AMD64 with CPython 3.13.13, run from the repository root:

| Check | `python -I -B` | `python -I -B -O` |
|---|---|---|
| Exit code | 0 | 0 |
| stderr | 0 bytes | 0 bytes |
| stdout | 809 bytes, ASCII, 9 LF, 0 CR | identical (`cmp` and SHA-256 agree) |
| stdout SHA-256 | `e64dd5163e103ff150539f2f3366090cd94823fe6b19db9087fcc64699416c13` | same |
| Wall time | ≈ 27 s | ≈ 29 s |

- **Script SHA-256** `c8b007dfef7b34ab190ecc1754afc3534f8c03d968e3b5ea95075514c4d610a3`, identical before and after replay, and matching the receipt.
- **CRLF vs LF.** The script calls `sys.stdout.reconfigure(encoding="ascii", newline="\n")`, so Windows emits LF. The receipt hash is the LF hash. For reference, a CRLF-converted copy would hash to `ca1e1fbf756046c40a08c343b6078c44824bc972cef8380e23a28509cb2ba650`, which does not match the receipt.
- **Independent AST walk.** I used my own walker, not the script's `audit`.
  - Counts: `Div` 0, `Pow` 0, `Assert` 0, float or complex literals 0.
  - No call to `float`, `complex`, `eval`, `exec`, `__import__`, `open` or any write, unlink or rename method.
  - The only `try` is the mutation self-test.
  - All 24 two-argument `pow` calls have nonnegative exponents, so none can return a float. Every three-argument `pow` is modular.
- **Imports.** `ast`, `sys`, `collections.Counter`, `fractions.Fraction`, `functools.lru_cache`, `itertools.{combinations, product}`, `math.{comb, gcd, isqrt, lcm, prod}` and `pathlib.Path`. All are standard library; `lcm` is unused (N1).
- **No file modification.** The only filesystem access is `Path(__file__).read_text`.
- **Enclosures.** Both are rounded outwards: the Taylor floors lose at most `bits` and the tail is below 1, and the Stoneham floors lose at most `count` and the tail is below 1. `scaled_bin` requires both endpoints to land in the same bin.
- **Counts.** 11200 = 35·4·(16 + 64) mixed differences and 210 = 35·6 binomials. The fiber check `verify_zero_period` over *D*/*p* is a sufficient zero-mean test for mixed conductors. The 60,000-bit enclosure covers 2*n* ≤ 59044 on the largest shared window.
- **Audit gap (N1).** `audit()` would accept `pow(2, -1)`, which returns a float. It is harmless here but worth closing.

## 4. Evidence labels and benchmark hygiene — passed

- The labels *Paper proof*, *Finite certificate*, *Conditional*, *External input* (Hermite, PNT in §2, the optional Vandehey route) and *Open* are kept separate. Finite twist sweeps and digit statistics are presented as finite checks only.
- **OB-12 remains Open.** Its registry entry is unchanged: `known_infinite_occurrence = "Open"`. The third recurrent base-4 digit of ln 2 (W1-L2's T3) remains **Open**. The note says the designated anchored inequality is Open and that the twist and joint-normality results do not evaluate it.
- **No benchmark changes.** The session-start git snapshot shows only untracked Phase 53 files: notes, the candidate paper and scripts. No tracked file under `docs/benchmarks/` or `docs/registry/` is modified, and neither directory mentions Phase 53. I ran no git command; this rests on that snapshot plus a grep.
- The note says that self-review and cross-model review are not independent human peer review. **This review too is cross-provider AI review, not independent human peer review.**

## Required and suggested fixes

1. **(M1)** In item 1 and §3, state plainly what is already known. The qualitative window estimate (2) for *N* ≥ *Q*^γ follows from the **Kernel-verified** AC-04 (`fixed_support_orbit_estimate`, *b* = 4, *c* = 15, [SmoothOrbit.lean:207](../../NormalityChecker/SmoothOrbit.lean#L207)). Global joint normality is the Phase 18 / SY-08 specialization. What W2 adds is the direct second-difference proof, the constant √(5/3) and the Q^(−1/96) rate. Also say that W1-L2's "Open" multi-difference estimate was already available in the repository.
2. **(M2)** Replace "infinitely many zeros of *x* (OB-12)" with "OB-12 (every base-4 digit of ln 2 occurs infinitely often; in particular infinitely many zeros)". Flag the same wording in W1-L2 for its owner.
3. **(M3)** Add a dependency line covering two inputs. The first is the bound 0 < *L_q* − *x* < 32/(115(*q*+1)9^q) for all *m*. Only *m* ≤ 6 is replayed here. My numeric check of the normalized ratio for *q* = 3, 9, 27, 81 gives 0.2396, 0.2760, 0.2769 and 0.2757, all below 32/115 ≈ 0.27826, and the ratio tends to 0.275. The second is W1-L1's band rule that every prime in (*q*/10, *q*] has a simple pole in all five packet denominators. Both are proved in W1-L1 and are covered by R1, not by this note.
4. **(N1–N5)** Drop the unused `lcm`. Reject two-argument `pow` with a negative exponent in `audit()`. Reword "all checked head differences persist" as an identity check. Rename the 5-adic exponent so ℓ is not overloaded. Tag the PNT use in §4. Optionally upgrade the global joint-normality label to *Lean-supported paper proof*.

None of these fixes changes a theorem, a finite certificate or a benchmark status.
