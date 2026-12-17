# Phase 66 · L/P — log 2 (base 4) and π (base 16): actual sums, zero error, mode switching, orbit vs measure

Author: research sub-agent (Sonnet 5.5), 13 Dec 2026. Standalone note; no repository change, commit, push or delegate.
Base read: `5a7a92ca` (Phase 65 receipt; math tree `3d6cdd17`): `notes/phase65/w1-lp-ln2-pi-neon.md`, `w2-ex-wlp-astra.md` header, Brief §4 L/P, Apps. A–B.
All "AI review" below is internal; it is not independent human peer review.

## 0. Bottom line

* **No proof of D⁻<1 (or D⁺<1) for log 2 or π, and no proof of positive upper density for the actual increments.** The target is open exactly where Phase 65 left it. I did not find a new arithmetic inequality that sees positive density.
* **Zero-error criterion (GF-563, Thm 1, (1.2″)) survives re-derivation and an independent exact brute-force test** (2,400 orbits, no violation; §1). The mode-switching and limit step is correct.
* **New in this note (all Paper proof, short):** (i) a trichotomy that isolates the *only* open case as *single-mode condensation* (§2), with an explicit quantitative gap `1−D⁻ ≥ 1/(b+1)` (4/5, 16/17 for D⁻) whenever some cut has no majority symbol; (ii) the precise orbit-versus-measure statement and what it forbids (§3); (iii) a rigorous obstruction for "irrationality-measure + finite exact data" proofs, using a numerical-exponent-3 control (§4); (iv) why the e-method (first repeats / same-lag) cannot transfer to log 2 or π (§5); (v) the exact Taylor head/tail form for log 2 in base 4 and the next unproved implication (§6).
* **Benchmark diff: none.** Nothing here is a registered result or published theorem about BC-08/BC-09.

Evidence labels used: *Paper proof* (here, unreviewed), *Finite certificate / measurement* (computations), *External input* (recalled citations, not rechecked in this session), *Open*.

## 1. Zero-error inequality: re-check

Setting (Phase 65): even `b`, `R_i=⌊b^i x+½⌋`, `Δ_i=R_{i+1}−bR_i`, `H_b={h∈ℤ:|h|<(b−1)/2}` (b−1 modes, fixed points `h/(b−1)`, clearance ≥ `1/(2(b−1))` from ±½), `a_h(N)=#{i<N:Δ_i≠h}/N`, `m(N)=min_h a_h(N)`, `W_N=N(1−D_N)=min over closed arcs (misses + N·length)`.

Claim ((1.2″), N ≥ 2): `1−D_N ≥ min(1/(2b²), m(N))`.

**Proof re-read (matches Phase 65, no gap found).** If `W_N<N/(2b²)` (so `ℓ<1/(2b²)`):
1. No good pair (adjacent hits) ⇒ misses ≥ ⌊N/2⌋ ⇒ `W_N ≥ ⌊N/2⌋ ≥ N/(2b²)` for N ≥ 2 (N=2,3 checked: M<3/8 ⇒ M=0 but then every i is a hit, contradiction). So a good pair exists.
2. All good pairs share one integer η (window width `(b+1)ℓ<1`); write η=h*+(b−1)q, h*∈H_b. Every hit satisfies `b^i x−(k_i+q)=h*/(b−1)+δ_i`, `|δ_i|≤bℓ/(b−1)`, and `|bδ_i|<1/(2(b−1))`, so both `R_i=k_i+q` and `R_{i+1}=bR_i+h*` hold strictly inside the rounding cell, for **every** hit (including i=N−1 and hits followed by a miss). Hence `#{i<N:Δ_i≠h*} ≤ M ≤ W_N`, i.e. `m(N) ≤ a_{h*}(N) ≤ W_N/N`. ∎
Because the cell inclusions are strict, any tie rule works (ties occur at most once for even b).

**Limit step.** (a) `a_{h₁}+a_{h₂}≥1` for h₁≠h₂ (disjoint events). (b) Jump law: `a_{h₁}(N)<½` and `a_{h₂}(N+1)<½` (h₁≠h₂) would force `n_{h₁}(N)+n_{h₂}(N+1) ≥ ⌊N/2⌋+⌊(N+1)/2⌋+2 = N+2 > N+1`, so a leader with share <½ cannot change in one step. (c) Hence if `m<½` on `[N₀,∞)` the argmin is constant `h*` there and `sup_{N≥N₀} m = sup a_{h*}`; so `limsup m ≥ min(½, min_h limsup a_h)`. Combined with (1.2″) and (1.2′): `1−D⁻ ≥ max(min(1/(2b²),α⁺), min(1/(b+1),α⁺/2))`, `α⁺=min_h limsup a_h`. Endpoint cases: Δ=±b/2 is a mismatch for every mode and never repeats with the same sign; no extra case.

**Finite certificate (mine, independent).** Exact Fractions, orbits of random rationals `P/q` (q ≤ 60), sparse perturbations of fixed points `h/(b−1)` by `≤4` terms `c·b^{-s}` (s ≤ 30), and random 12-digit points; `W_N` computed exactly by enumerating cyclic windows `j` of sorted points, cost `(N−j)+N·span` (span measured as `p[k]−p[s]` or `p[k−n]+1−p[s]`; a first draft of mine mishandled duplicate points and falsely reported a violation, which I traced to that bug, not to the inequality). Result: `b=2,4,6,16`, 600 orbits each, `N ≤ 48`, **no violation**; minimum `(1−D_N)/min(1/(2b²),m(N))` = 1.0 (b=2,4, equality attained), 1.6 (b=6), 11.4 (b=16). This checks the inequality; it proves nothing asymptotic.

## 2. Mode switching: a trichotomy that isolates the open case

Call `N` a *switch* if `m(N)<½` at N and N+1 with different leaders — impossible by (b). So at any change of argmin, `max(m(N),m(N+1)) ≥ ½`.

**Proposition S (Paper proof).** Let b ≥ 4 even, x real. Exactly one of:
* **(T1)** `m(N) ≥ ½` for infinitely many N (includes infinitely many leader changes). Then `1−D⁻(x;b) ≥ min(1/(b+1), ¼) = 1/(b+1)`; so `D⁻ ≤ b/(b+1)` (4/5 for log 2, 16/17 for π). Proof: (1.2′) gives `1−D_N ≥ min(1/(b+1),(m(N)−2/N)/2)` at those N.
* **(T2)** `m<½` eventually, leader eventually constant `h*`, `limsup a_{h*}=:α>0`. Then `1−D⁻ ≥ min(1/(2b²),α)`.
* **(T3)** leader eventually constant and `a_{h*}(N)→0`. Then `D⁻=1`, `{b^i x}` empirical measures → δ_{h*/(b−1)}.

So **mode switching is never an obstacle for D⁻**: switching or any cut without a majority symbol is already a *quantitative* win. The whole D⁻ problem is the exclusion of **T3 = single-mode condensation**. (For D⁺<1 one needs `liminf a_h>0` for all h, a strictly stronger statement; the factorial-block witness of Prop 1.2 shows (T1) alone cannot give it.)

Sufficient concrete targets, in decreasing strength of what is shown: (A) infinitely many N at which no symbol of H has frequency >½ in `Δ_0..Δ_{N−1}` (gives a *numerical* gap); (B) for each h, `limsup` of `#{i<N:Δ_i≠h}/N` >0.

**Finite measurement (not evidence of a theorem).** Exact integer rounding from mpmath at 60k/120k bits, min clearance to ℤ+½ ≈ 2⁻¹⁴ over N=12000 rows.
log 2, b=4: `m(N)=0.715, 0.735, 0.734, 0.748` at N=256, 1024, 4096, 12000 (T1 regime throughout; leaders −1,1,1,−1; symbol frequencies of {−1,0,1} at N=12000: 0.252, 0.248, 0.252; |Δ|=2 fraction 0.249).
π, b=16: `m(N)=0.906, 0.927, 0.933, 0.934`; top mode frequency 0.066 (uniform would be 1/16=0.0625; |Δ|=8 fraction 0.061).
These agree with Phase 65 tables; they are finite measurements only.

## 3. Single orbit versus invariant measure (what is and is not transferable)

Let `μ_N=N⁻¹Σ_{i<N}δ_{b^i x mod 1}` and Λ(x) its set of weak-* limit points.

* Λ is nonempty, compact, **connected** (`‖μ_{N+1}−μ_N‖_{TV} ≤ 2/(N+1)`), and consists of ×b-invariant probability measures. *Paper proof (standard).*
* `D_N→1` along a subsequence iff the corresponding limit is a Dirac mass; invariance forces the point to be one of the b−1 fixed points `j/(b−1)`, which are exactly the mode centers by the clearance bound. Hence: **D⁻<1 ⇔ Λ(x) is not a single Dirac**; **D⁺<1 ⇔ Λ(x) contains no Dirac.** (Equivalent to T1–T3 above and to Thm 1(5); I rederived it independently of the arc argument, using that a Dirac in the limit forces `a_h→0` along the subsequence by the clearance bound.)
* **No-go from the measure side.** `Inv_b` is convex with the b−1 fixed-point Diracs as extreme points. Every nonempty compact connected subset of `Inv_b` should be Λ(x) for some x (Sigmund's specification-property theorem for ×b; **External input, recalled, not re-verified**). Concretely the sparse and factorial-block examples already realise Λ={δ_p} (D⁻=D⁺=1) and Λ=segment [δ_p,δ_q] (D⁻<1, D⁺=1). So any argument whose only hypothesis on the actual orbit is "its limit measure is invariant / ergodic-decomposable / connected / has the positive-parity frontier of Phase 65" **cannot** separate log 2, π from a point with D=1. This is BA-294 in measure language, now stated as a necessary condition on any proof: it must use a property of the *orbit* (exact arithmetic of the sum) that is not shared by all connected compact subsets of `Inv_b`.
* **What does transfer.** The Phase 65 parity/orbit-to-measure transfer (orbit frontier = invariant frontier in even bases) is an extremal statement and does not give a lower bound for a particular orbit. Positive parity contrast of an orbit does not imply positive-density increments. I found no implication from the measure frontier to T1–T2.

## 4. Rigorous obstruction for "exponent + finite exact data" arguments

**Claim O (Paper proof modulo one recalled External input).** Fix b ≥ 2 even, any prescribed finite prefix length N₀ and any finite list of certified rows. Let `y_d=Σ_{m≥1} b^{-d^m}` with d=3. Then (i) y_d is irrational and, as recalled from Mahler-type/Bundschuh–Bugeaud results, has irrationality exponent exactly d=3 (**External input; not rechecked here**, any exponent ≤3.57 would do), strictly below the published `μ(log 2)<3.5746` and `μ(π)≤7.103` quotes used for Phase 65 rates; (ii) its non-fixed-point increments `Δ_i≠0` occur only within O(1) steps after each `i=d^m`, so `#{i<N:Δ_i≠0}=O(log N)` and **D(y_d;b)→1** (T3, h=0); (iii) the finite log N lower bound `V_h(N,1) ≥ c log N` that the irrationality exponent supplies is satisfied by y_d (exceptions number `Θ(log N)`, a constant multiple of `log_3 N`; I did not compute the constant against `0.793 ln N`).
Splicing: replace the first N₀ digits (and hence all rows `R_0…R_{N₀}` and all anchors) by those of log 2 or π; the tail is the sparse sequence. All finite certificates, all exactness checks at corresponding positions, and all irrationality-exponent inputs of the same size hold, and D=1.

**Consequence.** Any D⁻<1 (or positive-density) proof for log 2 or π must use *infinitely many independent exact relations at all scales* (an actual sequence of linear forms, Padé/hypergeometric structure, or a recurrence) and not only (a) the exponent, (b) finitely many anchored rows, (c) heads at "corresponding positions" without a coupling between different scales, (d) Baker linear independence over Q̄ (which Phase 65 already notes is not algebraic independence), (e) the joint-window counterexample of `w2-ex-wlp-astra.md` (sparse pair simultaneously in bases 4 and 16; joint spanning, vanishing adjustments and sublinear occurrence counts coexist with D→1) or BA-305. This does not rule out the true statement; it fixes what the missing ingredient must be.

## 5. Why the Euler repeat/same-lag route does not carry over

For e the same-lag argument rests on `‖qe‖ > 1/(32 log₂q+120)·q⁻¹` (essentially μ=2 with a log). For q=b^j−b^i a match of length L gives `‖qx‖<b^{-L}`, so
`L(i,j) ≤ (μ₀−1)j + O(1)` where `‖qx‖ ≫ q^{−(μ₀−1)}`.
* e: `L<j+log_b(32 j log₂b+120)` (Appendix A, (3)): sharp enough to be beaten by Appendix A3.
* log 2: with `μ₀=3.5746`, `L ≤ 2.5746 j`; π: `L ≤ 6.1032 j`. A repeat of the whole word at lag `j−i` of length up to `2.57j` is allowed, and overlapping copies (Appendix A3) require `L≥ j+…` to apply the overlap trick. **No exclusion at all of long constant-Δ windows below about 2.57 i.** Even μ₀=2+ε would only give `L ≤ (1+ε)i`.
* The run-length version (B1): density-one mode means arbitrarily long constant runs; the exponent allows runs of length `<(μ₀−1)i` at position i, so only O(log N) exceptions are forced (this is exactly the 0.793 ln N of GF-72).
Thus Appendix A/B transfer would need `μ(log 2),μ(π)` essentially 2 — currently unavailable — or a Padé-type *pair* structure (two adjacent approximants with controlled common numerator) that for log 2 exists only at heights `q_n≈e^{… n}` (growth of lcm(1..n)), not at the scales b^i.

## 6. The actual sums: exact heads and the first unproved implication

**log 2, base 4, Taylor.** `4^i log 2 = Σ_{k≤2i} 2^{2i−k}/k + τ_i`, `τ_i=Σ_{j≥1}2^{−j}/(2i+j)∈(1/(2i+2),1/(2i+1))`. (I checked the bracket for `1≤i<200` with mpmath at 4000 bits.) Write `H_i=Σ_{k≤2i}2^{2i−k}/k ∈ ℚ` (denominator | lcm(1..2i)·2^{…}); then `{4^i log 2}={H_i}+τ_i` mod 1 up to one carry. `Δ_i` is **zero-error determined** by `{H_i}` and the known tail interval except when `{H_i}+τ_i` lies within `1/(2i+1)` of ½ mod 1 (finite certificate: min clearance seen ≈ 2⁻¹⁴ for i ≤ 12000; no case computed here needed more than the head).
Recurrence (exact): `S_{n+1} ≡ 2S_n+1/(n+1) (mod 1)` for `S_n=Σ_{k≤n}(2^{n−k} mod k)/k` — the doubling map with a deterministic forcing term `1/(n+1)`. For `Δ_i` with b=4 take `n=2i`.
**π, base 16.** BBP gives the same shape (`16^i π = Σ_{k≤i}16^{i−k}(…)/(8k+j)+tail`), but the same modular-residue structure.

**Needed implication (Open).** Show for each fixed h that `‖4^i log 2−h/3‖ ≥ ε` (equivalently `Δ_i≠h`) for a positive upper density of i, i.e. that `Σ_{k≤2i}(2^{2i−k} mod k)/k` is not eventually near the finite set `{h/3}` in density. All known inputs fix the contribution of O(1) scales (Fermat on primes: `2^{n−p}≡2^{n−1} mod p`), but a bound of the sum modulo 1 needs equidistribution of ≈ n/log n independent-looking residues — an exponential-sum statement on `(2^n mod k)_k` for k up to ~n. This is a real sub-goal and is genuinely different from "digits of log 2": it is a statement about the multiplicative order structure of 2 modulo all `k ≤ n`, and there is no known cancellation. Two exact representations (Taylor vs `atanh(1/3)` with `m≈0.63 i` terms of denominators `(2j+1)3^{2j+1}`) give two *different* residue sums for the same real; their difference is a congruence modulo 1 with error `O(1/i)`, not a new constraint (tautology). A genuine new constraint would require evaluating `Σ` at *two different i* simultaneously (shift relation, Appendix-C style) and an input beyond Baker; I did not find one.

## 7. Verdict table

| Item | Verdict | Label |
|---|---|---|
| Zero-error (1.2″) and the limsup/limit step | Confirmed by re-derivation + exact test on 2,400 orbits (b=2,4,6,16) | Paper proof + Finite certificate |
| Switching / connectedness | Resolved: switching ⇒ `1−D⁻≥1/(b+1)`; open case is T3 only | Paper proof |
| Orbit vs measure | D⁻<1 ⇔ Λ≠single Dirac; D⁺<1 ⇔ no Dirac; measure data alone cannot decide (Sigmund-type realisation) | Paper proof + External input |
| Obstruction for exponent+finite-data proofs | Explicit splice control y₃ with exponent 3 and D=1 | Paper proof + External input (exponent of `Σb^{−3^m}`) |
| Transfer of Euler first-repeat method | Blocked by μ>3 for log 2 and π | Paper proof |
| D⁻(log 2;4)<1, D⁻(π;16)<1; positive-density increments | **Open** | Open |
| Benchmark change | **None** | — |

## 8. Next moves (priority)

1. Find a *scale-coupled* arithmetic constraint for log 2: use `p_n/q_n` Padé/hypergeometric approximants with `q_n=lcm(1..n)^{…}`, pair `n,n+1`, and test whether runs with constant Δ=h at positions of height ~q_n force a coincidence like the Euler `q=gQ_t` mechanism; the Phase 65 e-method needs `μ=2`, so the analogue must replace `‖qx‖` by the *actual* two-column linear form with factorial denominators, not the exponent.
2. Attack (A) of §2 (a cut with no majority symbol): by Prop S this suffices for a numerical gap, and is much weaker than normality; failure of (A) means a *persistent strict majority* of one increment value — look for a structure forcing it to fail (e.g. a second base: majority in base 4 is invariant under the Δ→base-2 factor map; test consistency of the two majorities).
3. Check the splice control for rigor (the exponent of `Σb^{−3^m}`; a self-contained proof of exponent ≤3.5 for the spliced y would make §4 fully internal).
4. Exchange with D: the orbit-to-measure remark in §3 needs only a one-line statement in the registry (D⁻/D⁺ ⇔ Λ conditions) — no new theorem.

## 9. Reproducibility

Check script (exact Fractions): enumerate `Δ_i=R_{i+1}−bR_i` for `x` rational (or constructed), points `pts_i={b^i x}`, `W_N=min_{s,j≥1}[(N−j)+N·span(s,j)]` with `span=p[k]−p[s]` if `k<n` else `p[k−n]+1−p[s]`, `k=s+j−1`, plus `W_N≤N` (j=0); verify `W_N/N ≥ min(1/(2b²), min_h #{Δ_i≠h}/N)` for N ≥ 2. Actual increments: mpmath, 60k bits (log 2) / 120k bits (π), `floor(b^i x+½)`. Scripts were run once in the session scratchpad (`local-scratch`, `act.py`); outputs not hashed; not run under `-O`; not independently regenerated. These are exploratory checks, not a verification receipt.
