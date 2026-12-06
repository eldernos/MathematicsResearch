# Phase 51 Wave II · R1-DEC1-Sonnet · Adversarial review of W1-DE (Astra) and W1-C1 (Sol)

**Scope and standing disclaimer.** This is a **cross-provider AI review** (Anthropic Claude Sonnet 5.5 reviewing OpenAI/Codex lanes Astra and Sol). It is **not independent human peer review**. Nothing here changes an evidence label in the registry. No Lean build, no Hail access, no git write command and no file other than this one was touched. Scratch scripts live in the session scratchpad (outside the repository) and are not committed.

Branch `research/phase-51-global-arithmetic-constraints`, base `e1c35de`.

Targets:

- W1-DE: `notes/phase51/w1-de-classical-labs-astra.md`, `scripts/phase51_de_classical_labs_astra.py`
- W1-C1: `notes/phase51/w1-c1-log2-numerator-fourier-sol.md`, `scripts/phase51_c1_log2_numerator_fourier_sol.py`

## 0. Verdicts

| Lane | Verdict | One-line reason |
|---|---|---|
| **W1-DE §1 (α₃,₅, base 6, growing depth)** | **Accept** (minor presentation fixes) | Every step re-derived or recomputed; no gap found. All six carries −4..1 are attained, so the range is sharp. |
| **W1-DE §2 (α₂,₃, base 6)** | **Accept** | Simpler than §1 (no carries). All claims re-derived and recomputed. |
| **W1-DE §3 (e, 2-adic valuation, {1,4,32}, 32(87−32e))** | **Accept** | Independent recomputation to k<3000 and N<2500 agrees; proof chain complete. |
| **W1-DE §4–5 (π/π², Θ₃(1/2), Lambert)** | **Accept** (minor fixes) | Inequalities, closed forms and scope statements check. Lambert and the classical "Open" items are scope statements only. |
| **W1-DE overall** | **Accept with minor fixes** | No Critical or Major finding. |
| **W1-C1 Thm 1, §2, Thm 2, §5 ternary/decimal** | **Accept with minor fixes** | Congruences, valuations, 3-adic bounds and ternary/decimal digit formulas all reproduce. |
| **W1-C1 Thm 3 / §4 (L² orthogonality, differencing)** | **Accept** | Orthogonality identity, bound, singleton nonvanishing and differencing identity all reproduce. |
| **W1-C1 signed-block enclosure (27/29)** | **Revise (text/scope only)** | Finding **M1**: the enclosed quantity is the statistic of the rational heads *R*₂ₙ, not of the actual phases {4ⁿ ln 2}. The "actual signed values" and the negative primes {13, 17} are misstated. |
| **W1-C1 overall** | **Accept with minor fixes, conditional on correcting M1** | M1 is a wording and evidence-scope correction. No theorem is affected. |

## 1. Replay receipts (exact)

Host: Windows 11, Python 3.13.13, cwd = repo root, `python -B` and `python -B -O`, stdout and stderr redirected to files.

| Item | W1-DE | W1-C1 |
|---|---|---|
| Exit code (`-B`, `-B -O`) | 0, 0 | 0, 0 |
| stderr bytes | 0, 0 | 0, 0 |
| stdout bytes (both modes) | 529 | 524 |
| `cmp` of the two stdouts | byte-identical | byte-identical |
| stdout SHA-256 | `41a48460fbbc147dc24b171aaa0579e84f603ca4c3db8fd5a44bb704e16c19d7` (matches note) | `aff68bd09099ac06367a33ff588dbfe7c55ac0aa1019400a2a3010314d65f83e` (matches note) |
| script SHA-256 | `39c7a577a4d1c03c862911ad4d4de90a9ae229dee3204d422875467acd205502` (matches note) | `8137095ba6ce45cfe3de4bc8a085fe7cc6719fafe51eb263f845ee26b7cc253d` (matches note) |
| wall time | about 2 s | about 2 s |
| AST: `assert` statements | 0 | 0 |
| AST: float/complex literals and `float()`/`complex()` calls | 0 | 0 |
| AST: true-division sites | 1 (line 198, `4*term/3`, `term` a `Fraction`) | 19; every one has a `Fraction` operand (read individually) |
| imports | `collections, fractions, itertools, math` | `fractions, math` |

All replay claims in both notes that concern stdout, hashes, exit codes, stderr, asserts and floats are **confirmed**.

W1-C1 stdout:

```
Fresh-prime lift checks: binary=1718, ternary=1715
Prime-matched avoiding proxies: 75; both locations on full fresh-prime grids: 117
Prime-block CRT and twist orthogonality: 29 blocks, 65337 class pairs
Actual signed blocks: positive=27, negative=[13, 17], inconclusive=[]
```

The "Actual signed blocks" line is the one challenged in M1.

### Cross-reference checks

- All relative links in both notes resolve.
- Benchmark IDs match the roster: BC-10 ln 3, BC-12 π², BC-22 ζ(3), BC-24 L(1,χ₋₃)=π/(3√3), BC-33/34 Θ₃(1/2) and its square, BC-42 reciprocal Fibonacci, BC-44 Cahen.
- BA-219, 221, 224, 226, 228, 229 and GF-183, 455, 456, 459, 462, 464 exist.
- GF-183 does give |e−a/2ⁿ|>1/(3·4ⁿ) for m=1, b=2.
- BA-224 names "a growing-depth / bulk-window arithmetic mechanism" as its bypass. DE §1 is exactly that mechanism, and it is consistent with BA-224's scope. DE's M_k=⌊log₃k⌋ is tiny compared with g_k, so no bulk-gap-density claim is made, and the note says so.
- GF-464 says digits N+1..2N+2 of e are never all equal. DE §3 is the consistent one-digit strengthening (N+1..2N+1, with the single exception N=5). At N=5 the window of N+1=6 equal bits exists and the window of N+2=7 does not, so GF-464's window is *sharp at N=5*. Neither note says this explicitly (Nit N-DE-2).
- BA-221 window width: upper−lower of the verifier's tail window equals 2/((k+1)(k+2)(k+3)), as the note states.
- The Phase 50 coefficients used in the C1 verifier agree with the Phase 50 definitions: g₁−g₄ = 1/4+v/2+v²/2, g₂ = 1/4+(v²+v)/2, g₃ = g₀ = 1/8+v/2.

## 2. Independent checks performed (own code, written without reusing the lanes' code)

### W1-DE

1. **Stoneham dictionary and carries (α₃,₅).**
   - Heads were rebuilt from the exact rational prefix with one extra term, for k=1..4 (q=5,25,125,625; g_k=1,7,45,238).
   - These hold: *q·head = 2^q A_k − ρ_k*; the dictionary *q X + ρ ≡ 2^q* mod 6^g; *a_k=(ρ_{k+1}−ρ_k)/q* is an integer in [0,4]; the difference congruence 5X_{k+1} ≡ X_k − a_k + C; and the slice identity at **every** (r, W) with r+W ≤ g.
   - Observed carry multiset over all slices: {−4: 87, −3: 160, −2: 307, −1: 219, 0: 241, 1: 50}. All six values occur and none lies outside [−4, 1], so the stated range is **sharp**.
2. **Forcing coordinates.**
   - The modular-exponent formula for C_{m,k}/6^m = [2^{−m}F₀(5^k)]_{3^m}/3^m agrees with the exact big-integer value (m=4,5), and C ≡ 0 mod 2^m.
   - Joint top-digit equidistribution of (C_k, C_{k+1}) (36 cells), 5^k running over a full period:

     | m | cell frequency / uniform, L=2 | cell frequency / uniform, L=3 |
     |---|---|---|
     | 9 | [0.77, 1.19] | [0.30, 1.78] |
     | 10 | [0.88, 1.24] | [0.49, 1.53] |
     | 11 | [0.91, 1.10] | [0.76, 1.38] |

     This is consistent with the claimed limit but converges slowly (about 3^{−m/2}).
3. **Weyl sums over the full period at m=11.**
   - |average| = 0 for h ∈ {(1,0), (0,1), (1,1), (2,−1), (3,3), (1,−5), (5,−1), (9,0), (3,−1)}.
   - For h=(1,−1) the sum is nonzero but decays geometrically: m=6..13 gives 0.289, 0.167, 0.096, 0.056, 0.032, 0.0185, 0.0107, 0.0062 (ratio 1/√3 per step). This is exactly the "exceptional fraction → 0" behaviour of the §1.1 proof.
   - h=(1,−5) and (25,−5) vanish identically, at every m tested.
   - v₃((F(z+3⁶)−F(z))/3⁶) = 2 for every unit z. So F′ ≡ 0 mod 9 on units, F(x) mod 3^m depends only on x mod 3^{m−2}, and the minimal period of k ↦ C_{m,k} is 2·3^{m−3}. This matches the replay's "least period" check. The note never states it (Nit N-DE-1). It is harmless to the proof, because an exact-period statement is stronger than the T_m statement used.
4. **§1.1 algebra re-derived by hand.**
   - Row-sum Vandermonde argument: the coefficient of x^n for n=2..L+2 gives (5^{jn}) = diag(5^{2j}) × Vandermonde(5^j), which is invertible. The "first index with h_i≠0" step does force all h_i=0.
   - The Taylor/Strassmann argument and the *x = z+3^j t* character cancellation (2j ≥ m, j+b = m, b = ⌊m/2⌋) are sound.
   - F_i has integral coefficients tending to 0 (v₃(λⁿ/n!) ≥ n−v₃(n!) ≥ (n+1)/2).
5. **§1.2 union bound.** Re-derived: 6^W·6^L·C(L+1,a)·p_W^a. With C(L+1,a) ≤ 2^{L+1} and a=⌈η(L+1)⌉ the bound is ≤ 2·6^W p_W^η·(12 p_W^η)^L, so the stated condition 12 p_W^η<1 is exactly right. Chebyshev with variance ≤ 2ℓW gives p_W→0. Epoch arithmetic (T_m | 2·3^M for m ≤ M+1, geometric epoch sums for natural density) checks.
6. **§2 (α₂,₃).**
   - For k=1..4 (g=1,4,14,47) the checks hold: s ≥ k; g < 2q/3; X ≡ 0 mod 3^g; X ≡ 3^{q−k} mod 2^g; X_{k+1} ≡ 3^{2q−1}X_k mod 6^g.
   - k ↦ 3^k−k is a permutation mod 2^{m−2} for m=3..18, and the range of 3^e mod 2^m over a period is exactly {u ≡ 1,3 mod 8}.
   - Slices need no joint-carry control here (the recurrence is carry-free), which is why §2 is easier than §1.
7. **§3 (Euler).**
   - *Y*(k) = (−1)^k D_k reproduced; the two half-sum/difference polynomial identities hold exactly for n=1..39.
   - v₂ formulas hold for all k=1..2999. B_k > 4k(k+2) and B_k is not a power of two for 3 ≤ k < 3000. This confirms the note's proof that no power of two arises for k ≥ 3.
   - H(n) ≡ 4 mod 8 (with the *full* sum, not the truncated one) for every odd n=3..79. The 13-term certificate re-derives to [4096, 0, …, 0] mod 8192 with v₂(13!)=10. Terms with l ≥ 14 have v₂ ≥ 9 on n up to 5000, so the cutoff is conservative; the proof's bound 3(⌊l/2⌋−1)−(l−1) ≥ 3 holds.
   - Independent continued fraction of e (partial quotients 2;1,2k,1,…) to 2500 convergents: power-of-two denominators are exactly {1,1,4,32}.
   - e to 6000 bits: among 1 ≤ N < 2500 the only N with initial run ≥ N+1 is N=5 (run 6); N=2 has run 2.
   - min₁≤N<2500 2^N‖2^N e‖ = 0.479407657937679 at N=5, equal to 32(87−32e). Next is N=2 at 0.507490744655 = 4(11−4e) > 1/2, then N=1 at 0.873. So the sharp constant and its uniqueness are confirmed numerically as well as by the Legendre/GF-183 argument.
   - The Legendre/GF-183 chain was walked through: reduced denominator 2^M with M<N is excluded by 1/(3·4^M) > 1/(8·4^M) ≥ 1/(2·4^N), the integer case by 3−e>1/8, and equality by irrationality.
8. **§4 (π).**
   - The ODE (4−z²)f″−zf′=4 and the ratio j²/(2(j+1)(2j+1)) < 1/4 re-derived; the enclosure S_J<π²<S_J+(4/3)a_{J+1} holds numerically against an independent Machin π.
   - Digits 314159265358979323846 (π) and 60459978807807261686 (π/√27) reproduced.
   - The integer test "b^{2n}(S_J+4a_{J+1}/3) ≤ c(t+1)² ⇒ t=⌊bⁿπ/√c⌋" never returned a wrong digit on 30 (b, n, c) cases (b ∈ {2,3,6,10,16}, n ∈ {1,5,20}, c ∈ {1,27}). Termination arguments (irrationality/transcendence of π) are correctly labelled **External input**.
9. **§5 (Θ₃(1/2)).** The closed form Z(N,L) matches direct enumeration on 200 random (N ≤ 3000, L ≤ 120) pairs; Z/N → (1−λ/2)₊² at N=10⁸ for λ ∈ {0.3, 1.0, 1.7, 2.5}. The Lambert flux identity A_j = 1+F_j−F_{j−1} and c_j = 1+⌊(Σ2^{−h}F_{j+h}−F_j)/2⌋ were re-derived symbolically and agree with the Phase 44 setup (one physical unit per source, displacement ω(m)).

### W1-C1

1. **Theorem 1.**
   - Independent mod-p arithmetic for every odd prime p ≤ 331 and every p ≤ k < 2p (9852 cases): R_k − 2^{k−p}/p ≡ 2^k q_p(2) + 2^{k−1}X_s (mod p), and the lift A_k ≡ (D_k/p)2^{k−p}+D_kC (mod p²). Both hold.
   - The identity Σ_{j<p} z^j/j ≡ (1−z^p−(1−z)^p)/p was re-derived by hand.
   - Real projection: P²/D_k = P/M generates the same additive subgroup as 1/M, since (P, M)=1 (v_p(D_k)=1 for p>k/2). Correct.
   - BA-221 window arithmetic checks.
2. **§2.**
   - The nonlinear identity 2^{k−1}(2−exp X_k) = 2^k(1−e^{−w}) and both bounds re-derived. Their inequalities are consistent with the verifier's 24 residual checks.
   - v₂(2−P_m(X_k)) = −m(k+a)−v₂(m!) for k=2^a re-derived (the pole term 2^{−k}/k is strictly smallest).
   - v₂(z_m)=1−⌊log₂m⌋ reproduced for all 1 ≤ m ≤ 400 with U_m, V_m taken from the Phase 50 definitions (not from the lane script). V_jU_{j−1}−V_{j−1}U_j = 2/j reproduced for j=1,2.
3. **Theorem 2.**
   - 3-adic bound v₃(S_{m′}−S_m) ≥ L−⌊log₃L⌋, L=m+1: 0 violations for m<40, m′<m+200.
   - Real bounds hold for m<30. The free-center ratio (3/4)D^{(3)}3^{⌊log₃L⌋}/L was re-derived algebraically.
4. **Theorem 3.**
   - For p ∈ {29, 31, 37, 41, 43, 47, 53, 61}, h=1..3 (p ∤ h), the twist-mean of Z_h is 0 and the mean-square never exceeds ⌈B/d⌉/B.
   - Equality holds exactly when B ≤ d (e.g. p=29 gives 1/14 = 0.0714).
   - Singleton-class nonvanishing holds: |Z₁(1)| > 0 for p=29..83. The cyclotomic argument was re-derived: the polynomial has zero constant term and degree ≤ p−1, and the minimal polynomial of e(1/p) over Q(e(1/(D/p))) is 1+X+…+X^{p−1}.
   - The "Arbitrary finite differencing" identity ΣcⱼR₂₍ₙ₊ⱼ₎ = C·R₂ₙ + Σcⱼ(4ʲt₂ₙ−t₂₍ₙ₊ⱼ₎) reproduces and matches the verifier's correction term.
5. **§5.** The ternary ln 3 fresh-prime digit formula is not in the verifier. I verified it independently on 786 pairs (p ≤ 79): ln 3 = ln(1+z)−2ln(1−z), z=1/3, pole 3·3^{k−p}/p, coefficients "2 and −1" as stated. The ternary ln 2 and decimal ln 10 formulas are covered by the lane's own replay. 10·(9/10)²² = 0.9848 < 1, so the oversampling constant 22 is valid (tight).
6. **Signed blocks:** see M1.

## 3. Findings

### Critical

None, in either lane.

### Major

**M1 (W1-C1, §6 and replay): the "actual signed values" are statistics of the rational heads, not of the actual orbit.**

- *Claim.* §6 says the replay "encloses the actual signed values on all 29 prime blocks for 5 ≤ p ≤ 127", positive on 27 and negative at p=13, 17. The script prints "Actual signed blocks".
- *What is computed.* The verifier evaluates the Phase 50 signed statistic J(1) at the **rational heads** R₂ₙ (`centers = heads[2n] − 1/6`). The note's own §4 uses "actual anchored average" for Z_h(1) built from R₂ₙ. The true digit statistic uses y_n = {4ⁿ ln 2} = {R₂ₙ + t₂ₙ}, with 0 < t₂ₙ < 1/(2n+1). The certificate carries no bound for this shift.
- *Failure.* I recomputed both statistics with ln 2 to 120 digits.
  - Head statistic: negative at **p=13 and p=17**, matching the replay.
  - Actual-phase statistic: negative at **p=5 and p=17**, and **positive at p=13**. Numbers: p=5: head +0.505, actual −0.118; p=13: head −0.0082, actual +0.141; p=17: head −0.0448, actual −0.0402. max |actual − head| = 0.62 (p=5).
  - So the headline sign pattern is wrong for the real statistic at p=5 and p=13.
- *Why it matters.* The project rules require strict separation of evidence labels and say finite statistics are finite measurements only. A reader (or the registry) could cite "negative at 13, 17 for the actual twist-1 block" as a fact about ln 2.
- *Asymptotics unaffected.* The shift is O(1/p), the Conditional theorem already carries an O_h(1/p) transfer term, and nothing proved depends on small p.
- *Fix (text only).*
  1. Replace "actual signed values" with "signed values at the anchored rational heads R₂ₙ".
  2. Either add the t₂ₙ shift with an explicit bound to the enclosure, or state that the sign pattern is for the head model only.
  3. Rename the printed label.
  4. If useful, record that the true-phase statistic has negatives at p=5, 17 (my computation, not part of the lane's certificate).
  5. Delete "including counterexamples to positivity on every tested block". It is false as written: 27 of 29 are positive.

### Minor

**m-DE-1 (§1.2): the final error chain is only schematic.**
- "At most ε+3η+(ℓ−1)/W+o(1)" hides (a) the contribution of bad slices to |count/M−6^{−ℓ}|, which is ≤ (bad fraction)·(1+6^{−ℓ}), and (b) uniformity of the o(1) in the slice depth m ≥ m₀(W,L,η).
- Both are fine as stated (I re-derived them), but the order-of-limits sentence should name m₀ explicitly.

**m-DE-2 (Results/§1.2): "every fixed multiplicity occurs with bounded waiting time" needs the usual qualifier.**
- The argument freezes M and works on intervals of length 2·3^M. It needs k ≥ k₀(M) so that the gaps are wide, and it covers the six single-digit counts only.
- State "for every k ≥ k₀(M), every window of 2·3^M consecutive levels contains a level with every digit occurring ≥ n times in its last M positions". The note's sentence is correct but reads as an unconditional bound on the whole sequence.

**m-DE-3 (verifier): the "carry-path count" control is a tautology.**
- Since 5 is a unit mod 36, every (start, mid, end) triple determines a unique (u, v), so the total |bad|³ is forced.
- It tests the bijection, not eq. (1). Either replace it with an exhaustive comparison of the true count against 6^W·6^L·C(L+1,a)·p_W^a at tiny (W, L, a), or relabel it as a sanity control.

**m-DE-4 (verifier): the character replay is a single h and never meets an exceptional z.**
- The replay tests only h=(1,−2,3), L=3, m=8..11, where every unit has nonzero increment. It reports cancelled = period every time.
- The proof's novel content is the exceptional set {z : 3^b | F′(z)}. My h=(1,−1) experiment shows a nonvanishing sum decaying like 3^{−m/2}, which would exercise that branch.
- Suggest adding such an h to the replay and noting the F′ ≡ 0 mod 9 phenomenon and the true minimal period 2·3^{m−3} (the replay already checks the latter silently).

**m-DE-5 (§3): the Legendre step relies on classical facts without an "External input" tag.**
- Legendre's convergent criterion is used as a black box. Euler's CF is tagged **External input** and GF-183 is cited, but Legendre is not tagged.
- Add the tag (cheap) so the Evidence line is complete.

**m-C1-1 (§2, "lattice spacing"): imprecise comparison.**
- "The rational Taylor residual is far above that lattice's general minimum lattice spacing" uses only the 2-part of the denominator, 2^{m(k+a)+v₂(m!)}.
- The real spacing is 1/(full denominator), which also involves the odd part, bounded by about lcm(1..k)^m·m!. The conclusion (the residual ≥ 2^{−k}t_k is still far above the true spacing at m=k+4) is correct, because ln(odd part) is O(km), but the sentence compares to a quantity that is not a lattice spacing. State the odd-part bound.

**m-C1-2 (§5): ternary ln 3 digit formula lacks a replay.**
- The verifier checks the ternary ln 2 digit but not ln 3. I verified ln 3 independently (786 pairs, p ≤ 79) and the formula in the note is right. Add the same check to the verifier so the finite certificate matches the prose.

**m-C1-3 (replay scope for k > 127).**
- The cofactor-grid loop uses only primes ≤ 127 in the "fresh" product. For k ≥ 128 it therefore tests a sub-grid of the note's P (all odd primes in (k/2, k]).
- The note says "a fresh prime in the tested range", which is accurate, but state that for k ≥ 128 the test is a coarser grid, so the claim "both locations on full fresh-prime grids" (printed label) is not literally the theorem's grid.

**m-C1-4 (§4): the Chebyshev rate is only 1/log p in the worst case.**
- The mean-square bound ⌈B/d⌉/B ≤ 1/d+1/B uses d=ord_p(4) ≥ log₄(p+1), which is true but can be as weak as 1/log p. In the replay range d=B for many primes, so the observed bounds are much smaller.
- It is worth one sentence saying the "proportion tending to one" claim carries no uniform rate.

**m-C1-5 (citation not re-fetched).**
- The Hermite–Lindemann pointer (Evertse, Corollary 4.10(i), page 5 of the cited PDF) was not independently fetched. The mathematical statement is standard (e^q transcendental for q ∈ Q∖{0}) and correctly labelled **External input**.

### Nit

- **N-DE-1.** §1.1 never mentions that the forcing sequence has minimal period 2·3^{m−3} (the replay finds it). A parenthetical would help a reader comparing the histogram check to the period T_m.
- **N-DE-2.** Neither note records that GF-464's window N+1..2N+2 is sharp at N=5 (six equal bits at positions 6..11, seven not). A one-line cross-reference between §3 and GF-464/BA-229 would make the registry relation explicit.
- **N-DE-3.** §3's phrase "Even the smaller half-difference exceeds (4k+1)D_k/2" is correct (B_k ≥ ((4k+1)D_k + D_{k−1})/2) but unlabelled as strict; trivial.
- **N-DE-4.** §5 "BC-34 has multiple representations at a single exponent" is plausible (r₂(n)) but unreferenced; harmless.
- **N-DE-5.** §1 headline says "zero external inputs", which holds for named external theorems. Weyl equidistribution, Fejér kernels and Strassmann's theorem are standard tools used in the argument; a half-sentence naming them would pre-empt a "what is assumed?" question.
- **N-C1-1.** §6 describes the Machin step as "doubling the tangent twice and subtracting the last arctangent"; the verifier uses 16·arctan(1/5)−4·arctan(1/239). Equivalent, but spell out the identity.
- **N-C1-2.** Several paragraphs in §2–§4 (for example the BA-219 {1,2}-tail window application and the "exact limits" paragraph) are dense and mix three hypotheses (BA-219 witness, BA-221 chain, designated twist). Splitting by hypothesis would reduce misreading risk.

## 4. What I could not check

- Internals of BA-219, BA-221, BA-226, GF-462: only the IDs, titles, the BA-221 window width and the GF-183 bound were checked. In particular, the "Re Z₁(1) ≤ −1/2 + O(1/p)" claim on BA-219's {1,2} tail depends on those registered witnesses.
- The Phase 50 lookahead argument behind the **Conditional** statement (C1 §4). It is correctly labelled **Conditional**.
- The Lambert/GF-455/456 "Kernel-verified" and Phase 44 statements (cited, not re-proved). The flux identity was re-derived but the E*(2)/E(4) exponent sets were only spot-checked against the Phase 44 text.
- README or registry integration. Neither lane has touched those files. No claim here should be read as an endorsement of a registry status change.

## 5. Bottom line

**W1-DE.** The Stoneham growing-depth theorem, the α₂,₃ analogue, the exact 2-adic valuation theorem for Euler's denominators, the {1,4,32} classification, the all-N run bound, the sharp constant 32(87−32e), the π/π² interval test and the Θ₃(1/2) density all hold up under independent recomputation. The six carries are exactly −4..1 and all are attained. The remaining issues are presentational (m-DE-1…5, nits).

**W1-C1.** The fresh-prime theorem, the real projection, the nonlinear residual, the common-series theorem, the L² orthogonality bound, singleton nonvanishing, finite-differencing and the ternary/decimal digit formulas all hold. The one substantive problem is M1: the signed-block certificate describes the rational-head model but is reported as the actual-digit statistic. The true-phase statistic is negative at p=5 and 17, not at 13 and 17. This is a text and scope correction, not a theorem failure.

This review is a cross-provider AI review and is not independent human peer review.
