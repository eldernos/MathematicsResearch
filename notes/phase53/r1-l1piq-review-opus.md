# Phase 53 R1-L1PiQ · Cross-provider adversarial review of W1-L1, W1-Pi and W1-Q (Opus)

Reviewer lane `R1-L1PiQ-Opus` (Anthropic family) reviewing three OpenAI-family Wave I lanes. Base revision `fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8`, branch `research/phase-53-classical-radix-synthesis`, with the audited notes and scripts present as untracked files. This review edited only this file. It ran no `lake build`, no Hail command and no git write.

**Cross-provider AI review is not independent human peer review.** The verdicts below are an AI cross-check of the arguments and the replays. They do not change any evidence label or benchmark status.

| Lane | Author | Verdict | Critical | Major | Minor | Nit |
|---|---|---|---|---|---|---|
| W1-L1 (`ln 2` three-node numerator, engine cards) | Sol | **Accept with minor fixes** | 0 | 0 | 2 | 3 |
| W1-Pi (`π` hex/quaternary BBP, radix descent) | Astra | **Accept with minor fixes** | 0 | 0 | 2 | 3 |
| W1-Q (`√2`, `φ` binary convolution tail, ternary copies) | Sol | **Accept with minor fixes** | 0 | 0 | 2 | 2 |

## 0. Replay and independent source audit (all three lanes)

### 0.1 Dual-mode exact replay

Host: Windows 11 AMD64, CPython 3.13.13, working directory `C:\Users\chaos\MathematicsResearch`. Each script ran as `python -I -B <script>` and `python -I -B -O <script>`.

| Script | Exit (plain / `-O`) | stderr bytes | stdout | Byte-identical | Script SHA-256 (before = after = note) | Stdout SHA-256 (both modes = note) |
|---|---|---|---|---|---|---|
| `phase53_l1_log2_engine_sol.py` | 0 / 0 | 0 / 0 | 4,085 B, 41 lines, 41 CRLF | yes | `6b9c9b09b2a9934bcdf4c7b7be000f58332a08d119c8f160f91258edcaf60b15` ✔ | `0a5b5183be87da1e1045909bef1da2509d12a652865280a1ad82ef2f40156cca` ✔ |
| `phase53_pi_radix_bbp_astra.py` | 0 / 0 | 0 / 0 | 517 B, 7 lines, LF only | yes | `1e8e6cf1373ffcbd6b2fdc0ad890ae990b3711035436d23e5fee845b2c67471b` ✔ | `e06bb4f9c8247c74d6c7d802a9b45a0617946424eb4896e4f9ead56e87e1aee9` ✔ |
| `phase53_q_sqrt2_phi_sol.py` | 0 / 0 | 0 / 0 | 714 B, 11 lines, **11 CRLF** | yes | `42b2ddf3dccf050fadab01ebd438bc6e88ba3a74e81e449c8eab092c9d295574` ✔ | `0a67802c4ad147db0f353a3ea2d7b0c7d57998bb640c9e360e034f29536d5486` ✔ |

Script hashes were checked by `sha256sum -c` after all six runs. The L1 run took about 71 s here, against the note's 51 s, because six processes ran concurrently. The Pi and Q runs took about 1 s each.

### 0.2 Independent AST walker

My walker is separate from the embedded audits. It flags float/complex literals, `ast.Div`, `ast.Assert`, augmented `/=` and `**=`, non-stdlib imports (checked against `sys.stdlib_module_names`), float-valued `math` imports, references to `float`/`complex`/`eval`/`exec`/`__import__`/`compile`, float-valued attribute calls, and every `**` node.

- **L1:** no flags. Imports are `ast`, `fractions.Fraction`, `math.{gcd,isqrt,lcm,prod}` and `pathlib.Path`. There are 0 `Pow` nodes; exponentiation goes through the exact `power()` helper.
- **Pi:** no float or complex literals, no `Div`, no `Assert`, stdlib only (`ast, fractions, itertools, math.{comb,gcd,isqrt,lcm}, pathlib, sys`). The names `float`, `complex` and `getattr` appear only as type objects inside the audit function itself. None of them is called on data. All 43 `**` nodes have nonnegative integer exponents, so no int `**` can promote to float.
- **Q:** no flags. Imports are `ast, fractions, math.isqrt, sys`. All 18 `**` nodes have nonnegative exponents. `3 ** (n - 1)` is reached only with `n ≥ 1`, and `(-1) ** j` only with `j ≥ 0`. `Fraction.__floor__` is exact.
- **Hidden float paths:** none found. The only `int(...)` on a `Fraction` is in L1 `check_identity`, where `scale * a` is integral by construction. `pow(x, -1, m)` is a modular inverse.

## 1. W1-L1 · `ln 2` three-node numerator and engine cards (Sol)

### 1.1 Mathematical audit

| Claim | Check | Outcome |
|---|---|---|
| `(8/9)^{-1}(25/27)^{-2}(10/9)^4 = 2`, giving `ln 2 = -ℓ(-1/9) - 2ℓ(-2/27) + 4ℓ(1/9)` | 9·729·10000 / (8·625·6561) = 2 | ✔ |
| Term `j` equals `C_j / (j 3^{3j})` with `C_j = (1-4(-1)^j)3^j + 2^{j+1}` | Expanded the three signed terms by hand | ✔ |
| `C_j` is a unit at 2 and at 3; the deepest 3-term is `j = q`; the deepest 2-term is `2^{⌊log₂ q⌋}` | The depth of term `j` is `3j + v₃(j) < 3q + m` for `j < q` | ✔ |
| `v₃(L_q) = v₃(L_q − S_m) = −3q − m`, `v₂(L_q) = −⌊log₂ q⌋` | By hand, and exactly for m = 1..4 (my script) | ✔ |
| `Z_q ≡ 2^{q+1} + 3^{m+3}C_{q−1}/(q−1) (mod 3^{m+6})`, `v₃(Z_q − 2^{q+1}) = m+3`, `v₃(Z_q + 2) = m+1` (m ≥ 2), and `Z_3 − 16 ≡ 54 (mod 81)` | The valuation of the `h`-term is `3h + m − v₃(h)`. The endpoint is `5·3^q + 2^{q+1}`. LTE gives `v₃(2^{3^m}+1) = m+1` | ✔ |
| Integral for `9^d(L_q − x)`, `g(1) = 99/40`, `13/27 ≤ −g′ ≤ 5/9`, and the two-sided bounds on `K_d` | Rederived `−g′ = (5r − 6r²t + 5r³t²)/(1−r²t²)²` and the two sufficient inequalities | ✔ |
| Sharp shifted constant `K_{28}/288 ∈ (11/1280, 1/115)` at `q = 27, n = 38` | Exact `K_d` for q = 3, 9, 27, 81: 2.15650, 2.48362, **2.49228**, 2.48104. Each lies inside the paper bracket, and the maximum is at q = 27. The d ≥ 82 bound is 2.48169 < 2.49158 | ✔ |
| `E_L(q) = 32/(115(q+1)9^q)` is a uniform unshifted bound | Needs `K_d < 288/115`. Verified for d = 4 and 10 from the explicit upper bounds, and for d ≥ 28 by the script's check | ✔ |
| Band residue `[ℓL_q]_ℓ = 19/27` on `q/2 < ℓ ≤ q` | `1/9 + 4/27 + 4/9 = 19/27` | ✔ |
| Twelve-node band function: 0 on `(12,24]`, `18573/32768` on `(11,12]` | Computed independently: `Σ_{h=12} a z − ½Σ_{h=24} a z² = 11418/32768 + 7155/32768` | ✔ |
| Grouped dyadic: `[pG_q]_p = 1/2` and full cancellation of the `p`-pole in `2^kG_q − H_k` | The only `p`-term is `j = p` in the first node, and `2^{k−p} ≡ 2^{k−1} (mod p)` | ✔ |
| `[pA_{2q−1}]_p = 2/3`, so `[p(2^kA_{2q−1} − H_k)]_p = a_n/3` | `A_{⌊(2q−1)/p⌋} = A_1 = 2/3` and `2^k ≡ 2a_n` | ✔ |
| `B_n` sign, upper bound, `[pB_n]_p = −a_n` and `v₃(B_n) = −3q − m` | `k < 3q` gives `v₃(H_k) ≥ −m` | ✔ |
| Survival of both avoiding models (§4) | Δ = Pj/M changes no pairwise head difference. At most \|𝓕\| forbidden classes per ℓ \| M. `K − s < 1.155q` and `1.155 ln 2 = 0.8006 < 0.9`. The `D_k` lattice and fresh-prime lifts mod b² are preserved, and `3 ∤ M` | ✔ |
| Allowed sums `{5,6,8,9}` (2/5) and `{4,5,6,8,9,10}` (irrational) | Base-4 shift `n = k/2` takes both parities, so the words are {6, 9} and {5, 6, 9, 10}. Tails after two digits lie in [0.35, 0.65] ⊂ [1/3, 2/3]. This agrees with Phase 52 §3 | ✔ |
| Exact head differences and reduced denominators in the replay | `verify_proxy` checks the preserved difference at every k, denominator equality for all 5 (resp. 6) heads, the lifted band mod ℓ², the recurrence, and unchanged low ternary digits of `Z_q` | ✔ (finite) |
| Replay tallies | 1,916 shifts = 5+14+41+125+366+1365. Protected counts 2, 2, 12, 29, 92, 383. q = 9: n = 6, (8, 9, 2). q = 2187: n = 1366, word 4 = `10₄`. A_q safe count 681. Diagnostic table and margin 50550/2³² match the output | ✔ |

**Engine card provenance (§5).** All eight cards record every requested field:

- full 64-hex catalogue ID (the short `0006725d52cd` query is expanded in the bullet list);
- source revision `9a22456f…` with `dirty_scripts=false`;
- recorded checker SHA and replay checker SHA;
- `compatibility true` and replay status `verified`;
- per-card scope (identity, N, shift, margin);
- the listed missing hypotheses.

I confirmed locally that `9a22456f` is an ancestor of HEAD. I also confirmed that `scripts/arithmetic_engine/` changed heavily between `9a22456f` and `e885d655` (41 files, +10,335/−748). That accounts for the recorded and replay checker hashes differing. I did **not** re-run the engine replays, because the catalogue databases are on Hail and this lane forbids Hail commands. Those receipts are taken from the note as recorded.

### 1.2 Findings

- **Minor L1-1 (provenance clarity).** The recorded checker `a83fc68f…` and the replay checker `32dc53f4…` differ. `compatibility true` is the engine's own judgement. Add one sentence saying that the checker package changed between `9a22456f` and `e885d655` and that the engine's compatibility gate, not hash equality, accepts the old certificates.
- **Minor L1-2 (platform-specific stdout hash).** The stdout SHA is that of CRLF output from Windows text-mode `print`. This is disclosed ("41 CRLF line endings"), but a Linux/Hail replay will produce 4,044 bytes and a different hash. Either write through `sys.stdout.buffer` with `\n`, as Pi does, or record the LF hash as well.
- **Nit L1-3.** §1 says "the requested congruence holds" without stating it. Write `Z_q ≡ 2^{q+1} (mod 3^{m+3})` so the note is self-contained.
- **Nit L1-4.** (a) writes `4·3^m/3`; write `4q/3`.
- **Nit L1-5.** The §4 "Conditional" is equivalent to locating the actual anchored phase. It is labeled correctly and the OB-12 problem is marked **Open**. Consider stating outright that it is a reformulation, not a reduction.

**Evidence discipline.** The labels are correct: Paper proof, External input (PNT, DLMF), Conditional, Finite certificate and Open. No benchmark claim is made. **Verdict: Accept with minor fixes.**

## 2. W1-Pi · `π` hex/quaternary BBP rows and radix descent (Astra)

### 2.1 Mathematical audit

| Claim | Check | Outcome |
|---|---|---|
| Which μ constant was used | **η = 711/100 = 7.11**, which exceeds the Zeilberger–Zudilin bound μ(π) ≤ 7.103205334137… It is not 8. Any η > μ(π) gives some `c₀ > 0`, so this use is valid | ✔ |
| Separate heights `b, d ≤ 2^{8s/45}` | Lower bound `C b^{−2η}d^{−η}`: rechecked. The worst case over 1 ≤ \|a\| ≤ b is \|a\| = b, because \|a\|^{1−η}/b decreases in \|a\|. The exponent is `3·7.11·8/45 = 3.792 = 474/125 < log₂ρ = 3.79994` | ✔ |
| Shared height `Q ≤ 2^{4s/15}` | `r = (C′Q − A²)/(2AQ)`, the worst case is \|A\| = Q, and `2·7.11·4/15 = 3.792` | ✔ |
| Margin of the exponent | The argument works exactly when `η < 45·log₂ρ/24 ≈ 7.1249`. It **needs** the ZZ bound: Salikhov's 7.6063, or η = 8, would give 4.06 or 4.27 > 3.80 and fail | ✔ (see Minor Pi-2) |
| Original Phase 52 intervals: `2^{3s/32}`, `2^{9s/64}` | `6399/3200 = 1.99969 < 2` | ✔ |
| Upper bound `10E_s + U_s − L_s`; `π ∈ [A_s, A_s + 5·16^{−s}]` | `0 < a_j < 4` and `a₀ = 47/15` | ✔ |
| Square enclosure: measure ν, moments `m_j`, `Q_s` recurrence, `L_s < π² < U_s` | Rederived `m_j = 18 j!²/(2j+2)!` as a beta integral. Rederived `Q_{s+1} = 2(8z−1)Q_s − Q_{s−1} + 16t_s` from the Chebyshev recurrences. The script's `square_bounds` indexing matches `m_0…m_{s−1}` | ✔ |
| `a_j = (120j²+151j+47)/((8j+1)(2j+1)(8j+5)(4j+3))`, odd denominators | Expanded the product to `512j⁴+1024j³+712j²+194j+15` | ✔ |
| Small-grid claims at q = 3, 5 | Computed independently. q = 3: every `A_d` has min 0 and max 2. q = 5: end digits have min 2 and max 3, inner digits min 1 and max 4. The pair-exit example `S={0,1}, q=5, i=14` gives letters 2, 6, 9, 12, 15, all outside `B_S` | ✔ |
| Lean radix descent and the factor `(b^k−1)/(k(b−1))` | `NormalityChecker/DigitMassTransfer.lean:2417` is `radixDiscrepancy_descent` with exactly this constant. `ClassicalBarriers.lean:141` is the complementary `1 − D` inequality. `BinaryDiscrepancy.lean:11` is the definition | ✔ |
| Sharpness along actual orbits (§4) | Checked fiber bookkeeping (the exponent `k(j+1) − r` identifies `(j, r)`), `m ≤ b^{k−1} ≤ B/2`, the zero branch-sum, the uniform block suffix (it follows by differentiating `Σ_h g((z+h)/B) = 0`), the identity `V = εg + B^{−p}(1+εf_h)V∘T^p`, `pV_μ = Σ_{j<p} B^{−j}V∘T^j`, and the ratio `C_{b,k}(1−loss)/(1+e_p)` | ✔ |
| Clipped b = k = 2 bound: `D⁺(x;4) < 1 ⇒ D⁺(x;2) < 1` | `(D + min(1,2D))/2 < 1 ⇔ D < 1` | ✔ |
| Sharp `D⁻(x;16) < 1/3` threshold for a third recurrent digit; optima 2/3, 1/3, 1/2 | `G_Δ = max(1−Δ/3, Δ/6)`. The oscillation `Σ\|2^{−i} − Δ4^{−i}\|` equals 2/3, 1/3, 1/2. The values 0 at the outer endpoints lie between `−s/3` and `1−t/3`. The liminf direction (`D⁻`) is the correct, weaker hypothesis | ✔ |
| Quantitative version with `(1−Δ/3)16^{−L}` erosion | Both the outer gap and the first-level gap shrink by `(s/3 + 1 − t/3)16^{−L}` | ✔ |
| Aligned base-36 Stoneham law | The outline is sound: the limits are taken in the right order (k, then W), and the window double-counting is `O(W²)`. It depends on the Phase 52 arithmetic theorem, which I did not re-derive | ✔ (outline) |
| Replay tallies | A-hits 56, 36, 45, 35. Pair exits 72, 64, 68, 75, 82, 79. M = 255255. 1,120 grid counts = 7·16·10. 5,184 descent prefixes. Ratio 943/696. 20 fibers, p = 13. 58 Stoneham pairs. Hex prefix `243F6A88` | ✔ |

### 2.2 Findings

- **Minor Pi-1 (explicit examples).** The 1/3 threshold is shown to be sharp only by an almost-sure random construction with fair `ξ_i`. An explicit witness is available and should be named. Take `ξ` to be any binary-normal sequence, such as binary Champernowne, and `x = s/3 + Δ Σ ξ_i 4^{−i}` with `Δ = 2`, which uses only the digits {0, 2} or {1, 3}. Binary normality gives aligned base-`2^h` normality, so the `T_{4^h}` orbit equidistributes for the Cantor law for every h, and `D(x;4^h) → 1/3`.
- **Minor Pi-2 (state the μ dependence).** The note should say that the exponents 8/45 and 4/15 require `μ(π) < 45 log₂(7+4√3)/24 ≈ 7.1249`. Only the Zeilberger–Zudilin bound currently meets this, and the margin is about 0.02.
- **Nit Pi-3 (audit hardening).** The embedded `audit()` has no import whitelist and catches only direct-name `float(`/`complex(` calls, not attribute calls or aliases. My independent audit is clean, so this concerns robustness only.
- **Nit Pi-4.** The q = 3 and q = 5 extrema stated in §3 are not asserted by the script; it checks only `min > 0` and `max < q`. Add exact assertions. I verified the values independently.
- **Nit Pi-5.** The note opens with (a)–(f) before its `#` title. Put the title first.

**Evidence discipline.** Labels are correct: Paper proof, External input (ZZ, BBP), Conditional, Finite certificate and Open. "No benchmark status was changed" is stated. **Verdict: Accept with minor fixes.**

## 3. W1-Q · `√2`, `φ` binary convolution tail and ternary copies (Sol)

### 3.1 Binary true-convolution theorem (step-by-step)

Every step below was rechecked.

1. **(2)** For ordered `(i,j) ∈ A_h²` with `i ≠ j`, the pairs `{i, j+h}` and `{j, i+h}` are distinct and share the sum `i+j+h ≤ 2N`. At most one of them is diagonal, so that column has `r ≥ 3`. The map `(i,j) ↦ (i, j+h)` is injective into ordered pairs in such columns. Hence `D_N(D_N−1) ≤ H_N ≤ 3Σ(r_j−2)_+`, using `r ≤ 3(r−2)` for `r ≥ 3`. ✔
2. **(3)** The fiber `F_s = {i ∈ E : s−i ∈ E} ⊂ A` for `s ≤ N` has `|F_s| = r_s`. The map `i ↦ s − i` sends `F_s ∩ F_t` into `A_{t−s}`. Bonferroni then gives `Σ r_s ≤ S(N) + C(m,2)D_N`. ✔
3. **(4)** A nondiagonal representation has one entry in `(s/2, s)`, and each such entry gives at most two orders. ✔
4. **D_N = o(√N)** follows from (2) and the Phase 52 asymptotic `Σ|r−2| = o(N)`. This holds uniformly in h, including h depending on N. ✔
5. **Bounded number of high columns.** If `m > c/ε` columns had `r_s ≥ ε√N`, then (3) would give `mε√N ≤ c√N + o(√N)`, a contradiction. ✔
6. **Maximum.** `κ = (2−√2)c ≈ 0.5858c ∈ (c/2, c)`. ✔
7. **Squared-sum lemma.** For a nonnegative vector with sum at most c and maximum M, the squared sum is at most `max(Mc, M² + (c−M)²)`. This gives `M* = (8/π)(9−6√2) = 1.31072 < 2`. ✔
8. **(6)** The Phase 52 input, checked in the source: `w2-ex-q-sectors-degree-d-sol.md` §5 states "limsup of at least 2" for `N^{−1}Σ_{j≤N, r_j>R}(r_j−2)²`, for every fixed R. Then `limsup(A−B) ≥ limsup A − limsup B`. ✔
9. **(7)** On columns with `K < r < ε√N`, `(r−2)² < ε√N(r−2)`. So the normalized absolute tail has limsup at least `(2−M*)/ε`, which tends to +∞ as ε → 0. This strengthens Phase 52's bound `√π/2`. ✔
10. **Column-scale gap corollary.** The dyadic summation of (5) at threshold `η/√2` and the `(ε/η)²` estimate are correct. Hence there are infinitely many `s` with `K < r_s < η√s`. ✔
11. **Carry corollary.** `r_j − 2 = 2D′_{j−1} − D′_j − Ba_j`, together with the weighted domination factor `1 + (3K+|B|)/K`, gives the statement for each deviation, counted at most twice. ✔

**Does it genuinely use the true convolution `r_j = Σ a_i a_{j−i}`?** Yes. Steps 1–3 use the support itself: difference sets, reflection fibers and their injections. A coefficient array alone does not have these. **Does it fail on BA-237's synthetic pulse model?** Yes. 1024 peaks of height `2^{j−1}−2` total about `512·2^j`, while (3) allows at most about `c√2·2^j ≈ 2.26·2^j`. The peaks give a normalized squared error of 128, against M* < 2, and their absolute error is `O(√N)`, which violates (7). The replay confirms that the true columns at the pulse cuts reach at most 12 < 126 for all four orientations. The theorem is labeled **Conditional (binary saturation)**, which is correct. The target strictness remains **Open**, as stated.

The split-bit example is also correct. `P₀ + P₀` consists of the numbers whose base-4 digits lie in {0, 1, 2}, a set of density zero, so `r = 2` on density one. `D_N ≥ 2^{j−1} − 1` and the column `(4^j−1)/3` has at least `2^j − 2` representations. The value `y ≥ 3/4` lies outside all four roots. The polynomials `(2,−1), (−4,2), (1,−1), (−3,1)` are correct for `√2−1`, `2−√2`, `φ−1`, `2−φ`.

### 3.2 Ternary theorem

- **Approximation.** `u = qx − a`, with `|u| < 3^{−ℓ}` because the two fractional prefixes sum to `1 − 3^{−ℓ}`. Then `Q = −Dqu + u² ≠ 0`. ✔
- **`ℓ ≥ n+p`.** `|Q| < (20/7)(4/3) + 3^{−4} < 4`. Modulo 3, `Q ≡ 1` or `9 | Q`. Modulo 2, q is even, so `4 | Q` or Q is odd. Only `Q = 1` survives. ✔
- **`φ`.** For p even, `q ≡ 2 (mod 4)` and `Q ≡ 3 (mod 4)` for odd a. For p odd, `q ≡ 4 (mod 8)` and `Q ≡ 5 (mod 8)`. Hence `ℓ ≤ n+p−1`. ✔
- **`φ`, odd `p ≥ 3`.** `|Q| < 3·(56/25)·(28/27) + 3^{−6} = 6.97 < 7`, which leaves `{−5, −2, 1, 4}`. I recomputed `a² − aq − q² mod 16` for `q ≡ 4 (mod 8)` over all a: the residues are exactly `{0, 5, 12, 13}`, disjoint from `{11, 14, 1, 4}`. Hence `ℓ ≤ n+p−2`. ✔
- **`√2`.** Pell reduction. `g ≡ 2√2` and `g² ≡ −1 (mod 3)`, so `v₃` of the `√2`-coefficient of `g^{2m}` is `1 + v₃(m)` (checked to exponent 360). So `h ≥ 2·3^{n−1}` and `q > 3^{m₀−1}`, against `q < 3^{n+p+1}`. The ceiling holds whenever `n+p+2 ≤ 3^{n−1}`. ✔
- **Explicit model.** The construction has exponential complexity (all `2^k` words of length k appear in the lexicographic payload) and is aperiodic. Its balanced signs alternate because the balanced digit is `b_{n+2} − b_{n+1}`. Fixed-period runs are short by the Thue–Morse parity witness at `i = 2^m − d`. The complementary copy has length exactly `2n_k`: the next digits are 0 and 0. With `p = n ≥ 3`, both ceilings give `ℓ ≤ 2n − 1`, which excludes the model. The cuts are 64, 1280, 21504 and match the replay. ✔
- **Replay.** 6,127, 6,246 and 2,941 cut pairs. The array-truncation edge cannot give a false pass: a truncated run would already reach length at least `n + p`.

### 3.3 Findings

- **Minor Q-1 (undisclosed CRLF).** The 714-byte stdout contains 11 CRLF line endings from Windows text mode. The note says "byte-identical at 714 bytes" but does not mention CRLF, so a Hail/Linux replay will give 703 bytes and a different SHA-256. Disclose the line endings, or switch to `sys.stdout.buffer` with LF.
- **Minor Q-2 (audit hardening).** `audit_source` whitelists modules but not names, so `from math import sqrt` would pass it. My independent audit confirms that only `isqrt` is imported. Whitelist names as L1 does.
- **Nit Q-3.** (f) and §2 say the ceilings "exclude" the §1 model. In fact one cut `n ≥ 3` already excludes it, which is stronger than "arbitrarily large n". Say so, so a reader does not overestimate what the infinite hypothesis contributes.
- **Nit Q-4.** The `√2` ceiling needs `n+p+2 ≤ 3^{n−1}`, which leaves out `n ≤ 2` entirely. A one-line remark would help.

**Evidence discipline.** Labels are correct: Paper proof, Conditional for the saturation results, Finite certificate and Open. "No benchmark status changed" is stated. Finite convolution data are presented as measurements. **Verdict: Accept with minor fixes.**

## 4. Benchmark and evidence discipline (all lanes)

- No lane changes or proposes a change to any entry in `docs/benchmarks/classical-constants.toml` (BC-01…BC-50) or the arithmetic-family benchmark. The working tree shows only untracked Phase 53 notes and scripts.
- Every infinite conclusion is a **Paper proof**, **Conditional**, or depends on a named **External input**: PNT for L1, Zeilberger–Zudilin and BBP for Pi, Phase 52 saturation asymptotics for Q. Every finite run is a **Finite certificate**. OB-12, the third-recurrent-digit question for π, and both W1-Q targets stay **Open**.
- Each note states that self-review and cross-model review are not independent human peer review. This review adds: **cross-provider AI review is not independent human peer review**.

## 5. Scope of this review

- **Re-derived by hand or by exact computation:** every displayed identity, valuation, constant and congruence named in the tables above.
- **Taken as cited, not re-derived:** Phase 41 (twelve-node schedules and positivity on `(0,11]`), Phase 50 (BBP tail window), Phase 51 (arcsine identity) and Phase 52 (the saturation asymptotics and the Stoneham arithmetic theorem).
- **Taken from the note, not replayed:** the eight Hail engine receipts, because this lane forbids Hail commands.
