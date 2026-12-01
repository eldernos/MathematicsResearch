# Phase 36 Wave II R3: adversarial audit of `W1-E-Sol` and `W1-FG-Sol`

Reviewer: Claude Sonnet 5.5 (cross-provider review of GPT-authored Wave I notes). Baseline commit `9b5617d`. This is cross-model review, not independent human peer review. No registry entry, benchmark status or README claim is changed or implied by this report.

Audited files: `notes/phase36/w1-log2-analytic-sol.md` (E), `notes/phase36/w1-classical-efg-sol.md` (F, G), `scripts/phase36_log2_analytic_sol.py`, `scripts/phase36_classical_efg_sol.py`. Inherited text read in full: `notes/phase35/classical-intersections.md`, `notes/phase34/log-two.md`, `notes/phase34/factorial-coupling.md`, `notes/phase34/classical.md`, plus `notes/phase34/information-transfer.md` (packet rules), `notes/phase33/pi-quadratics.md` (GF-129 passage), `docs/registry/CR.toml` (CR-07) and the theorem list of `NormalityChecker/OrderedTail.lean`. Not re-read: GF-72/88/91/100/138/153/175 sources in Phases 28–33 (accepted as inherited), and no Lean build was run.

## Verdict

**No Critical finding.** Every headline theorem I could re-derive follows from its stated inputs. Two **Moderate** items (one false displayed identity caused by an index shift, one compressed proof for the new non-dividing F2 radix pair) and several **Minor** items need repair before any of this is cited. Nothing found changes an evidence label except that the F2 unconditional claim should stay "Paper proof" only after the repair in M2.

| ID | Sev. | Location | One line |
|----|------|----------|----------|
| M1 | Moderate | FG §G3, displayed product identity | Index off by one: with the stated `y_n={2^nα}` the O(1) claim is false; fixed form verified numerically |
| M2 | Moderate | FG §F2 | The (b^r, b^s) transfer proof is a sketch; its unconditional lemmas are not replayed |
| m1 | Minor | E §1, E abstract | "improves constants" is numerically 10⁻⁶; the real content is the D-range |
| m2 | Minor | E §1 | Margins are razor thin and unstated |
| m3 | Minor | E §3 | Packet-length and offset bookkeeping is ambiguous; ceiling gain is 6.5·10⁻⁴ |
| m4 | Minor | E §5 | "denominator O_M(n)" wording; claim is about size of the integer |
| m5 | Minor | FG §F1/G4 | Sloppy periodicity wording; prime lists are not maximal (checked extensions) |
| m6 | Minor | FG §G4 BC-44 | Bound `6` is loose (true value ≤ 2 numerically); provenance of "exponent 3" not checked |
| m7 | Minor | both | Replays ran on local Windows Python, not Hail |

## What I verified (by mandate item)

### E1 signed Taylor visits and three-packet rule

- Conversion `D_N ≤ max(31/32, 1−3V/(2N)+O(1/N))`: re-derived. Excess >31/32 forces arc length <1/32; two consecutive phases in the arc put the arc within 2λ<1/16 of 0; GF-88's `1/8<R_n` puts every visit in (1/8,1/2), and its predecessor in (1/16,1/4)∪(9/16,3/4); a run has ≤2 visits (a third needs y<1/8); distinct run predecessors are non-visits. So ≥3 outside-arc sites per 2 visits. Sharpness example (mass at 0 plus the 1/7 cycle) checks.
- Interpolation `δ/(2−δ)` and the threshold: `4/(3.0002)=2/15001` exactly; replay margin `1.33405·10⁻⁴ > 1.33324·10⁻⁴`.
- Three-packet rule: with ρ=log₉2 and J edge z=1−ρ+v, I recomputed the mark orbit: C-returns at `3ρ+v` (4 shifts) then `6ρ−1+v` (3 shifts), the cut for a 3-step return is `2−4ρ=0.738`, and J lies below it. Reading the packet convention of `information-transfer.md` (cut at C edges; phase at the cut starts with the previous packet's final bit), the pattern is packets `01,00,01` with lengths `4,3` after the edge, giving digits `1 0000 001`, a 1 at 0-based offset 7, phase ≥129/256, and `H(z₀)=9^v/2<129/256 ⇔ v<log₉(129/128)`. Phase <3/4<a. Group disjointness holds because the next two marks are 0.946+v and 0.893+v, outside J. Count factors 5/8 per triple, prefactor 5 (Σ(4/5)^t), bad-packet cost `5·(8/5)·8=64=2⁶` all re-derived; `log(8/5)=log(4/3)+log(6/5)` gives the stated entropy bound. The triple was not already excluded by the Phase 35 rules, so the extra saving is genuine.
- Comparison with Track E (`w1-log2-creative-sonnet.md`): the moving-hole subshift `y_n<H(z_n)` forbids this pattern directly (phase ≥129/256 > H), so the rule is consistent with it. New ceiling `0.210726−0.000646=0.210080` nats. Track E's exploratory outer relaxation gave ≈0.2100 down to ≈0.2097, and its rigorous floor is 0.176539, so there is no conflict; the new rigorous rule has recovered almost all of the packet-level gap and at most ~4·10⁻⁴ nats (0.2%) remains above the exploratory estimate. Worth stating in the note.

### E2 opposite-sign same-prime forms

- Identity and signs: `2^{M₀}ΦA=[u^c](2+u)^a(−1−u)^b` re-derived (substitution u→u/2 from `Σ(−1)^jC(b,j)C(a+j,c)2^j=[u^c](1+u)^a(−1−2u)^b`); all coefficients of `(2+u)^a(1+u)^b` are positive, so sign `(−1)^b`, nonzero. Error sign `(−1)^{c−b}`, so the two forms straddle 2ⁿx strictly. If both cleared integers vanished for one (j,D) the two distinct approximants would both equal j/(D2^{n−M₀}); contradiction. This does remove the need for p∤D.
- Size bookkeeping: α and γ re-derived from `ln D+(n−M₀)ln2+ln L_p+ln I−lnΦ`; the same α,γ as Phase 35. Independent finite-p check (p=1009, 2003, both forms): g_A≈1.3195, g_I≈1.2352, Δ≈0.344, γ_est≈1.80, α_est≈0.753, converging to 1.3212, 1.2329, 0.3502, 1.7977, 0.7564 at rate O(log p/p). Prime window: `M₀<n ⇔ (1+ε)(1+σ)ln2<4α`.
- Exact margins from the replay objects: `4α−(1+3.365)ln2=3.2·10⁻⁵`, `2.376664−γ/α=4.3·10⁻⁷`, and the largest admissible D-exponent is 3.36505, so 3.365 is essentially the limit of the method. `1+1.01·2.376664=3.40043064<3.400431` also holds.
- Direct brute force (my script): for p=101,149, 800 random (n,D) including D=p·k, p²·k and powers of 2, whenever both cleared remainders are <1/2 at least one cleared integer is nonzero and `‖D2ⁿln2‖≥1/(2L_p|A|)` for that form. No violation.
- Digit consequence: `t<c_*(n+d)`, the mismatch index `Kn+c_*d+1`, iteration in the coordinate `n+d+1/c_*` (exact algebra), and the threshold `η<1/[K(1+1/3.365)]` re-derived. Complexity claim: windows `⌈T/4.365⌉≤n≤T` give pairwise distinct words (need `d≤3.365n`, which follows from `n≥T/4.365`), count `≈T·3.365/4.365=0.32435L>0.324L`. Correct.

### E3 fixed CR-07 tails

- `x=Σ_{3∤m}T_m`, retained support `n−O_M(log n)`: correct. Prime band proof (`p>M`, `p²>n`, `s≤H<p`, Fermat `2^{ps}≡2^s`, finitely many bad primes from numerators of `Σ_{s≤N}2^{−s}/s`, N≤H) is correct and uniform in n. The replay's residue and exact-pole check passes for n=504.
- Natural boundary: for `ξ` of order `3^a`, the `k≥a` terms of `Σ_m Σ_k z^{m3^k}` are real positive along the radius and diverge; `z/(1−z)` stays bounded; roots of order `3^a` are dense. Needs `M≥1` (stated). Correct.
- Grid bound: the CR-07 theorem states that every finite partial sum `Σ_{m≤K,3∤m}T_m` is normal in base 2 (Lean, `docs/registry/CR.toml`), which is exactly the input needed (`qS` normal, so `{q2ⁿS}` is uniformly distributed). Correct.

### F1–F3

- Antiperiodicity: `T(−c)JT(c)=J`, the coefficient list `4k+2` (k=0..M−1) is antipalindromic mod odd M with middle 0, so the product is J, which negates `(D₀,D₋₁)=(1,−1)`. E and C follow by `E_k=2kD_k+C_{k−1}`, `2C_{k−1}=D_k+D_{k−1}`. Powers of 2: induction `S(a)` ("2^a consecutive matrices multiply to I mod 2^a") closes because matrices 2^{a} apart agree mod 2^{a+1} and `(I+2^aX)²≡I`. Verified also numerically for odd M=9,15,21,25,27,33,45,49,63,75,81,99 beyond the replay's list.
- The `1/(3m²bⁿ…)` extension to a radix with at least one of 2,3,5: D_k is a unit mod each of 2,3,5; if the reduced denominator is a D_k then `q | mbⁿ/p^{nv_p(b)}`, so `q≤mbⁿp^{−nv}` and `c/(q²log 2q)` absorbs `p^{2nv}` since `log(2q)=O(n)`; quotient-1 convergents give `1/(3q²)`; non-convergents Legendre. Correct.
- F2 conditional formula: `d(t)=H^{(r)}_{i−1}−H^{(s)}_{i−1}=s−r+(t mod s)−(t mod r)` (algebra checked, and asserted in the replay), group offset `h≡−d (mod s)`, equidistribution of `t mod lcm` from Diaconis. The replay asserts the exact pair list on translated packets for (2,2,3),(2,2,5),(2,3,4),(2,3,2),(3,2,3), 555 stages. Reported counts in the note all match the replay output.
- F3: collision asymptotic `1−Q≈2p`, and the explicit `≫L²` construction (gaps `a` or `a+1` on a block of indices, `a∈[2L/3,3L/4]`, neighbours outside the window since `2a≥L`) are correct.

### G1–G2

- BBP and Apéry erasure: translation `Wi/H` with `gcd(W,H)=1` preserves denominators (depth 1 at BBP primes with one forbidden class each; depth 3 at Apéry primes with none), preserves all valuations at 2 (`4(j−1)+v₂(W)>v₂(j)`), and `log H` beats `J·log 16` (0.25M vs 0.087M for Apéry; ½m vs 0.173m for BBP).
- Apéry mod 2^t step law: term index `j=a2^{k−d}`, `δ=3d+1−s₂(a)≥2d`, terms with `d>⌊(t−1)/2⌋` vanish mod 2^t, and `C(2j)/C(j)≡1 (mod 2^{2v₂(j)+3})` for even j. I re-derived the pairing `1+8j²/[x(2j−x)]` and checked the congruence for all even `j<3000` by machine, including sharpness (valuation of the difference is exactly `2v₂(j)+3`). The replay confirms 12,036 shell residues and 1,602 difference residues. `2(k−d)+3+δ≥2k+3≥t` closes the induction on doubling j.

### G3 quadratics

- Weight bounds: `sin(πz/2)≥z` so `W≥0`, `W≥0.3` on [1/8,7/8], `W≪‖y‖`. The cover claim (every y in [1/4,3/4] has y or 2y mod 1 in the ground interval) holds for all three intervals; the geometric sum per excursion gives `ΣW≤c₂(R+1)`. The equivalence criterion and the role of the terminal sine (only non-positive, bounded below on a sub-sequence just before visits) are correct.
- Return law `2^G d=1+εz'` and `G=−log₂(J/2ⁿ)+log₂((√c+v/2ⁿ)(1+εz'))` re-derived; the signed-block congruence is trivial from the Phase 35 identity.
- Sign-specific gaps: proof is prose-only; the replay checked 1,307 cases (372/436/499) to shift 4096, consistent. See M1 for the identity defect.

### G4

- **BC-17 (1/e):** `1/e=[0;2,1,2,1,1,4,…]`, the denominators before the quotients `>1` are `A_k=P_{3k−2}(e)` (A₀=1, A₁=3). `A_{k+1}=(4k+2)A_k+A_{k−1}` with backward state (1,1), which the antipalindromic product fixes, so `A` is periodic with step M mod odd M. Zero-free in the first p terms (hence for all k) for p=2,5,7,11,13; p=3 correctly excluded (3|A₁). Remaining steps as in F1. Correct. I additionally found zero-free primes 17,23,29,31,37,47,53,59,61,67,73,79,89,97 (m5).
- **BC-18 (e²):** the paired factorial theorem inherits F2 and replaces the Euler bound by `μ(e²)=2`. The proxy `u_i^{(2)}` is a strict upper tail bound with ratio →1. The integral proof of `μ(e²)=2` is correct: `P_j=t^j(2−t)^j/j!`, integer endpoint derivatives, all terms of `B_j` share sign `(−1)^j`, forms alternate sides, `0<I_j≤2e²/j!`, `j!>36q` gives error `≥1/(2q|A|)`, Stirling `|A|≤q^{1+o(1)}`. Correct. The replacement `(2+η)u+O_η(1)` correctly weakens the count to `(1−o(1))log₂N`.
- **BC-44 (Cahen):** every sub-claim holds.
  - `D_k=∏_{i<k,k−i odd}s_i` is the reduced denominator: formula replayed here for k≤16 (the note replays k≤12).
  - Pairwise coprimality of the `s_i` holds, so each prime of b divides at most one `s_i` and `H_b` is a finite product.
  - `D_kD_{k+1}=∏_{i≤k}s_i=s_{k+1}−1`: the two index sets `{k−1,k−3,…}` and `{k,k−2,…}` partition `{0,…,k}`.
  - `|C−C_k|<1/(s_{k+1}−1)` (alternating, strictly decreasing).
  - `R_kR_{k−1}=(s_{k+1}−1)/(s_k−1)²=s_k/(s_k−1)`; bound `D_{k+1}<6D_k²` holds, and numerically `R_k≤2` for k≤15.
  - Choice of k: needs only `D_k≤8H²X` (k≥1 and the previous index failed) and `D_k²>D_{k+1}/6>(4/3)H²X`; the b-coprime part of `D_k` exceeds `√X≥m`, so it cannot divide m, so `a/X≠C_k`; then `|C−a/X|≥1/(D_kX)−1/(D_kD_{k+1})>1/(2D_kX)≥1/(16H²X²)`.
  - Independent brute force over `m≤b^n` (b=2,3,5,6,7,10,43, up to n=8 or m≤3000): minimum of `X²|C−a/X|` always exceeds `1/(16H_b²)` (e.g. b=43: 0.0051 vs 3.4·10⁻⁵).

  **Airtight.** The constant-run and period-d corollaries follow as stated.

## Findings and exact repairs

### M1 (Moderate): G3 product identity has an index shift

Where: `w1-classical-efg-sol.md`, G3, the display "Σ_{n=1}^N log₂(J_n/2ⁿ)=N log₂√c−Σ_{n=1}^N W(y_n)+log₂|sin(πy_{N+1})|+O_c(1)", inherited from `notes/phase33/pi-quadratics.md` (GF-129).

Defect: the note defines `y_n={2ⁿα}`, `z_n=2y_n−1`, `J_n=|v_n²−c4ⁿ|` with `v_n` the nearest odd integer to `√c·2ⁿ`. But `|v_n−2ⁿα|=|2y_{n−1}−1|`, because the nearest odd integer to `2ⁿα` is `2⌊2^{n−1}α⌋+1`. So `z_n=2ⁿα−v_n` equals `2y_{n−1}−1`, not `2y_n−1` (the two requirements in GF-129 are inconsistent as written, and so is the identity). Then `sin(πd_n/2)=|cos(π2^{n−1}α)|`, not `|cos(π2ⁿα)|`.

Evidence (mpmath, 800–1200 digits, N≤600): with the displayed indices the residual is not O(1); it equals ≈−log₂‖y_{N+1}‖−0.5 (up to 8.3 at N=600, c=8; 64 of 640 values exceed 3). With the shifted form
`Σ_{n=1}^N log₂(J_n/2ⁿ)=N log₂√c−Σ_{n=0}^{N−1}W(y_n)+log₂|sin πy_N|+O_c(1)` the residual stays in a window of width below 0.08 (c=8: 0.856–0.876; c=12: −0.055…0.017; c=5: 0.595–0.653).

Consequences: the equivalence criterion (positive lower density of ground visits ⇔ strict limsup gap) and the Ridout statement are unaffected, since an index shift changes `R(N)` by ≤1 and the terminal term is still non-positive and bounded below just before a visit. Only the displayed formula and its "O_c(1)" are wrong.

Repair: either (a) define `y_n:={2^{n−1}α}` throughout G3 (so `z_n=2y_n−1=2ⁿα−v_n`) and say the ground visits are in this convention, or (b) keep `y_n={2ⁿα}` and replace the display by the shifted form above. Apply the same correction to GF-129. Add the two-line check to `scripts/phase36_classical_efg_sol.py`: assert `max-min` of the residual over N≤600 is below 0.5 for each c.

### M2 (Moderate): F2 transfer from (b,b^r) to (b^r,b^s) is only sketched

What I could re-derive (and found sound): `H^{(v)}=t−v−(t mod v)`; `H^{(r)}−H^{(s)}=s−r+(t mod s)−(t mod r)≥s−2r+1≥1`, a positive multiple of g, which is exactly where `s≥2r` is used; overlap of the two blocks has length →∞; an unmarked stage has period r and s in base b on the overlap, so Fine–Wilf (length ≥r+s−g) gives period g, hence a single constant β=b^g digit on the union; the scaled insertion at the shared place is below β⁻¹ because `r+(t mod r)≥g`.

What remains unproved in the text and is not replayed:

1. "In three consecutive zero blocks the first two true blocks must therefore end in 1 … The second block's terminal 1 makes the true prefix at the first endpoint equal that of the next rational truncation" (compressed, no explicit inequality).
2. The constant-positive-symbol discussion for the maximal symbol.
3. That the marked-gap bound `v≤2u+O(log(v+2))` is applied in β-digits on the fine reading (the claim reads correctly, but the positions `u,v` are in β units and the final count is in base-b units).

The replay `factorial_alignments` only exercises the conditional translated zero-packet geometry; it never tests the unconditional lemmas on actual e.

Repair: (i) state lemmas L1 (union constant digit on unmarked stage, with the Fine–Wilf argument), L2 (only permitted change between consecutive unmarked stages is `(β−1)→0`), L3 (≤2 consecutive zero blocks, with explicit scaled-tail inequalities `β^{−3r/g}<…<β⁻¹`), L4 (constant positive-symbol run after trimming), each with its hypothesis `s≥2r`; (ii) add a replay on the actual rational stages of e for (2,2,5) and (3,2,5) (i.e. radices 4,32 and 9,243), stages 100–400, checking L1–L3 on every unmarked stage and the count `I_{b^r}+I_{b^s}≥log₂N−C` at several N. The statement stays "Paper proof" once L1–L4 are written out; it should not be promoted in any registry until then.

### Minor findings

- **m1** (E abstract, §1): the "improvement" of the bare exponent is `3.376665→3.376664`. The mathematically new content is the range `1≤D≤2^{3.365n}`. Say so; do not advertise the constant change. The refined transition and GF-89 coefficients change only in the sixth decimal.
- **m2** (E §1): state the margins: `4α−(1+3.365)ln2≈3.2·10⁻⁵`, `2.376664−γ/α≈4.3·10⁻⁷`, largest admissible D-exponent 3.36505. Any change of the Δ or saddle enclosures from upstream breaks the claimed constants. Also note that an arbitrary integer center works, so "first prime above" can be "first integer above".
- **m3** (E §3): define packets as in `information-transfer.md` (a packet is `a^k b`, cut at C edges, phase at a cut begins with the previous packet's last bit), say explicitly that the pattern is `01,00,01` with lengths 4,3 and digits `1 0000 001`, and that "offset seven" is 0-based. The gain to the ceiling is `log₉(129/128)ln(6/5)=6.46·10⁻⁴` nats (ceiling 0.210080). Mention the Track E consistency from my verdict section.
- **m4** (E §5): "denominator `lcm(1..M)·3^{⌊log₃n⌋}`, hence `O_M(n)`" should read "the denominator, as an integer, is `O_M(n)` (its logarithm is `O_M(log n)`)". Also say the unit-circle argument needs `M≥1` so that the ray `m=1` is present.
- **m5** (FG F1, G4): "periodic modulo `2^aM` with period dividing the lcm of these periods, omitting the contribution from a trivial factor": the odd-modulus period is `2M` (antiperiod M), so say "period dividing `lcm(2M,2^a)`". Prime lists are not maximal. By the same antiperiod argument (zero-free among the first p terms), `D_k` is a unit mod each prime in {2,3,5,17,19,23,29,37,43,47,53,59,61,67,73,83,89} (so F1's bound holds in any radix divisible by one of these), and `A_k` (for 1/e) is zero-free for 2,5,7,11,13,17,23,29,31,37,47,53,59,61,67,73,79,89,97. This is optional strengthening, not an error; I did not verify more than the first p terms.
- **m6** (BC-44): the proof's `|log R_k|≤log2+1` is correct but loose (the alternating sum gives ≤log 2+log(3/2); numerically `R_k≤2`). The bound `6` can stay. The provenance of "unrestricted published exponent is 3" is in Phase 22 and was not checked here.
- **m7** (verification practice): both replays ran in ~1–2 s each on local Windows Python 3.13 (`python -B scripts/…`), producing exactly the counts quoted in the notes (640 triples, 775 resets, 896 guarded starts all excluded, 555 translated stages, 18 BBP and 10 Apéry placements, 12,036/1,602 Apéry residues, 1,307 gaps, 36,315 signed blocks, 47 forms and 306 endpoints, 585 Cahen comparisons; sparse control positions 259, 516, 1028; 1357 actual visits). Project policy (AGENTS.md) designates Hail for Linux verification runs; the author should re-run on Hail before citing the numbers as the registered Finite certificate.

## Not audited in depth

- E §4 bounded-displacement sparse orbit (exact atanh/Taylor stopping rules and seed `{2⁸X−R₈}`): spot-checked only through the replay's finite control. The two simplest countermodels (lacunary orbit with the exponent `max((r−1)m, rℓ/(r−1)−m)`, the r<K sharpness family, and the GF-123 Borel–Cantelli control with `9/128>2/32`, `ρ−1/16>1/4`, `ρ/7>1/32`) were re-derived and are correct.
- The G3 sign-specific gap proof (interval chasing) beyond the replay and the cover check; G1/G2 PNT counts beyond the exponent comparisons (`1/2`, `1/4` against `J·log16`, `J·log4`).
- Inherited GF facts (GF-72 saddle roots and Lucas content, GF-88 residual brackets, GF-100 clocks, GF-103 carry-entropy inequality, GF-153 guarded intervals, GF-175 identities).
- Entropy statements in E §5 (`h(x)+h(R)≥log 2`): accepted from GF-103.

## Reproduction

Scratch scripts for the numerical checks above (G3 identity, E2 brute force and saddle estimates, Cahen brute force, Euler and 1/e periodicity, `C(2j)/C(j)`) live outside the repository; the G3 check is the one worth promoting (see M1):

```python
# per c in (8,12,5): N from 1..600, mp.dps=800
# y = frac(2^n*sqrt(c)); v = nearest odd integer to 2^n*sqrt(c); J = |v^2-c*4^n|
# W(y)=log2(sin(pi*|2y-1|/2)/|2y-1|)
# resid = sum_{n<=N} log2(J_n/2^n) - (N*log2(sqrt(c)) - sum_{n=0}^{N-1} W(y_n) + log2|sin(pi*y_N)|)
```

Result: resid varies by at most 0.02 (c=8), 0.06 (c=5) and 0.07 (c=12) over N≤600. With `W(y_n)` for `n=1..N` and `sin(π y_{N+1})` it is unbounded.
