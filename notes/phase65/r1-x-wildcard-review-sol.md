# Phase 65 Wave I Team X referee report

**Verdict — Accept with minor fixes. Critical 0 · Major 0 · Minor 5 · Nit 3.**

Theorem A, Corollary B, and Theorems C and D survive checking at their stated scopes. The review covers the two submitted files on `research/phase-65-classical-repetitions` at base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. R1-X-Wildcard-Sol independently re-derived the arguments and ran a separate rational check for the load-bearing finite calculations. Cross-provider AI review is internal review and is not independent human peer review.

Audited files — [manuscript](w1-x-wildcard-opus.md) and [verifier](../../scripts/phase65_w1_x_wildcard_opus.py). Mathematical, adversarial, exposition, notation, and claim checks were performed sequentially in this review.

## Findings and fixes

| ID | Severity | Location and finding | Actionable fix |
|---|---|---|---|
| M1 | Minor | Manuscript §3.5, lines 173–177, goes from the symmetric bound on `e₄` to the same bound on `E_λ` after adding two negative rounding errors. The symmetric bound by itself loses two units. The signs of the individual terms recover the stated bound. | With `p = k−λ`, show that the correction `(f+1)τ − (bτ−1)₊/(b−1) + e₃` lies in `[0,3)`. Add `−2p < Σε_L ≤ p` and `−2 < e₁+e₂ ≤ 0` to get `−2p−2 < E_λ < p+3`. |
| M2 | Minor | Manuscript §5.3, lines 295–302, uses “The true minimizer is the 10-periodic orbit” and “the optimal period is b.” The minimizing orbit is nonunique. The decimal points with repeating blocks `1111111101` and `1111111102` both minimize Γ₁₀. Alternating those two blocks also minimizes Γ₁₀ and has least period 20, since the digit 2 occurs exactly once per 20 digits. | Say “one minimizing point is 0.(1111111101)” and “a period-b minimizer attains the certified value for each tested base.” |
| M3 | Minor | Verifier lines 645–657, 716–735 and 791. Several PASS predicates are weaker than the numerical statements in the manuscript. For example, S5 uses `fup < Q(62580, 1000000)` for a claimed upper bound of 0.062579054, and the coverage check uses acceptance threshold 0.06255 for a final certified lower bound of 0.0625711. The current exact values do establish the advertised claims. | Compare the rational enclosures directly with the published endpoints before emitting PASS. For D1 require the enclosing endpoints to pass both published cutoffs and compare the exact witness with the claimed maximum. For D4 check `mx2[0] == mx2[1] == 0` and `fup <= Q(62579054, 10**9)`. Keep the D5 refinement threshold and separately require successful coverage and `worst[0] >= Q(625711, 10**7)`. |
| M4 | Minor | Manuscript §7, lines 391–392, says “Both bounds are approached by explicit subsequences” immediately after discussing the numerical lower bound. The actual profile extrema are approached by grid subsequences. The displayed all-large constants 0.06257 and 0.6937 have strict slack, and the exact extremizing parameters remain open. | Replace the sentence with “For any minimizing or maximizing parameter of F₁₀, the grid construction in Corollary B gives a subsequence converging to the corresponding extremal value. The numerical intervals in Theorem D enclose those values.” |
| M5 | Minor | Manuscript §9, lines 406–411, combines the formal infinitely-many-`N` statement of the 2024 preprint with the `1/(2·10³)` constant from the later version. The 2024 preprint prints `1/(3·10³)` and its proof explicitly reports a cofinite lower bound. The later author-hosted version states the stronger constant and the cofinite quantifier together. | Cite the 2024 preprint and the later journal version separately, giving the journal theorem the `1/(2·10³)` constant and the all-sufficiently-large-`N` quantifier. Describe D as a quantitative and structural refinement of existing two-sided bounds. |
| N1 | Nit | Manuscript §1 D5 and §6, lines 352–354, equate 240 intervals with the final covering intervals. The verifier increments its counter before testing each interval. It visited 240 intervals, of which 15 were split and 225 were accepted. | Give both counts in the note and receipt. Rename the printed count “intervals tested” or print a separate accepted-leaf counter. |
| N2 | Nit | Manuscript §5.3, lines 304–306, says “exactly 2b node expansions.” The audited search makes `2b` heap pops and `2b−2` actual child-generating expansions, excluding the initialization. In base 10 the expanded prefixes include both (1^d) and (1^{d-1}0). | Say “`2b` heap pops, including one leaf and the final stopping pop,” and describe the two prefixes if giving the search path. |
| N3 | Nit | Manuscript §1 C5 attributes the symbolic block-end asymptotic to “A4, C3.” The asymptotic in terms of the abstract β_b follows for every base from A4 and the block-end identities. C3 supplies its numerical value only over the certified range. | Label C5 “Paper proof (from A4 and the block-end identities).” Retain the finite certificate dependency when substituting the closed form in bases 3–16. |

## Independent derivation

### A — uniform profile and extreme half-open discrepancy

The repository defines extreme discrepancy by the supremum over half-open intervals `[u,v)` with `0≤u<v≤1`. With `A_N(t)=#{n<N : u_n<t}` and `Δ_N(t)=A_N(t)−Nt`, the interval count is exactly `A_N(v)−A_N(u)`, even with atoms at either endpoint. Thus `ND_N = sup_{u<v}|Δ_N(v)−Δ_N(u)| = sup Δ_N−inf Δ_N`. Approximate the supremum and infimum by two points and put them in increasing order. A finite-sample extremum need not be attained, so taking suprema matters. The star discrepancy instead satisfies `ND_N* = sup_t |Δ_N(t)|`. The uniform approximation to `Δ_N` controls its two extrema separately, which gives the oscillation of the continuous model for the extreme convention. [Repository discrepancy definition](../../docs/survey.md#distribution-terminology)

At a digit with `λ` digits remaining in integer `m`, put `s = m mod b^λ` and let `θ_m` be the expansion starting at `m+1`. The orbit point is `(s+θ_m)b^(−λ)`, with `0 < θ_m < 1`. For `b^λ t = a+τ`, its comparison to `t` is the complete count for `s<a` plus the tie count for `s=a` and `θ_m<τ`. The first `N` positions comprise all digits of `m<M` and the first `r≤k−1` digits of `M`. Depth `λ` therefore sees each integer in `[b^(λ−1),M)` once.

At depth `k`, the count is the clipped real length `b^(k−1) min((bt−1)₊,y−1)` up to at most one unit, so the centered contribution is `b^(k−1)G_y(t)` plus that error. At each lower depth write `M=Qb^λ+R` and `f=R/b^λ`. The first partial sweep has residues from `b^(λ−1)` to `b^λ−1`, the middle has `Q−1` complete sweeps, and the last contains `0,…,R−1`. Subtracting the expected count yields leading term `(b−1)b^(λ−1)g(t)`, partial-sweep term `b^λψ_f(t)`, and tie correction `K_λ−(Q−1)τ`. Rounding the two clipped real lengths down from `b^λt` to `a` costs between `−1` and 0 in each.

For the tie correction, `n=m+1` runs in one residue class modulo `b^λ`. In an `L`-digit group the grid spacing in mantissa units is `b^(λ−L)`. The actual comparison replaces `n/b^L` by `(n+θ_n)/b^L`. At most one counted grid point can be removed, because the shift is less than `b^(−L)`. Counting a half-open grid interval gives error of magnitude less than one. The inclusive `M` cutoff in the final group permits an upper error of one. The `L=λ` group gives at most one extra tie. Summation over complete groups and the final truncated group gives `K_λ = b^(k−1−λ)R_y(τ) − (bτ−1)₊/(b−1) + e₃ + Σε_L`, where `−2p < Σε_L ≤ p` for `p=k−λ`. Since `(bτ−1)₊/(b−1) ≤ τ`, subtracting `(Q−1)τ` and including the two rounding errors gives the signed bounds in M1 and hence the advertised `|E_λ| < 3+2p`.

The depth sum of the leading terms is `b^(k−1)h_y(t)−g(t)`. The tie corrections give the other terms of `b^(k−1)H_y(t)` up to a tail of absolute value at most `y/(b−1)<2`. Reindexing the partial sweeps by `j=k−1−λ` gives exactly `b^(k−1)Ψ_y(t)` since `{yb^j}=0` for `j≥k−1`. With `|g|≤1/2`, the leftover digits and top-depth rounding give the uniform bound `|Δ_N−b^(k−1)Φ_y| ≤ k²+3k−1/2`, with the strict conclusion of Lemma 1. This also covers an empty lower-depth sum for `k=1`, a block boundary with `r=0`, `τ=0`, and `t=1` by the zero endpoint values. Taking the difference of the two extrema proves `|ND_N−b^(k−1) osc Φ_y| < 2k²+6k` for every integer `b≥2` and `N≥1`. The quotient with denominator `ky−b/(b−1)` is an asymptotic rewrite for fixed `b` and large `k`.

### B — continuous profile and exact limit set

As functions of `t`, the individual `h_y(T^d t)` glue continuously through the radix discontinuities since `h_y(0)=h_y(1)=0`. For each `j`, the function `ψ_{{yb^j}}(t)` is jointly continuous through a sweep reset since the endpoint tents coincide at zero. Uniform geometric tails give joint continuity on `[1,b]×[0,1]` and continuity of `F_b`. At `y=1,b` all the tents vanish. The identity `h_b=b g` follows directly from the clipping formula, so `Φ_{b,b}=bΦ_{b,1}` and `F_b(b)=F_b(1)=β_b` exactly.

At `t=b^(−3)`, the first three weighted summands of `H_y` are each `−yt` and later ones are zero. The bound `ψ_f(t)≤t` gives `Ψ_y(t)≤tb/(b−1)`. Comparing with `Φ_y(0)=0` and dividing by `y` yields `F_b(y)≥b^(−3)(3−b/(y(b−1)))≥b^(−3)>0`. With `N=b^(k−1)(ky−b/(b−1))+O(k)` and `log_b N=k+O(log k)`, Theorem A gives `(log_b N)D_N=F_b(y_N)+o(1)`, uniformly across each block as `k→∞` for fixed `b`. Every grid parameter occurs at a cutoff `N=S(M)`, and these grids approximate every parameter including `b` by left approach. Compactness puts every normalized subsequential limit in the image of `F_b`. The intermediate value theorem gives the full closed interval `[min F_b,max F_b]`.

### C — binary Takagi and exact block constants

With `N=S_k=S(b^k)=(k−1/(b−1))b^k+1/(b−1)`, the profile has `y=1` and integer length `k+1`. Theorem A gives `D_{S_k}=β_b/(k−1/(b−1))+O(k²b^(−k))`. Grouping the series for Γ_b into length-`b` blocks bounds it below by `min B_b/(1−b^(−b))`. A periodic point with `T^b x=x` and `B_b(x)=min B_b` attains the lower bound.

For `b=2`, `g=-dist(·,ℤ)`, so Γ₂ is minus the Takagi function. If `φ=dist(·,ℤ)`, the pair `φ(x)+φ(2x)/2` equals `2x` on `[0,1/4]` and `1/2` on `[1/4,1/2]`. Reflection and periodicity give the upper bound `1/2` everywhere. Summing weighted pairs gives the bound `2/3`, attained at `1/3` where each unweighted term is `1/3`.

I checked the finite minimization with exact rational depth-first cylinder coverage, starting with the proposed periodic value as incumbent and without importing the audited script. On a depth-`d` cylinder the first `d` summands of `B_b` are affine on the interior, since the kinks of `g(T^i t)` lie on the depth-`(i+1)` grid. Both endpoint values extend continuously, so the smaller endpoint minus `(b^(−d)−b^(−b))/(b−1)` is a lower bound. Split only when this is below the candidate. At depth `b` the bound is exact. The check closed every base 2–16 and found no lower leaf, with `2b−1` splits including the root at each base. This independently confirms the audited heap's finite conclusion.

For the orbit with block `1^(b−2)01`, set `q=b^(−b)`, `a=b^(1−b)` and compare with the all-ones value `t₀=1/(b−1)`. The deficits in the orbit points, weighted by `b^(−i)` through one period, sum to `a(b−1+q)/(1−q)`. In evaluating `−g`, the affine formula `(1−x)/(b−1)` is exact except at the rotation beginning with zero. At that rotation, subtract `(1−bx)/(b−1)` with weight `b^(−(b−2))`. The combined increase for one weighted period is `a/(b−1)²`. Summing periods gives

```text
β_b = b(b−2)/(b−1)³ + b/((b−1)²(b^b−1)),  2 ≤ b ≤ 16.
β₁₀ = 1097393690/9999999999 = 80/729 + 10/(81·9999999999).
```

The fixed orbit of `1/9` gives `Γ₁₀(1/9)=−80/729`. The terminating point `0.111111111` already gives `−80/729−1/(729·10⁹)`, strictly lower. For the nonuniqueness in M2, each of the two decimal words with suffix `01` or `02` has one zero. On a depth-10 cylinder with exactly one zero, the slope of `B₁₀` is `−1+9/9=0`. The two adjacent cylinders therefore have equal minimum by continuity. Any orbit with each successive ten-digit block in those cylinders attains equality in the block reduction.

### D — exact decimal enclosures

For the fixed-parameter extrema I used a separate exact rational certificate that recursively covers `t∈[0,1]` by decimal cylinders until every cylinder meets fixed target bounds. On a depth-`d` cylinder the first `d` terms of `H_y` plus the exact `Ψ_y` attain their finite extrema at the ends and the interior kinks. The right-endpoint shift convention is valid because `h_y(0)=h_y(1)=0`. The residual range is bounded by `10^(1−d)/9` times the minimum and maximum of `h_y`. At rational arguments each shift orbit is eventually periodic, so the fixed witness evaluations are exact.

- **Lower bound for the limsup.** At `y=10/3`, all sweep fractions are `1/3`. The values of Φ at `1/3` and `1/10+1/9999` are `460/243` and `−233420009/899820009`. Their difference divided by `10/3` is `1936782989/2999400030 > 0.645723467`. The independent cylinder pass visited 311 cylinders including the root and proved `−0.259407444471 ≤ Φ ≤ 460/243`. The stated minimizing witness has value `−70040010007/270000000000 ≤ −0.259407444470`. Thus the claimed fixed-parameter enclosure and the exact maximum both hold.
- **Upper bound for the limsup.** The piecewise-linear `h_y` has minimum `−y/10` and maximum `max(0,(10/9)(y−1)−y²/10)`, since the only interior breaks are `1/10` and `y/10`. Add a sweep oscillation upper bound of `(10/9)/4`. If the maximum of `h_y` is zero, `F≤7/18`. Otherwise AM–GM gives `F≤(10/9)(109/90−2·0.2934)=14047/20250<0.6937`, using `0.2934²≤31/360`.
- **Upper bound for the liminf.** At `y=1035217/1000000`, a 211-cylinder pass certified `−0.064782900004 ≤ Φ ≤ 0`. The maximum is zero by the witness `t=0`. The exact witness at `t=10000000001/10^11` gives `Φ=−58304610002169521/900000000000000000 ≤ −0.064782900002`. In particular `F≤16195725001/258804250000<0.062579054`.
- **Lower bound for the liminf.** On an aligned closed decimal interval of length `10^(−m)`, bound `h_y(s)` from its two endpoint values and its possible kink at `y=10s`. For `j<m` take the sweep's endpoints in `[0,1]` and test its peak at `f=t`. The last endpoint may equal 1, where the tent equals the reset value at 0. Bound the summands from `j=m` onward by the geometric sum of `t(1−t)`. At the 16 stated candidate points and zero, put `L_t≤Φ_y(t)≤U_t`. Then `(max L_t−min U_t)/y₁` bounds `F₁₀(y)` below over the entire interval with right endpoint `y₁`. My rational coverage check at acceptance threshold 0.06255 produced 225 accepted leaves after 240 visits and verified adjacency from 1 through 10. The weakest bound was exactly `58298/931707 > 0.0625711` on `[1.03522,1.03523]`.

These checks prove the two requested enclosures. The strict upper margin to 0.6937 and the strict lower margin above 0.06257 give the note's all-large-`N` inequality via B. The exact extrema of `F₁₀` remain open in the submission.

## Priority and evidence

- **Schiffer (1986).** Bibliographic details and the published comparison in Becher–Graus support attribution of the `1/log N` order, including the all-large-`N` order in the later comparison. The publisher PDF download and the archive retrieval attempts were inaccessible. I could not verify Schiffer's exact statements, constants, or any finer profile directly from the full text. [Schiffer, Acta Arithmetica 47 (1986), 175–186](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/47/2/105033/en/publishing-house/journals-and-series/acta-arithmetica/all/47)
- **Becher–Graus (2024 preprint).** I checked §3, Theorems 1–2 and the end of §6 in the full text. Theorem 1 gives the upper estimate for cofinitely many `N`. Theorem 2 states the lower bound with constant `1/(3·10³)` for infinitely many `N`, and the proof explicitly records the stronger cofinite quantifier. [arXiv:2407.13114v1](https://arxiv.org/pdf/2407.13114v1)
- **Becher–Graus (journal version).** The author-hosted `champ.pdf` gives the upper and lower bounds for all sufficiently large `N` in Theorems 9–10, with lower constant `1/(2·10³)`. Remark 12 extends the order estimates to every base. I found no exact profile, normalized limit interval, exact block-end constant or Takagi identification in the checked versions. These are provisional priority comparisons, with Schiffer's full text and broader literature coverage still open. [Author-hosted full text](https://www-2.dc.uba.ar/staff/becher/papers/champ.pdf#page=4) · [Published article](https://www.tandfonline.com/doi/full/10.1080/00029890.2025.2583887)

A1, A2, A4, B1, B2, C1, the hand proof of C2 and the symbolic C5 are paper proofs. A3 and the auxiliary digit runs are finite measurements using exact arithmetic. C3–C4 require the finite minimization certificate in addition to the block argument, with C2 separately proved by hand. D1 is an exact function-extremum certificate. D2, D4 and D5 combine analytic reductions with finite exact bounds, while D3 follows from the analytic estimate and explicit rational arithmetic. C6, D6 and D7 are Open at their stated scopes. The Lean sketch contains placeholders and carries no kernel-verified evidence. A–D use zero external proof inputs. The papers cited above serve the priority comparison.

## Replay receipt and AST audit

On Windows with Python 3.13.13, both subprocesses exited 0 and produced empty stderr. Stdout was byte-identical with **4,627 bytes**, 24 LF bytes, zero CR bytes and **21 checks, 0 failures**.

```text
python -I -B scripts/phase65_w1_x_wildcard_opus.py
python -I -B -O scripts/phase65_w1_x_wildcard_opus.py
stdout SHA-256  5f4597ffa3a1b3efee24bfc97eadf125896fad44d3354ecdbdee4c1eeb3fc0ec
```

An independent `ast.parse` walk over 7,630 nodes found zero float/complex literals, zero float/complex constructor calls or name/attribute references, zero `ast.Div` nodes, and zero `ast.Assert` nodes. The A2 spot check ran 583,320 decimal, 540,672 binary and 156,365 ternary exact comparisons, totaling 1,280,357. Terminating thresholds can be compared from the finite windows because the true Champernowne tails after those windows are positive. In the finite extreme-discrepancy check, distinct windows fix the sort order, and any error from a window in each true count extremum is between zero and `N/b^W`. Their difference is therefore enclosed with radius `N/b^W`.

The two inputs were byte-identical before and after replay.

| Input | Bytes | SHA-256 |
|---|---:|---|
| `w1-x-wildcard-opus.md` | 28134 | `a8eac17065ac17d04bbfeff1e1260768ff06e394a2e7dda5d1c960708fa091eb` |
| `phase65_w1_x_wildcard_opus.py` | 26242 | `624af1508939a83a88a01c6d00ef5ccdbdc6db16f86f97df4039284f976aff0b` |
