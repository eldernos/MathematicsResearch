# Phase 85 · D · Independent review of shared-label mixed character estimates

*Independent AI review by Claude Opus 5.5 (Anthropic) of [notes/phase85/Mixed/](../../notes/phase85/Mixed/README.md). **Cross-model review is not independent human peer review.** Finite checks certify only finite instances. No benchmark status changes: BC-10 (ln 3), BC-09 (ln 2) and BC-08 (π) keep their statuses, and their normality stays Open.*

| Item | Value |
| --- | --- |
| Reviewed commit | `dd80b38724a057b026abaeadfc3eea7ed42164f1` (branch `t3/phase85-d-mixed-review`) |
| Identical D source | `990aa3e12277c1113050f18e252e96739c8b50c3` (branch `t3/phase85-mixed-verification`) |
| `notes/phase85/Mixed` tree, both commits | `9886571d8a0ad0141754cde1d93c8634016a8d48` (verified equal with `git rev-parse <sha>:notes/phase85/Mixed`) |
| Builder base stated in the note | `dcde1c9b03b48c7392775475128fd01a527c7ad1` |
| Read | AGENTS.md; [dispatch §D and the independent review prompt](../../docs/phase85-dispatch.md#d--joint-normality-across-sources); [common-series brief C2, D1, D2](../../docs/phase85-common-series.md); [Phase 81 law §1](../../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order); [LS-42 §§1–3](../../notes/phase84/Transfer/README.md); [A packet A2–A4](../../docs/phase85-potentials.md) for §6 |
| Not used before reconstruction | The blind challenge `reviews/phase85/D-independent.md` (`214dc87f`) was read only after §§1–6 had been reconstructed, to compare traps (§3.8 below). The separate D complexity review was not read |

## 0. Verdict

**ACCEPT WITH MINOR REVISIONS as a paper proof.** I reconstructed §§1–5, the periodic extension and the §6 correctness argument independently and found no failed implication. The repairs in §5 below are precision and presentation repairs. None changes a theorem. The **bit-cost claim of §6 is not adjudicated here**. It belongs to the separate complexity reviewer, and this report gives no verdict on polynomial cost.

| # | Claim (note section) | Evidence label | Verdict | First defect | Repair |
| --- | --- | --- | --- | --- | --- |
| D-1 | C2 common law, schedule (S), label counts, infinitude (§1) | Paper proof | Accept | Quantifier of (S) against post-chosen source lists, line 38 vs 45 | R1 |
| D-2 | Latest active window: faster tails (1), exact intercept, shell-frozen slope (§2) | Paper proof | Accept | None | None |
| D-3 | Moving mesh (2), uniform in β ∈ (1/q, 1] including β = 1, residue filter (§3) | Paper proof | Accept | None. Constants re-derived | None |
| D-4 | Permutation sampling with mode and witness, second-moment identity, periodic factor (§3) | Paper proof plus exact identity check | Accept | None | R4 (notation) |
| D-5 | One event, every prefix, entropy of post-selected patterns and parameters (§4) | Paper proof | Accept | None | None |
| D-6 | Restrict-then-descend: algebraic independence over E, affine space A, rational images, Weyl (§5) | Paper proof | Accept | None | None |
| D-7 | Periodic extension, every finite radix list and period, order of limits in M (§1, §§3–4) | Paper proof | Accept | None | R1 (same quantifier remark) |
| D-8 | Examples and failures: (1,−1,1) row, clocks, (x,x), exhaustive pairs, x₂²+x₃ (§5) | Paper proof | Accept | None | None |
| D-9 | §6 deterministic transfer: centered conclusion on one computed partition, then §§2–5 on it | Paper proof (correctness only) | Accept | None for correctness | R5 (state the empty early range) |
| D-9c | §6 polynomial bit cost in the numerical index | Separate reviewer | **Not reviewed here** | — | — |
| D-10 | Finite certificate `checker.py` | Finite certificate | Accept | One check is a tautology (line 82) | R3 |

**Strongest defensible statement.** The note's Theorem D and periodic extension as written, with the schedule quantifier made explicit (R1). For example, with K = max(3, ⌊r^{1/3}⌋) and zero background: almost surely, simultaneously for every choice made after the outcome, every triple of nonconstant bounded integer patterns on the odd series for ln 3, ln 2 and π is jointly absolutely normal. This includes one label per source, one common proper union, and separate unions. The free coordinates are algebraically independent over any fixed countable field containing the totals. The original three constants carry constant patterns and are untouched.

**First open step (unchanged from the note).** Neither a mesh replacement for K proportional to r in the periodic argument nor any endpoint estimate for an exhaustive constant row exists. Independent complexity review of §6 is still outstanding.

## 1. The C2 law, checked clause by clause

D does not reuse the LS-42 shells [N, qN) with N = qʳ. It uses one index scale for all sources, as C2 requires.

| C2 requirement ([brief](../../docs/phase85-common-series.md#c2-rebuild-the-moving-window-on-a-common-index-scale)) | D (§1–§2) | Check |
| --- | --- | --- |
| Shells [N, 3N), N = 3ʳ, for the indices of all three series | Slots N + 2j, 0 ≤ j < N, one λ(m) at all sources | ✓ |
| One independent uniform permutation per full block of w = max(1, ⌊K/3⌋) odd slots | Same, on the product space | ✓ |
| Index 1 and remainder exactly as Phase 81 | λ(1) = 0; the t = N mod w remainder slots get labels 0,…,t−1 in order. Matches [Phase 81 §1](../../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order) ("remainder slot N+2(q_r w_r+k) the label k") | ✓ |
| K nondecreasing → ∞, of order ∛r | K = max(3, ⌊r^{1/3}⌋) for C = {0}; tail-infimum formula for general C | ✓ |
| q^{2K} ≤ √N eventually | (S), first part. Exactly, 5^{4K} ≤ 3ʳ for 18 ≤ r < 3000 (2: r ≥ 8, 3: r ≥ 12, 239: r ≥ 80), and for every r ≥ 3000 since 4r^{1/3} ln 5 < r ln 3 there | ✓ (R1) |
| Active-label count, all-prefix cost, infinitude | Prefix count ≤ L/w + 2, uniform O(√X + X/w_{⌊r/2⌋+1} + r), lower order X/(log X)^{1/3} | ✓ |
| x = n log_q b, s = ⌊log_q N⌋, B = 2⌊(x−s)/2⌋, l = B − 2K, u = B + K | Same with L = K (L = MK for the periodic case) | ✓ |
| θ, v, β with 1/q < β ≤ 1, equality at q = 3 | β ∈ (1/q, 1]; β = 1 exactly for q = 3 since N = 3ʳ | ✓ (checked exactly, q = 2, 3, 5, 7) |
| Model phase βq^θ/v, mesh and integral constants uniform in β | t_n = βq^θ/v ∈ [1/(3q), q²]. Every constant depends only on q, b, δ, D_* | ✓ |
| Machin sign and secondary 239 term, locally and in old partial sums | τ_i = (−1)^i up to a global conjugation. The local error is (5/239)^N. True paired weights are kept in every partial sum | ✓ |
| Both shell edges, clipped prefixes, complete fresh block, revelation at first index | Retain l ≥ N, u < E_r = 3N − 2t. Blocks lie in (l, B]. Prefixes are bounded by full sums of nonnegative terms | ✓ |
| Spacing ⌈(3K+2)/log_q b⌉ | P = ⌈(3L+2)/α⌉ gives l_{n+P} ≥ u_n | ✓ (checked exactly) |
| Net at radius 5^{−4N}, log cardinality against the schedule | H_r at 5^{−4N}. Q^{−4N} for larger radices via H_{r+d₀}, with K_r H_{r+d₀} ≤ K_{r+d₀} H_{r+d₀} = o(N) | ✓ |
| Restriction count per shell, no intersection over arbitrary patterns | (2H+1)^{dw} restrictions, d the **joint** column length over all sources | ✓ |

No committed Package C note exists on any Phase 85 branch I can see, so this is an audit against the brief C2. D's only interface requirement on C is agreement on this law and its parameters, and D proves the mesh input itself (§3). The C/D interface is therefore not a premise but a consistency check, which passes.

## 2. Reconstruction, section by section

### 2.1 §1 Statements

The tail-infimum schedule satisfies (S): K ≤ √(3ʳ/(H_r+r+1)) gives K(H_r+r+1) ≤ √(3ʳ(H_r+r+1)) = o(3ʳ), since H_r = o(3ʳ) by upper box dimension zero. Monotonicity and divergence follow from taking a tail infimum of a divergent sequence. The label-count bounds are correct. A prefix touches at most ⌈L/w⌉ + 1 blocks, and the remainder adds at most one occurrence. The lower count X/(log X)^{1/3} for the cube-root choice is correct. The claims "infinite, uniformly density zero, not all-thin" are stated with the right scope.

Theorem D's quantifier order is correct: F and C are fixed, then the event, then dimension, columns, coefficients, shifts in E, tuple, base and character. See R1 for the one ambiguity.

### 2.2 §2 Latest window and true intercept

Writing b^n = q^{s+θ+B} = q^s q^θ q^{l+2L} with q^s ≤ N ≤ l < l+1 gives (1) exactly. The tail Σ_{m>l} c/(m j^m) ≤ c j^{−l}/((j−1)(l+1)) and |a_{5,m}| ≤ 16/(m5^m) are both correct. Both cuts give b^n‖Z−Z_u‖ ≤ Tq²q^{−L} and b^n‖Y‖ ≤ Tq²q^{2L}. The Taylor bound J·(b^n‖Y‖)·(‖Y‖+‖Z_l−R‖) + G·(faster parts of Y) reproduces the displayed error JT²q^{3−N}q^{2L}/N + G Σ_{j>q} DT_j q²q^{2L}(q/j)^l.

The decisive point holds. For q₀ the smallest active radix and j > q₀, the j-clock window sits at index about x·(ln q₀/ln j) − log_j N. That is at least N(1 − ln q₀/ln j) ≫ 3L below l. So each faster series' **own** active window lies in Z_l and enters only through the exact intercept f(Z_l). Its later slots are charged by (1). No independence of the histories is used. Only the shared revelation filtration matters. Slower radices are absent by construction: linear rows have constant columns, removed as exact translations in F, and nonlinear templates have slower variables formally absent after §5's elimination.

### 2.3 §3 Mesh (2)

I re-derived every step:

- **Model phase.** With m = B−1−2i, x − m = s+θ+1+2i, so ξ b^n a_{q,m} = ξ c τ q·q^{2i}·(β q^θ/v)·(x/m). Replacing x/m by 1 costs a geometric sum O(q^{2L}(s+2L+2)/N) over the block, then the division by w. The frequencies c q τ_i q^{2i} are distinct integers, including Machin with τ_i = (−1)^i (80·(−25)^i), so ∫₀¹|P_I|² = |I| ≤ L.
- **Dirichlet step.** k ≤ √N, |kα − 2a| ≤ 4/√N, Δ(1+|A′|) ≤ (α+4)/√N, and θ(v) = (2az₀/k − s + A′v) mod 2 all check.
- **|A′| ≥ 4.** |A′ ln q − 1/v| ≥ |A′|(ln 2 − 1/4) ≥ |A′|/4. Substituting t = T(v) on each of O(1+|A′|) pieces gives O(L) in total.
- **|A′| < 4.** The logarithmic derivative is monotone with derivative 1/v² ≥ 1/9. The near-stationary set has length ≤ 18L^{−1/2} and costs 18L^{3/2}. The rest costs O(L^{3/2}). The stationary point is what forces L^{3/2} and hence the final L^{−1/8}.
- **Riemann comparison.** The smooth variation is 2Δ·sup|∂_v|P(ξT)|²| ≪ Δ(1+|A′|)Lq^{2L} ≤ (α+4)L q^{2L}/√N = O(L) by q^{2L} ≤ √N. Resets cost O((1+|A′|)ΔL²) = o(1), and edges cost 3ΔL². Then Σ_n|P_I(ξt_n)|² ≪ NL^{3/2} for a fixed filtered interval.
- **Moving block.** Grid rounding with J = ⌈L^{1/8}⌉ loses 2⌈L/J⌉ terms. O_p((J+1)²) fixed intervals cover every residue class, and the class may vary with n through B/2 mod p. Cauchy–Schwarz over at most 2N/α+1 observations (the density factor is included, unlike the issue raised against LS-42 §3 in the [Phase 84 C2 review](../phase84/C2-review.md)) gives O(J L^{3/4}/w) + O(L/(Jw)) = O(L^{−1/8}).

(2) is uniform in ξ ∈ [δ, D_*] and in β, and it is applied with one frequency per shell. That frequency is fixed by the old history.

### 2.4 §3 Permutation sampling

The witness step is sound. Separation ≥ η at the realized point gives ≥ η/2 at R by the Hessian bound. Then one of the two labels differs from the mode by ≥ η/4 in frozen projection. The mode, the witness and the frozen slope are functions of (R, z, restriction) only. Given the exposure of every other label, the d positions of the modal copies and the witness form a uniform d-subset, with the witness uniform inside it. Modal copies are interchangeable because the Taylor-reduced phase sees only the leading-source column, and the faster parts are in the error term.

I verified the second-moment identity

E|d^{−1}Σ_{m∈S} z_m|² = |μ|² + (w−d)(1−|μ|²)/(d(w−1))

**exactly** for all w ≤ 6, all d and all z ∈ {±1, ±i}^w (30 944 cases, §4). This gives the bound |μ| + √(B_*/w).

The periodic bound is also correct: per-block modulus ≤ |μ_active| + √(B_*/w) + (1 − 1/p + 1/w). A w-run of consecutive values of (m−1)/2 has at least w/p − 1 active slots. Each block factor is at most one and blocks are independent, so telescoping gives (3) with the 2/α + 1/N density factor.

### 2.5 §4 Entropy and uncountable patterns

The concentration exponent is c ε² N/L. The union cost is dw log(2H+1) + kH_{r+d₀} + O(r): restrictions on all labels below w for **all** sources jointly, k net copies and (progression, endpoint) pairs, which number at most 2N/α+1. With L = MK, w ≍ K and M fixed, this needs K² + KH + Kr = o(N), which (S) supplies. The result is summable in r. The Azuma constant follows from cosh(2t′) ≤ e^{2t′²} with optimum t′ = s′/(4j). The stride claim B_{n+P} − B_n ≥ αP − 2 ≥ 3L, hence l_{n+P} ≥ u_n, holds and was verified exactly.

Post-selected patterns enter only through their finite restriction at each shell. Parameters enter through the net, with movement cost G√k Q^{−N}, since b^n < Q^{3N}. Strata enter only pathwise in §3, so the law is never conditioned on a derivative event. No intersection over uncountably many objects occurs. The order of limits in the periodic case is correct: M is fixed per event, the true sum does not depend on M, and the rejected starts are O(MK/α) = o(N).

### 2.6 §5 Descent, rational images, joint distribution

- **Lift.** X_j = S_j v_{j,0} + U_j t_j follows from Σ_i W_{j,i} = S_j and absolute convergence. B_jU_j = I makes formal partials in t equal to derivatives along column differences. Templates are countable because B_j and v_{j,0} are rational and integer data.
- **Least degree.** A least-degree P over E vanishing at t has some formal partial in the smallest present radix that is nonzero and of lower degree, hence nonzero at t. Clearing E-denominators turns P into an F-template with parameters in C. Separation by a rational η and §4 in base 2 then contradict e(b^n·0) = 1. The argument is not circular, because minimality, not independence, supplies the nonvanishing partial.
- **Field.** The claim is over E only. A is defined over F, so the vanishing ideal is generated by the affine equations.
- **Cutoff g_a.** p(z) = 3z − 3z³ + z⁵ has p(±1) = ±1, p′(±1) = −1 and p″(±1) = ±2, matching 1/t through order two. I verified this exactly, together with sup|p| ≈ 1.243 and sup|p′| = 3 on [−1, 1].
- **Reduction.** Variables absent from the rational function field are removed first, via P′Q = PQ′ ⇒ P | P′ and Q | Q′. This is exactly the guard against the trap (x₂x₃)/x₂ raised by the blind report.
- **Weyl.** The equivalence, including "the exact residual condition is cancellation for the constant rows", is correct. A nonzero row annihilating the output (value 0) correctly fails.

### 2.7 Examples and failures

The faster-error constant 4·2^{2K}((2/3)^l + 4(2/5)^l) for row (1,−1,1) at clock 2 matches T₃ = 1, T₅ = 4. The clocks 3 and 5 for (0,−1,1) and (0,0,−1) are right, and so is clock 3 for (1,−1,1) on (X₂, X₂, X₃). So are the diagonal (x, x) and the complementary-pair equivalences with normality of S and with joint uniformity of the three endpoints. The x₂² + x₃ control correctly shows that a slower variable cannot be dropped on a faster clock: 5^n(2^{−n}/n)² → ∞. The single-partition and independent-partition comparison is stated correctly.

### 2.8 Comparison with the blind challenge

The blind report (`214dc87f`) found D1 and D2 sound conditional on a C mesh premise (H_{C,ℝ}) and listed five traps. The builder now proves (H_{C,ℝ}) in §3 on the C2 law, and §2.3 above confirms it. The traps are handled as follows:

1. Unreduced rational functions are reduced first (§5).
2. No clock switch on a vanishing derivative (§5 examples).
3. The union bound is over the joint restriction across all sources (§4: "for every source", d total column length).
4. The exact intercept f(Z_l) is kept (§2).
5. Integer translations by totals lie in F and enter templates over F.

The blind report's remark that a countable radix family needs K = o(r) agrees with R1.

### 2.9 §6 Deterministic transfer (correctness only)

The construction instantiates A2–A4 correctly:

- **Coverage.** Every fixed test is eventually listed. Bases ≤ r; radices, residues, p, M, d and column entries ≤ K; the first r template strings. Rational coefficients are covered through the denominator polynomial Q, constant integers included, with a < |Q|.
- **Precision.** The precision rule gives |Û − U| ≤ 13/D_*, so centered increments differ by ≤ 26/D_* = O(1/r).
- **Forecasts.** The three-case forecast (zero for i ≤ s_n, local difference of averages, actual centered value for i ≥ t_n) is right, and the lower average correctly undoes trial choices after s_n.
- **Potential.** Only starts with l < m_i ≤ u change at block i. Their number is ≤ (3L+2)/α + 1 = O(K³), using L ≤ K² and α ≥ log_K 2 ≥ 1/K. I verified this count exactly on the C2 law (§4). The martingale cross-term vanishes, the minimum is ≤ the mean, and so Φ ≤ (N/w)·T′·O(K⁶). The final grid sums are O(K³√(NT′)) = o(N) with log T′ = O(K² log K + log r) = o(r).
- **Transfer.** §3's bound is a deterministic statement about the finite auxiliary conditional mean given a frozen history, and (2) is deterministic. So §§2–5 apply to this one partition without intersecting any probability-one set, as A5.3 requires.

I find no gap in correctness. The cost paragraph (lines 606–631) is outside this review.

## 3. Hail replay

The exact commit's folder was transferred with `git archive dd80b387 notes/phase85/Mixed` (tar SHA-256 `d822ab06…f15`) into a fresh `mktemp -d` directory on Hail (`/tmp/p85D-review.jg7O3m`, Linux 7.0.0-43-generic, Python 3.14.4).

| Run | Exit | Output |
| --- | --- | --- |
| `python3 -B checker.py` | 0 | byte-identical to `expected_output.txt` |
| `python3 -B -O checker.py` | 0 | byte-identical |
| Output SHA-256 | — | `6afd43ce6ca15cc1e12b2567f74d749bc43028f4e78b2dcb3cbe586648724260`, as stated in §7 of the note |
| `checker.py` SHA-256 | — | `e0cadc1c16991ae501c089f6df986d0dc71e82271de3ac22cee5aa791635ffa4` |

The checker uses `require`, not `assert`, so the `-O` mode exercises the same checks. Each run takes about 3 s.

## 4. Independent reviewer checks

I wrote a separate script that shares no code with `checker.py` and ran it in the same isolated directory under `python3 -I -B` and `python3 -I -B -O`. Both runs exited 0 with identical output (SHA-256 `828a49ed0d92652a46a8a87c13fc8154f756793aa1adae6b27993560dabc19ef`). The script's SHA-256 is `4d74aabf3fcb374abd40a4694352ae3782ea714ce0c310cd8073c5224f7e50c9`. The script is not committed, because this report is the only assigned path. Its checks are listed below so that they can be rebuilt.

~~~text
second moment: 30944 exact (w,d,z) cases
cutoff: jets match at +-1; sup|p| on grid 1.2428 < 5/4, sup|p'| = 3
Machin p=2 periodic decomposition: m < 202 exact
cuts: shells=240 retained=169752 rejected=8924 block-fit checks=169752
faster tails: 402 exact comparisons
prefix label counts <= L/w+2: sampled C2 law, N=243, w=2,3,5
schedule K=max(3,floor(cbrt r)): first r with w>=2 is 216; last r<3000 with q^(2K)>sqrt(N): {2: 7, 3: 11, 5: 17, 239: 79}
FAILURES: none
~~~

1. **Subset second moment.** Exact Fraction arithmetic over every d-subset, for w = 2,…,6 and z ∈ {±1, ±i}^w.
2. **Cutoff.** Jets of g_a exactly at ±1, and suprema of p and p′ on a 4001-point grid (finite measurement only).
3. **Periodic Machin.** a_{5,m} = ±16/(m5^m) ∓ 4/(m239^m) according to the residue of (m−1)/2 mod 2, exactly for odd m < 202. Also |a_{5,m}| ≤ 16/(m5^m).
4. **C2 cuts.** All by exact integer power comparisons, for N = 3⁴, 3⁵, 3⁶, K ∈ {6, 9}, q ∈ {2, 3, 5, 7}, b ∈ {2, 3, 5, 6, 10} and M ∈ {1, 2}:
   - the even-center identity q^{s+B} ≤ b^n < q^{s+B+2};
   - β ∈ (1/q, 1], with equality only at q = 3;
   - the rejection count ≤ (s+3L+2+2t)/α + 2, and the location of every rejection in the two stated x-ranges;
   - M complete blocks inside (l, B] before the remainder;
   - stride separation l_{n+P} ≥ u_n;
   - §6's per-block start count ≤ (3L+2)/α + 1.
5. **Faster tails.** (1) against **true** tails, not only the envelope: a 60-term exact partial sum plus a geometric remainder, for q ∈ {2, 3}, j ∈ {3, 5, 7}, b ∈ {2, 3}, N = 81, K = 6.
6. **Prefix counts.** ≤ L/w + 2 on sampled C2 permutations.
7. **Schedule.** Facts for K = max(3, ⌊r^{1/3}⌋) (see R5).

These are finite certificates for finite instances. They do not test the asymptotic mesh bound.

## 5. Required repairs

**R1 (precision, §1 lines 38–49 and §4).** Theorem D allows "any fixed finite set of distinct integer q ≥ 2". The §4 event intersects over source lists. But (S) only asks q^{2K} ≤ √N "eventually for each source". If the list may be chosen after the outcome, or the event is to serve all lists at once, (S) must hold for every q, which is K = o(r). Both proposed schedules satisfy this, since K ≤ r^{1/3}. A schedule such as K = ⌊r/6⌋ satisfies (S) for {2, 3, 5} but fails for q = 7. *Fix:* state either "the radix list, or a bound on its largest radix, is fixed with the schedule", or "assume K = o(r) for the all-lists event". The periodic extension already says the latter at line 105.

**R2 (none).** I first suspected a missing factor P in the union count 4(2N/α+1) at line 359. It is correct, because each observation lies in exactly one progression, so (progression, endpoint) pairs number at most 2N/α + 1. A half-sentence saying so would help readers.

**R3 (checker, line 82).** `require(exact == mixed(u, flips), "different owner at same slot")` is a tautology. Both sides are computed with the same `owner` function, so the check cannot fail and is not a negative control. *Fix:* rename it as a consistency identity, or add a genuine control. For example, give source 3 an independently flipped owner and confirm that the shared-label model identity at the 2 clock then no longer reproduces the independent-partition value. Separately, the "faster tail" check at line 53 compares only the envelope arithmetic. This review's check 5 confirms the actual tails, and the note could say "envelope" explicitly (§7 already says "faster tail envelopes").

**R4 (notation).** Several symbols are overloaded:
- B_* means the number of combined columns in §3 and the template derivative bound in §6.
- D_* means the frequency ceiling in §3 and the precision denominator in §6.
- B means the even center, the left inverse B_j and the block count B₀.
- d means the column length, the subset size and the radius offset.
- L means the window length and the prefix length in §1.
- E means the field and E_r the shell end.

*Fix:* rename at least the §6 B_* and D_*, and the §1 prefix length.

**R5 (scope remark, §1 and §6).** With K = max(3, ⌊r^{1/3}⌋) one has w = 1 for r < 216. Every index below 3^{216} then has label 0, under both the random law and the §6 partition. Radix 239, needed for the periodic presentation of Machin in §6's lists, enters only once K ≥ 239, that is r ≥ 239³. This is consistent with "no claim of practical performance", but it should be stated so that no finite computation is mistaken for an instance of the construction. The checker's deliberate enlargement of the early width is already disclosed.

No repair affects a theorem, an evidence label or a benchmark.

## 6. Next tests

1. The separate complexity reviewer should check §6's trial count, completion enumeration, denominators D_*(w!)^{B₀}, the endpoint cutoff, and the sum over earlier shells.
2. A Lean form of the fixed-interval second moment Σ_n|P_I(ξt_n)|² ≪ NL^{3/2}, uniform in β, would remove the main remaining reliance on prose. This is shared with LS-42 §3 and Phase 81 A §3.
3. Audit the A+C+D interface. Any computed partition must cover the mixed total lifts at the minimum surviving radix for every prefix (and every fixed M in the periodic case). Marginal scores do not supply this, as §7 of the note states.
