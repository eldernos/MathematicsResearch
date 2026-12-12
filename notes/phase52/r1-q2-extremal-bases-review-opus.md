# R1-Q2-Opus: adversarial audit of W1-Q2 (extremal bases, Astra)

**Reviewer.** Opus (Anthropic), cross-provider review of an OpenAI (Astra) lane. **Cross-model AI review is not independent human peer review.** This review does not change any evidence label or benchmark status.

**Audited files.** [`w1-q2-extremal-bases-astra.md`](w1-q2-extremal-bases-astra.md) and [`phase52_q2_extremal_bases_astra.py`](../../scripts/phase52_q2_extremal_bases_astra.py), at working-tree state on branch `research/phase-52-classical-digit-obstructions` (HEAD `8b257de`, both files untracked).

## Verdict: **Accept with minor fixes**

I found no Critical or Major defect. Every mathematical step of the 85-sector Fourier dual (Eq. 1–3), the quarter-shifted finite-basis transfer, the extended Abel optimality and the late-perturbation argument checks out. Independent numerical replays agree. They use a different implementation, finer meshes, randomized measures and extremal bases. A deliberately sign-flipped control fails, so the replays can detect errors. The critique of Alzahrani (2016) holds, checked against the thesis text itself. The minor items below concern wording, labelling and provenance.

## 1. Verifier replay

| Check | Result |
|---|---|
| `python -I -B scripts/phase52_q2_extremal_bases_astra.py` | exit 0, stderr empty (0 bytes) |
| `python -I -B -O …` | exit 0, stderr empty (0 bytes) |
| stdout of both runs | byte-identical, 490 bytes, LF-terminated |
| script SHA-256 (before and after) | `7e1fac3ba21c8d58bb08f80c5a0650cb361dbe0d869368b45e473bda1835abef` (matches note) |
| stdout SHA-256 | `a6e9103b96305a4f052bcb0b428f9f996c99ff2331ae13ed6c8fc1d2468af4f3` (matches note) |
| Environment | Windows 11, CPython 3.13.13, about 3.4 s per run |

**Code inspection (line by line).**
- *AST audit.* The audit rejects `Assert`, `Div`, float and complex literals, the names `float`, `complex`, `eval`, `exec` and `__debug__`, and the attributes `__truediv__` and `__rtruediv__`. All checks go through `require` and raise `ValueError`, so the `-O` run executes the same logic. Only `ceil`, `comb` and `factorial` come from `math`. There is no `**` with a negative exponent. Every non-integer is a `Fraction`, and decimals are parsed from strings. I found no path that produces a float.
- *Machin enclosure.* An even number of terms (12) of the arctan(1/5) series gives a lower bound, and an odd number (5) of the arctan(1/239) series gives an upper bound. So `16·lo₅ − 4·hi₂₃₉` is a lower bound for π. The parities swap in `hi`. The script checks `PI_LOW < lo < hi < PI_HIGH`, and `PI_HIGH² < 10` justifies `π² ≤ 10` in the curvature bound.
- *Cosine table.* `cos_table(i)` approximates `cos(π i/DEN)`. The reduction modulo `2·DEN`, the reflection `|·−DEN|` and the sign flip for `i > DEN/2` are exact identities. `reduced_cos` evaluates the degree-20 Taylor polynomial at `x = PI_LOW·i/DEN ≤ π/2 < 2`. The terms alternate and decrease, so the remainder is at most `x²²/22! < 3.8·10⁻¹⁵`. Using `PI_LOW` in place of π costs at most `(PI_HIGH−PI_LOW)/2`. The floor costs less than one unit at scale 10¹². The total error is below 1.01 units, inside the budget of 2 units per term.
- *Mesh extrema.* `samples(F,h,·)[j] = cos(π[(F/4)(j/1024) + h/8])`. The interpolation remainder `h²/8·‖T''‖∞` with `‖T''‖∞ ≤ Σ|w|·10F²/16` gives `10·curv/(128·MESH²)`, as coded. Γ is sampled on all of `[0,2]` (2049 nodes) and W on `[0,1]` (evenness). Both margins are applied in the unfavourable direction.
- *Encodings.* `uncenter` maps `(F,h)` to `(F,h−F)`, since `π[f(t−½)+h/8] = π[ft + (h−F)/8]` with `f/2 = F/8`. A selected sector term is `(8ℓ, −2j, −10824·p_ℓ)`, which is `−c·p_ℓ cos(2πℓt − jπ/4)` in units of 10⁴. The sign is correct.
- *Integrals.* `projection_integral` uses `cos_table((4−F)·512) = sin(πF/8)`, so `s·sin(πF/8) − 2` units is a lower bound for either orientation. The weight factor is `8/(πF)`, a lower bound because `1/PI_HIGH` multiplies a positive quantity. The script requires a positive integral for **each** term, which is what the finite midpoint argument (§3) needs.

## 2. The 85-sector Fourier dual (Eq. 1–3)

- **sec(π/8).** `sec²(π/8) = 2/(1+cos(π/4)) = 4−2√2`, so `sec(π/8) = √(4−2√2) = 1.0823922003`. In exact arithmetic, `1.0824² = 1.17158976`. Then `4−1.0824² = 2.82841024` and `2.82841024² = 7.99990449 < 8 = (2√2)²`. Hence `1.0824 > sec(π/8)`. The script checks the same fact through the table, as `10824·(cos_table(512)−2) > 10⁴·10¹²`.
- **Projection inequality.** Suppose arg z lies in the closed sector centred at θ with half-width π/8. Then `Re(e^{−iθ}z) = |z|cos(arg z−θ) ≥ |z|cos(π/8) ≥ |z|/c`. This holds at boundary angles, where either index is valid, and at z = 0, where any index is valid.
- **Sign of Γ.** With `ν̂(f) = ∫e^{iπft}dν`, we get `Re(e^{−iθ}ν̂(2ℓ)) = ∫cos(2πℓt−θ)dν`. So `∫Γ dν ≤ am² + Σ_{ℓ>r}p_ℓ|ν̂(2ℓ)| ≤ am² + Pd`, using `σ̂(2ℓ) = 0` and `|ρ̂| ≤ ρ([0,2]) = d`. Each `cos(2πℓt−θ)` integrates to 0 on [0,1]. Lower-bounding `∫Γ dρ ≥ (a+P−L)d` gives `I−a ≤ Ld`. The derivation is correct.
- **Centred integral.** `∫₀¹cos(π[f(t−½)+h/8])dt = cos(πh/8)·2sin(πf/2)/(πf)`, and `s = (−1)^{⌊F/8⌋}` makes `s·sin(πF/8) > 0` for every F not divisible by 8. The sign data in `audit_phase51` is consistent, because `projection_integral` would fail on a wrong sign.
- **Prefix tree.** The script finds exactly one recorded prefix for each of the 4096 tuples. The prefix lengths are 5, 19, 37 and 24 (total 85), matching the note.
- **Eq. (3), exact replay.** The weakest row is `12`: `a=30824147`, `P=12200000`, `L=100023556`, `⌊I⌋=45312396`, all matching the note. Its bound is 1.1448483706, which exceeds B = 1.14484 by **8.37·10⁻⁶**. The margin is thin but certified exactly. The largest `(P−a+L+U)/L` over all rows is 3.4958 ≤ 4.
- **Independent float replay.** I evaluated every row with numpy on 131 073 nodes over [0,2] and replaced the closed-form integrals with 2·10⁵-point quadrature. The integrals agree within 4·10⁻³ on values near 10⁷. The weakest row is again `12`, with float bound 1.1448856. The certified bound is lower, as it should be, since the certified `a` and `L` carry the error budget.
- **Stress test of the chain.** I took 3000 random atomic measures, a third of them with atoms on the 1/8 lattice, which pushes arguments onto sector boundaries. For each I picked the row from the actual arguments of ν̂ and checked `∫Γdν ≤ am² + Σ_{ℓ>r}p_ℓ|ν̂(2ℓ)|`. There were **0 violations**, and the worst normalized slack was −0.076. In the control I flipped the sign of θ and found **562/3000 violations**. The sector convention is therefore exercised by the test and is correct.

## 3. The finite additive 2-basis transfer

- **Placement and supports.** For x ∈ A' ⊂ [0,n], the point `(x+¼)/N` lies in `[1/(4N), (n+¼)/N] ⊂ (0,1)`. Sums land at `(x+y+½)/N = y_{x+y}`, which lies in `(0,2)`. Sums with `x+y ≥ N` land in (1,2), where only `L` and `U` are used, and both are certified on all of [0,2]. Differences lie in `(−1,1)`, where W ≥ 0. The mass at `y_j` is `r_j/(2N)`. Together with `r_j + 1_{j∈2A'} ≥ 2`, this gives `ρ_N ≥ 0` as a measure with mass `d+e`.
- **Character sums.** `σ̂_N(2ℓ) = e^{iπℓ/N}·N⁻¹Σ_j e^{2πiℓj/N} = 0` whenever `N ∤ ℓ`, in particular for ℓ ≤ 6 < 7 ≤ N. This also gives zero σ_N-integral for the selected modes (ℓ ≤ 4).
- **Midpoint identity (the step flagged for scrutiny).** `∫_{y−h}^{y+h}cos(ωt+φ)dt = (2sin(ωh)/ω)cos(ωy+φ)`, with `h = 1/(2N)` and `ω = πf`. This equals `N⁻¹·(sin x/x)·cos(ωy_j+φ)` with `x = πf/(2N)`, so the identity is **exact**. Summing over j gives `∫₀¹ = (sin x/x)·N⁻¹Σ_j`. The largest F in any row is 47, so `f/(2N) ≤ 11.75/14 = 0.839 < 1`, which gives `0 < x < π` and `sin x/x ∈ (0,1)`. Since each term's own integral is certified positive, its midpoint sum is `(x/sin x)·integral ≥ integral`. The argument is valid term by term. The note's sentence is correct but terse (Minor 3).
- **Rearrangement.** Expanding the inequality on line 99 gives `I−a ≤ Ld + (P−a+L+U)e`, then `B < m²+4e ≤ (k'²+4k')/(2N)`. The algebra holds and uses only `e ≥ 0` and `d+e ≥ 0`, so `d < 0` is allowed as claimed. **Small N.** For k' = 1, N ≤ 1 and `2B = 2.29 < 5`. For k' = 2, N ≤ 3 and `6.87 < 12`. For k' ≥ 3, `12B = 13.74 < 21`. Finally `k'²+4k' ≤ k²+4k`.
- **Brute force on extremal bases.** Exhaustive search gives n(k) = 2, 4, 8, 12, 16, 20, 26 for k = 2,…,8. These agree with the known postage-stamp values for s = k−1 stamps. Every case satisfies `2B(n+1) < k²+4k`. For N ≥ 7 I also replayed the intermediate inequalities numerically: `∫Γdσ_N ≥ I`, `I−a ≤ L(d+Ke)` and `1+(I−a)/L < m²+4e`. They hold for these extremal bases and for 969 random covering bases. Those bases hit 31 distinct rows, with **0 failures**.
- **Asymptotics.** The finite bound alone gives only `limsup ≤ 1/(2B)`. Strictness comes from the weak limit together with β₂ > B. The script certifies that the minimum over finitely many rows is above B, so the strict claim is justified. Numerically `12500/28621 = 0.43674225219…`, and `√(28621/12500) = 1.51316886…`.

## 4. Nonmonotone Abel extensions

- **Step densities.** The square of a step measure is `a²δ₀ + (2af + f*f)dt`, and `f*f` is affine between pairwise sums of endpoints. On the J-mesh, `f*f(s/J) = b_{s−1}/J`, the tent-sum identity, matching `endpoint_pairs`. The exhaustive count 179 694 = 12·13³+8·9⁴+6·7⁵ checks out. The ray optimum `(u+Σc)²/(J·min)` is correct. The 128-cell witness and both one-sided counterexamples are verified in exact arithmetic by the script. This is a finite exclusion only, and the note states it that way.
- **The class f+u nonincreasing.** I read the Phase 51 lemma (§ "exact for nonincreasing densities"). It uses only that `H = aδ₀ + g dt` with g ≥ 0 nonincreasing on (0,∞), through the Stieltjes measure Π and the Bernstein function `ψ(s) = as + ∫(1−e^{−su})Π(du)`. It never uses monotonicity of f itself. When `g = f+u`, g is positive on (0,1], so extending it by zero keeps it nonincreasing. Π may have infinite total mass because of the t^{−1/2} singularity, and the truncation `Π_d = Π|_{[d,1]}` in the lemma handles that. When a = 0, the lemma uses `E_d = δ₀/ℓ_d`. Then `(μ−λ)*(μ+λ) = μ*μ−λ*λ ≥ 0` on [0,1], so `K*` gives the cumulative inequality. The infimum 4/π is attained in the class by λ itself (a = 0, g = 2u). **Example.** For a = ½ and f = 1+min(t,1−t)/8, we have `2af ≥ 1`, and `g' = ±1/8 + u'` with `|u'| ≥ 1/(2√π) = 0.282 > 1/8`. So g decreases while f rises and falls. The example is valid.
- **Late perturbations.** Since η = μ−λ is supported on [½,1], `η*η` is supported on [1,2]. An atom of η at ½ only creates an atom at 1, which lies outside [0,1). On [0,1), `2λ*η ≥ 0`, and convolving with λ gives `2·1_{[0,∞)}*η ≥ 0`. Right continuity extends this to every t < 1. At t = 1, `η([0,1]) = η([0,1)) + μ({1}) ≥ 0`, because λ has no atoms. The proof is correct, including both endpoints.

## 5. Priority and the Alzahrani (2016) comparison

I extracted the OhioLINK PDF with `pypdf`. Its SHA-256 is `07798b480a3de255f0a6da1e3e6e6e3cbc325d11e8369e611a60e917f3cc9c7d`, identical to the hash recorded in the note.
- p. 3: Theorem 1.1 reads `σ ≤ 0.45504`. The Remark attributes the conjecture `σ = π/8` to an unpublished note by Kevin Ford, motivated by a continuous analog. **Confirmed.**
- pp. 19–20: `M = max_{m/n∈[0,2]} Σ b_{2r+1} sin(m(2r+1)π/n)` and `B = Σ 4b_{2r+1}/((2r+1)π)`. Since `∫₀¹sin((2r+1)πx)dx = 2/((2r+1)π)`, we get `∫₀¹T = B/2`. Because `T(x+1) = −T(x)`, the maximum over [0,2] equals `max|T|`, and this also covers the requirement `T+M ≥ 0` used in (6.3). Hence M ≥ B/2 = 0.3206 in the continuum limit. **Confirmed.**
- (6.6): `σ ≤ ½·(ω(0)+ω(1)+2M)/(B+2M+ω(0)+ω(1)−a₀)`. p. 21 uses `ω(0) = 34/9`, `ω(1) = 0` and `a₀ = 1/4`. Its derivative in M has the sign of `B − a₀ > 0`. The thesis's own number comes from substituting M = H = 0.0910416766: exact replay gives **0.4550452314**, which shows that H was used as M. At M = B/2 the right side is **0.4593360**, above 0.45933 and in fact **above Yu's 0.4585**. The final value 0.4550452314 also exceeds the stated 0.45504. Both discrepancies are **confirmed**. (p. 21 also cites a nonexistent "(6.7)".)
- p. 17 of the thesis gives Yu (2009) as `σ ≤ 0.46972`, and its table lists Habsieger 0.4691 and Yu (2015) 0.4585. Kohonen's arXiv v2 introduction (HTML) states "Yu [5] recently proved that limsup n(k)/k² ≤ 0.4585", with k = |A| counting the zero. Finch v4 §2.20 (HTML) prints `0.2891 ≤ liminf ≤ limsup ν₂(k)/k² ≤ 0.45504`, with `{0,…,n−1} ⊆ S+S`, so it counts the first missing integer. These sources are consistent with the note's conventions.
- **Not independently accessed by this reviewer:** the AMS pages for Yu 2009 and Habsieger (HTTP 403), the Elsevier abstract for Yu 2015, Finch's bibliography entry for the thesis and his p. 26 in the PDF, and the Kohonen–Koivunen–Rajamäki constants. The Yu and Habsieger constants are corroborated only through the thesis and Kohonen.

## Findings

**Critical.** None.

**Major.** None.

**Minor.**
1. *Benchmark statement.* §5 of the note and the quadratic-digit paragraph do not say explicitly that the strengthened `√N` liminf for √2, φ and other quadratics changes **no** benchmark status (`BC-01`–`BC-04`, `BF`). Phase 51 says so. Add the sentence, in line with AGENTS.md.
2. *Provenance of priority sources.* Mark which bibliographic facts the lane read in a primary source and which it took from secondary quotation. Examples: Yu 2015's convention ("publisher abstract verifies…"), Finch citing the thesis on p. 26, and the KKR §6.1 constants 0.45851 and 0.41983. This reviewer could confirm only 0.4585 (via Kohonen and the thesis table) and 0.45504 in Finch v4.
3. *Midpoint sentence (line 97).* State the exact identity: the midpoint sum equals `(x/sin x)` times the integral, for each signed term separately. Also state the condition `f/(2N) ≤ 47/56 < 1`. As written, "the signed integral over [0,1] is positive" could be read as positivity of the total rather than of each term, and the argument needs each term.
4. *Thesis notation.* The thesis calls the quantity `B`, not `B_th`. Say that `B_th` is the note's own label, and that the printed `H` is a single evaluation of the sine sum at a grid point `m/n`, not a maximum.

**Nit.**
1. Line 88: write "along a further subsequence on which `k'/√(2N)` converges" before taking `lim`.
2. Line 55: the parenthetical "(also the degree-21 polynomial)" is confusing. The odd Taylor terms vanish, so say that directly.
3. The embedded AST audit is a syntactic screen. It does not catch, for example, `**` with a negative exponent or a `math.sqrt` import. Manual inspection found neither, but the note could say "syntactic audit".
4. The weakest-row margin over B is 8.4·10⁻⁶. Reporting it would show readers that the rounding to B = 28621/25000 is deliberate and tight.

## Reproduction (reviewer-local)

The verifier commands are given in §1. The independent checks used throwaway scripts in the reviewer's scratchpad, not repository files: a numpy row replay with random-measure and sign-flip controls, exact row replay, an extremal-basis brute force with a finite-chain replay, and thesis text extraction with `pypdf` plus exact replay of (6.6). No repository file other than this review was written. No Lean build, Hail access or git write was performed.

*Cross-provider AI review is not independent human peer review.*
