# Referee report R1-E3b: Euler's greedy chain after a near doubling (Phase 65 Wave I, E3b)

Referee: R1-E3b-EulerGreedy-Opus (Claude Opus 5.5). I acted as the cross-provider skeptical referee for team W1-E3b-EulerGreedy (Codex Astra). **This cross-provider AI review is internal review. It is not independent human peer review.**

Under review on `research/phase-65-classical-repetitions`, input tree `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both files are untracked deliverables:

| File | Bytes | SHA-256 | CR bytes |
|---|---:|---|---:|
| `notes/phase65/w1-e3b-euler-greedy-astra.md` | 37847 | `f7fe7fc9457f34d4944cc24980640821d67b61e5fbc923c8c84ac6530bdea87c` | 0 |
| `scripts/phase65_w1_e3b_euler_greedy_astra.py` | 20715 | `25f39cdfd987820bd3d5a5c3238011849fd49d049e47dd5801e7d074730799c3` | 0 |

**Verdict: Accept with minor fixes.** The findings are **Critical 0, Major 0, Minor 1 and Nit 7**.

The headline claim (1) excludes consecutive exceptional waits throughout the strip `max(d, m) ≤ c_b n^(1/80) (log n)^(79/80)` below doubling. It survived three checks:

- a line-by-line hostile re-derivation (§2 of this report);
- an adversarial LLL attack on the separation lemma (7) (§3.2);
- an exact-polynomial re-audit of the 109-polynomial Newton certificate (§3.3).

I found no circularity and no dropped error term. The one Minor finding asks for a scope sentence. Result (1) is asymptotic, and its constants are not computed. Under the constants displayed in §3 of the note, it applies only at astronomically large n, so the effective content is the k ≥ 4096 cubic-range version. The verdicts for OB-15 (Open) and OB-16 (Open) and the conclusion "no benchmark change" are correct.

## 0. Replay receipt

I ran the two required commands from the worktree root on Windows AMD64 with CPython 3.13.13:

- `python -I -B scripts/phase65_w1_e3b_euler_greedy_astra.py` exited 0 after 20.9 s of wall time.
- `python -I -B -O scripts/phase65_w1_e3b_euler_greedy_astra.py` exited 0 after 20.5 s of wall time.
- Both stderr streams are empty: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Both stdout streams are **774 bytes** with 8 LF-terminated lines and **0 CR bytes**. Their SHA-256 is **`92cd4b003bed3086bac7b635460f761501c535e8c31176865fe464c60da92b58`**, and `cmp` shows the two streams are byte-identical. This matches the "LF stdout" row of the note.
- I also computed the CRLF variant, which was **not observed**. It would be 782 bytes with SHA-256 `8236648b951f4c0eb9a811398ce5515b042fda88b3e1182a6c2ea9850c62e830`. The verifier writes ASCII through `sys.stdout.buffer` with `"\n"`, so the observed digest does not depend on the platform's newline convention.

I made a cross-platform replay on Hail (Linux x86_64, CPython 3.14.4). The source went over SSH into an anonymous `memfd`, so no file was written on Hail.

- The remote source digest was `25f39cdf…c799c3`.
- Both modes exited 0 with empty stderr.
- Both stdout streams were byte-identical to the Windows stream: 774 bytes and the same SHA-256.
- Wall times were 12.0 s for the plain run and 10.9 s for the `-O` run.

The audited files were not modified. Their SHA-256 values were identical before and after all runs. The verifier is pure ASCII. The note has 0 CR bytes, ends with LF and contains 31 non-ASCII UTF-8 bytes. I ran Python with `-B`, so no bytecode was written: `scripts/__pycache__` contains no `phase65` entry. The only file this review creates in the workspace is this report.

Every stdout line matches the note:

- **Ranks.** The triples (h, degree, best bits) are (4, 1, −17), (8, 1, −7), (12, 1, 1), (16, 1, 5), (20, 1, 11) and (24, 1, 11), and the Newton roster has 109 polynomials.
- **Near-miss grid.** Base 2 gives flags `[1280, 16, 5, 1, 3, 656]` and extras `[(1,1),(1,4)]`. Base 3 gives `[1280, 8, 1, 0, 1, 640]` and extras `[(1,1)]`.
- **Frozen prefix.** In base 2: seed 277, K = 9, 71 edges, 379 changes, near pair `(452, 456, 465, 263, 4)`, millionth floors `(32108, 36396)`, Padé indices (39, 39). In base 3: seed 277, K = 5, 129 edges, 490 changes, near pair `(705, 707, 712, 160, 4)`, floors `(73189, 65435)`, indices (81, 81).
- **Boundary cells.** Base 2: start cell [102869, 102897), 28 eligible starts, 17 delayed, minimum `(102870, 102873, 102882, −334)`, height 102874 bits against a 68-bit cap. Base 3: [64904, 64921), 16 eligible, 9 delayed, minimum `(64908, 64913, 64918, 161)`, 102889 bits against 68.
- **Controls.** K = 8152 in base 2 and K = 5142 in base 3, each with 52 resets and 1228 doublings.

The note reports Windows wall times of 23.502 s and 23.633 s and Hail times of 11.575 s and 11.787 s. My timings differ, as timings do, and timing is not part of the certificate.

## 1. Independent AST audit

I used my own `ast` scanner, separate from the verifier's guard.

| Check | Count |
|---|---:|
| `float` or `complex` literals | 0 |
| `float(...)` or `complex(...)` calls, and names or attributes `float`/`complex` | 0 |
| `ast.Div`, including augmented `/=` | **0** |
| `ast.Assert` | **0** |
| `eval`, `exec`, `compile`, `__import__` | 0 |
| `**` nodes | 18, each with a nonnegative integer literal exponent |
| calls to the builtin `pow` | 1, inside `power()`, guarded by `type(n) is int and n >= 0 and type(a) is int` |
| `//` and `%` | 27 and 5 (integer operations) |

The imports are `ast`, `sys`, `bisect.bisect_right`, `fractions.Fraction`, `functools.cache`, `itertools.permutations`, `math.gcd`, `math.isqrt`, `math.lcm` and `pathlib.Path`, all exact. The script has no `assert` statements, so `-O` cannot remove any check. Every check raises `ValueError` through `require`. The built-in self-test rejects CR bytes in its own source, rejects all 12 negative fixtures and trips the guard on `power(2, -1)`.

## 2. Hostile re-derivation of the claims

### 2.1 Section 1: the frozen chain, carries and reduction

- **Consecutive nonhits.** Here `P_{j+1} − bP_j = bR_j − R_{j+1}` has absolute value below `(b+1)η = 1`, so it is 0. ✔
- **Delayed hit.** Since `|bR_{t−1}| < bη < 1` and the distance of `bR_{t−1}` to ℤ equals `f_t ≥ η`, we get `b^(t−u) f_u ∈ [η, bη)`. For an immediate hit, `η ≤ f_u ≤ 1/2 < bη`. This gives `η b^(u−t) ≤ f_u < bη b^(u−t)` in both bases. ✔
- **Carry.** From `D q_u = q_v`, `Y = D f_u = c + εR_v` with `c = ε(P_v − D P_u)`. ✔
  - In (2), the first two clips are the first-hit envelope scaled by `W = b^K`, since `Y = W b^(t−u) f_u`. The last two say exactly that u and v are exceptional. As the note says, they are necessary for a double exception and, for actual remainders, sufficient. ✔
  - Being exceptional forces the lag `8(t−u+1) > 7u`. ✔
- **Eventual d ≥ 0.** We have `q_n f_n < sbη b^d`, so d ≤ −1 would give `q_n f_n < sη ≤ 1/2 < 5/2 − ε`. ✔ The Kernel-verified input is `euler_smooth23_floor_five_halves` ([ComplementaryRadixBounds.lean:2089](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089)), with `q = s·2^u·3^v`. Instantiate it at (s, u, v) = (1, n, 0) for b = 2 and (2, 0, n) for b = 3. The file has no `sorry`, `admit` or `axiom` tokens.
- **Bookkeeping identities.** The following all check. ✔
  - the cocycle `C(i,l) = b^(u_l−u_j) C(i,j) + C(j,l)`;
  - the telescoped sum `C(i,j) = Σ b^(u_j−u_{a+1}) ε_a c_a`;
  - the factorial identities for `L_{a,h}`;
  - `0 < B_h e − A_h < 1` for h ≥ 1. This fails at h = 0, which the note correctly excludes.
- **Reduction.** If `b^g | P_u`, then `P_{u−g'} = b^(−g')P_u`, `R_{u−g'} = b^(−g')R_u` and `f ≤ 1/(2b) < η` for 1 ≤ g' ≤ g, hence `t(n_i) = t_i`. ✔
  - If `g_{i+1} ≥ K`, then `f_{t_i} ≤ b^(−K)/2 < η`, which contradicts the hit at `t_i`. Hence `m = K − g_{i+1} ∈ [1, K]`. ✔
  - Identity (3) follows by substituting `P_{u_a} = b^(g_a) P_{n_a}`. ✔
  - The convergence `n_i → ∞` is uniform in N. If `n < n_0`, then `f_{n_i} ≥ min_{n<n_0} f_n` bounds `g_i`, so `n_i ≥ u_i − G_0`. ✔

### 2.2 Section 2: the Padé products and identities (4)–(6)

- **Padé data.** The recurrences hold, and the determinant `E_k Q_{k−1} − Q_k E_{k−1} = 2(−1)^(k−1)` holds for all k < 4999 by exact check. From the determinant, `Q_{k−1}I_k + Q_k I_{k−1} = 2` and `I_k < 2/Q_{k+1}`. ✔
- **Common Möbius step.** Both x and w satisfy `r ↦ 1/(A + r)`. The w case uses `I_{k−1} = A I_k + I_{k+1}`. ✔
- **Transport (4).** I re-derived it by hand from `1/(x'−w') = −(A² + A(x+w) + xw)/(x−w)` and the two companion formulas. ✔
  - The 3×3 block has determinant 1.
  - Its inverse `(a,h,c) ↦ (−c, 2Ac − h, −a + Ah − A²c)` equals the verifier's `step(back=True)`.
  - In my own code, `F(z+4) = T(z)F(z)` and its inverse hold exactly at 7 values of k, with e replaced by each of 4 rationals. The identity is algebraic in e, so this is a valid test.
- **Identity (5).** From `2(q,p) = a(Q_k,E_k) + h(Q_{k−1},E_{k−1})` we get `2R_n = (−1)^k (a I_k − h I_{k−1})`. Then multiply by `2q` and use three relations:
  - `1/(x−w) = Q_k I_k/2`;
  - `(x+w)/(x−w) = (Q_{k−1}I_k − Q_k I_{k−1})/2`;
  - `xw/(x−w) = −Q_{k−1}I_{k−1}/2`. ✔
- **Identity (6).** `L·F = −2s b^(D+) C + 2 b^(D−) q_n R_n`. The e-terms and the `P_n`-terms match because `D− − D+ = m − d = r − 2n`. ✔
  - The identity is algebraic in e, so testing it exactly at rational endpoints is a valid check.
  - L ≠ 0 because (a, h) ≠ (0, 0).
- **Height in (6).** The bound holds. ✔
  - `|C| ≤ bη b^m + 1/2 < 2b^m`, from `C = b^(r−n) R_n − R_r`;
  - `|a| ≤ Q_{k−1} f_n + q I_{k−1} < (1 + 2s(z+3)) b^(d/2) ≤ 8(z+2) b^(d/2)`;
  - `|h| ≤ q I_k + Q_k f_n < (2s+1) b^(d/2)`;
  - `D− + d = D+ + m = max(d,m)`.
- **Independent exact check (my code).** I tested identity (6) and the height bound at both factorial endpoints for every n ∈ [60, 900) and m ∈ [0, 12], which is 10,920 pairs per base. All passed. The worst ratio of height to bound was 0.062 for b = 2 and 0.233 for b = 3.

### 2.3 Section 3: the separation lemma (7)

**Rank argument.** Every step is airtight:

1. The symmetric-matrix model `B ↦ −S B Sᵀ` with `S = [[A,1],[1,0]]` checks entrywise.
2. The determinant is preserved because `det(S)² = 1`.
3. An invariant plane gives an invariant line by orthogonality, since the form has constant coefficients.
4. A primitive generator forces a constant λ, because T is unimodular.
5. `det B(z+4) = λ² det B(z)` forces det B to be zero or a nonzero constant.
6. The quadratic therefore factors over ℂ(z), and S permutes its factors.
7. In both the permuted and the unpermuted case, two shifts give `v(z+8) = μ S(z+4)S(z) v(z)`.
8. Since `S(z+4)S(z) = [[(A+4)A+1, A+4],[A, 1]]`, this yields both displayed equations.
9. The degree contradiction holds for μ = 1 and for μ ≠ 1.
10. The graph-and-kernel argument then gives an orbit span of dimension 4, so the first four iterates are independent.

**Construction.** The construction checks.

- **Triple of F.** Its last three coordinates are `(a_0, −1 + 2x a_0, −x + x² a_0)` with `a_0 = 1/(x − w)`, and their Laurent coefficients are integers. Truncating after M levels changes nothing through degree M, because each inversion delays a difference by two degrees.
- **Disk bound.** The note bounds the offsets by `4M + 6 = 18l + 6`. On `|1/z| ≤ 1/(64l)` this gives `|offset/z| ≤ (18l + 6)/(64l) < 0.31` for l ≥ 4, so every normalized denominator has modulus at least 1/2. This gives the Cauchy bound `2(64l)^j`.
- **Tail.** Replacing both tails costs `(4/z²)^M`.
- **Siegel count.** The note needs `98 > 97.5`, and the inequality is not merely asymptotic. Comparing logarithms, the left side of the counting inequality exceeds the right side by more than `l(l/2 + 25)·log(128l) > 0` for every l with D = 7l/2 an integer, using `log(7l + 3) < log(128l)`. The verifier does not check this inequality, and it does not need to.
- **Remainder.** Here `(D+1)B(128l)^(M+1)` equals `(128l)^((32.5+o(1))l)`, so the stated exponent 33 is a valid upper bound.

**Evaluation.** All the bounds check.

- After row reduction the determinant degree is at most `D + Σ_{r=1..3}(2r − l − 1) = l/2 + 9`. The maximum comes from pairing the first-coordinate row with column 0.
- With l/2 + 11 translates, some translate is nonzero, and the shift range is at most `l/4 + 8`.
- The error exponent is `(l/2+16) − (l+1) + (33/80 + o(1)) l = −7l/80 + 15 + o(l)`, which is at most `−l/16` for large l.
- `|P(z+4j)| ≤ z^((3.85+o(1)) l) ≤ z^(4l)`.
- Finally, if (7) failed, then `|L·U_j| ≤ z^(−l) + 4z^(−l/32) < 1` for all four columns. These are integers, so L = 0. ✔ Three error terms would suffice, because the first coordinate of `U_j − P(z+4j)F(z)` vanishes.

**The exponents 1/80 and 79/80.** Write l ≤ z^θ. With error target −1/16, the margin requires `−1/2 + 33θ < −1/16`, that is, `θ < 7/528 ≈ 1/75.4`. So 1/80 is valid, with slack. Next, `z ≍_b n/log n` from `log Q_k = k log k + O(k)` together with `n ≤ t(n) ≤ 2n`. Then `z^(1/80) log z ≍ n^(1/80)(log n)^(1−1/80)`, so the exponent 79/80 is exact. ✔

### 2.4 Section 4: deriving (1), the explicit version and the broad interval

- **Deriving (1).** The choice `l ≥ 32 log_z(64(z+2)² b^(max(d,m)))` gives `‖L‖ ≤ z^(l/32)`.
  - `l ≤ z^(1/80)` follows from `max(d,m) ≤ c_b H(n)` when c_b is a small multiple of `1/(32 log b)`. The other factor comes from the ≍ constant relating `z^(1/80) log z` to H(n).
  - `−log_b f_r < 5l log_b z + (d−m)_+ + log_b 2s = O_b(log n + d + m)`.
  - The first-hit bound `f_r < bη b^(r−t(r))` gives `t(r) − r < 1 + log_b(η/f_r)`.
  - Hence (1) holds uniformly in m. ✔
- **Explicit version.** Each step checks. ✔
  - The Newton test covers orders 0–348, which suffices for degree at most 348.
  - Each coordinate of the triple is a Möbius function of x for fixed y, and of y for fixed x. The true triple therefore lies in the coordinatewise hull of the four corners.
  - `64(z+2)² z³/1024 < z⁵/8` holds for z > 4.83.
  - `z⁷⁴ z⁻⁷⁵ + 3·(1/8) < 1`. Only three error coordinates are nonzero.
  - `f_r > z⁻⁷⁵/(4z³/1024) = 256 z⁻⁷⁸`, slightly stronger than the note's `f_r > z⁻⁷⁸`.
  - `t(r) − r < 1 + log_b η + 78 log_b z < 78 log_b z`.
  - The successor is ordinary because `7(k−1)/4 > 78 log_2(4k)` at k = 4096 (7166 > 1092).
- **Broad interval and nonadjacent endpoints.** Requiring `u_i ≥ X⁸⁰` gives `K = o(H)`. Departures with `t_i > 15u_i/8 − 1` before `X⁸⁰` number `O(log X) = o(J)`. Using the reduced start `n_i` keeps `H(n_i) ≍ H(u_i)`. The induction `m_j + A_0 ≤ (1+C)^(j−1)(K + A_0)` needs only C ≥ 1. ✔

### 2.5 How BA-292's shifted B = 0 escape is excluded after reduction

I compared the note with [Phase 63 E/G §5](../phase63/w2-ex-euler-eg-sol.md) and [Phase 63 E §4](../phase63/w1-e-euler-carry-astra.md#4-what-the-sparse-replay-separates).

- Write `s_j = a_j + ⌊m_j/2⌋` for the shifted departures (Phase 63 writes the label `a_j` as `n_j`). The departure `u = s_j + K − 1` reduces to `s_j` with g = K − 1, has first hit `s_{j+1} − 1` and carry `2^(K−1)`.
- So the reduced data are `n = s_j`, `n' = s_{j+1}`, `t = n' − 1`, m = 1 and `d = 2s_j − s_{j+1} + 1 = m_j/2 + O(1)`. These are exactly the note's indices. ✔
- E/G §5 places the selected Padé index in `(2^(m_j), 2^(m_j+1))` eventually, so `z³ ≍ 2^(3m_j) ≫ 1024·2^(m_j/2+O(1))`.
- Literal e would then have a wait from n' of at most `78 log_2 z = O(m_j)`. So n' is ordinary, and so is `u' = n' + K − 1`, since `f_{u'} = 2^(K−1) f_{n'}`. ✔
- The verifier's `ℓ = 2^⌊m_j/2⌋` is a conservative lower bound on k. Its bit-length test `2ℓ·bits(4ℓ+3) ≤ t` gives `(4ℓ+3)^(2ℓ) < 2^t ≤ b^t`. Since `Q_ℓ ≤ (4ℓ+3)^ℓ`, this gives `Q_ℓ ≤ b^(t/2)`, and so k ≥ ℓ. ✔
- The note's caveat that using m = K could leave the cubic range at early starts is correct.

### 2.6 Sections 5–6: transitions, discrepancy and controls

**Transition lemma.** All the steps hold. ✔

- A hit at t forces a change at t + 1 by the constant-tail bound `s/b²`.
- A change at p forces `f_{p−1} ≥ 1/b²`. The extreme tails give distance `1/b²`, and the interior tail gives `1/(sb²)`, which becomes `1/b²` after multiplying by s.
- `u < p < t(u)` gives `f_{p−1} < η/b < 1/b²`.
- Hence `J − 1 ≤ T_b(N) ≤ u_0 + (K+1)J`.

In my own code, the envelope, exact scaling, the change-location lemma and "hit ⇒ change" hold for every u < 600 in both bases. The matching count `O_N ≥ M_N ≥ R/2` and the bound `W_N ≥ min(X³, (N−1)/2, K(J−1))` hold as paper proofs. The cluster transfer and the `A_ρ` coefficients are correct as Conditional statements.

**Controls.**

- **Hit.** The alternating-word bracket `((b−1)/b, b/(b+1))` gives a hit at `p_j − 1`. ✔
- **Carry.** The oriented carry `(b−1) b^(K−L) (b^(L+1) − 1)/(b² − 1)` is the finite packet sum. ✔
- **Deficit.** On doublings `2p_j − p_{j+1} = (2−√2)√a_j + O(1)`, which gives the all-start floor `b^(c'√n)`. ✔
- **Label ratio.** For b = 2 it lies in (1.0909, 1.125]. For b = 3 with c = 3/4 it lies in (1.0795, 1.125). Both are inside (1, 8/7), using `2^19 < 3^12` and `3^5 < 2^8`. ✔ The base-3 constant differs from Phase 61's `9 log 2/(8α log 3) ≈ 0.757`. The note re-derives the interval for its own choice, so this is not an error.

**Rigidity.** On an infinite connected chain, `(P_u(x) − P_u(e))/b^u` is constant and tends to `s(x − e)`. ✔

### 2.7 Section 7: finite certificates and tables

I reimplemented the following with exact integer and Fraction arithmetic, sharing no code with the verifier. Each result reproduces exactly.

- **Near-miss grid.** Base 2 gives 1280/16/5/1/656, and its only true pair is (u, t, K, v, c) = (2, 4, 1, 5, 1). I also checked this pair by hand: `f_2 = 0.1269 < γ_2 = 0.198` and `f_5 = 0.01498 < γ_5 = 0.0321`. Base 3 gives 1280/8/1/0/640.
- **Frozen-prefix table.** Both rows match, including the seed ⌈(24 ln 2)²⌉ = 277 and K = 9 and K = 5.

I replayed the coarse factorial extras, 3 in base 2 and 1 in base 3, only through the verifier. This is the intentionally weaker test, and the note labels it as such.

### 2.8 OB-15 and OB-16 verdicts and evidence labels

- **OB-15 Open.** This is correct. The OB-15 record already lists infinite occurrence as Proved and the logarithmic count as External input. Its `positive_lower_frequency` and `exact_limiting_frequency` fields are Open. The new theorem is unconditional, but it says nothing unless the chain visits the strip. It gives no superlogarithmic transition count and no matching share, so no OB-15 field changes.
- **OB-16 Open.** This is correct. No prescribed trit is forced.
- **No benchmark change.** This is consistent with the AGENTS.md rule.
- **Labels.** Each label fits its content. The Kernel-verified input is cited correctly. Every Paper proof is a paper proof, and every Finite certificate is finite. Each Conditional passage states its hypothesis.
- **Peer review.** The note states that cross-model review is not independent human peer review.

## 3. Attempts to break the strip exclusion

### 3.1 Synthetic counterexamples and circularity

The shifted B = 0 control `x_0` of BA-292 lies **inside** the strip, with d = O(log n) and m = 1, and it has consecutive long waits. So first-hit geometry alone cannot prove (1). The proof uses e through (5) and (6), which express the literal errors `q_n e − P_n` in terms of e's own Padé products F(z). The errors of `x_0` are `q_n x_0 − P_n(x_0)`, and F(z) says nothing about them. So `x_0` violates (1) without contradicting (7).

The bursting control `x_*` lies outside the strip, with `d ≫ √n`. The rigidity paragraph shows that any real sharing e's literal numerators along an infinite connected chain has, eventually, the same distances to the integers as e.

The logical chain is (1) ⇐ (6) + (7). Identity (6) uses only the §1 envelope and §2 algebra. Lemma (7) uses no chain data. There is no circularity. I found no synthetic real that agrees with all the literal Euler data and violates (1).

### 3.2 LLL attack on (7) at and beyond the effective boundary

I computed F(z) two independent ways in 3,200-bit fixed point:

- with exact `x = Q_{k−1}/Q_k` and the y tail at 150 levels, once with terminal value 0 and once with terminal value 1;
- from both endpoints of a factorial bracket for e with `2·bits(Q_{k+1}) + 3,264` bits.

All four computations agree to at least 3,199 of the 3,200 bits. They agree to 3,200 bits at k = 4096, 5000 and 8192, and to 3,199 bits at k = 4097.

**The explicit claim.** It says that no nonzero L with `‖L‖_∞ ≤ H = z⁵/8` has `|L·F| ≤ z⁻⁷⁵`. I ran exact-rational LLL with δ = 0.99 on the rows `(e_i, ⌊2^w F_i⌋)`, with `2^w` about `8z⁷⁵H` (w = 1121, 1121, 1144 and 1201). The first reduced vectors had norms of about 2^280.0, 2^280.5, 2^286.0 and 2^300.5 at the four values of k. A counterexample would give a lattice vector with norm between about 2^71 and 2^77. LLL guarantees `‖b_1‖ ≤ (100/74)^(3/2) λ_1`, so **no such L exists at these four k**, up to the 3,200-bit accuracy. This confirms the explicit claim independently of the Newton certificate.

A note on my own tool: it charged the rounding of the scaled column as 2H. The correct generous charge is 3H, because the first entry is exact. That changes the cap by less than a factor of 2, against a margin above 2^200.

**How large is the slack?** The table gives the smallest `|L·F|` found at each height.

| Height | Smallest `log_2 |L·F|` found |
|---|---|
| ~2^20 | −76 to −82 |
| ~2^40 | −127 to −137 |
| ~2^67 | −203 to −205 |

These values are near the Dirichlet scale `H⁻³` and astronomically far above `z⁻⁷⁵ ≈ 2⁻¹⁰⁵⁰`. At the effective boundary the lemma holds with very large slack.

### 3.3 Exact-polynomial re-audit of the 109-polynomial certificate

I took the verifier's l = 24 approximant and rebuilt `U_{−2}, …, U_1` as exact integer polynomials. I recomputed the transport, the determinant and the corner continuants with separate code. At three test points the rebuilt columns agree with the verifier's `block(z, −2)`.

The exact structure is sharper than the note's bounds:

- **Degrees.** P has degree 72, below the box D = 84, and all four columns also have degree 72.
- **Determinant.** The certificate determinant is exactly `det[U_{−2},…,U_1] = α(z − 2)`, where α is a positive integer of 150 digits, about 2.687·10^149. So the four columns are independent at every lattice point z = 4k with k ≥ 1.
- **Roster degree.** The largest degree in the roster is 113, well below 348.
- **Newton test.** Re-run on the rebuilt polynomials, it passes.
- **Taylor coefficients.** Independently, all 109 polynomials have nonnegative Taylor coefficients at 16384. This proves positivity on the whole real half-line z ≥ 16384, not just at integers.
- **Far points.** All 109 polynomials are positive at 8 points far beyond the 349 samples, up to 10^30.
- **True-F error.** Checked against the true F (exact x, deep y bracket), `max |U_j − p_j F|·z⁵` is 2.66·10⁻⁴ at k = 4096, 2.65·10⁻⁴ at k = 4097, 5.99·10⁻⁵ at k = 4500 and 1.13·10⁻⁵ at k = 5000. The certificate requires a value below 1.

### 3.4 Literal-e data

No delayed hit on the computed literal rows meets the explicit hypothesis. In the note's first-effective-index table, the smallest delayed row height has 102,874 bits in base 2 and 102,889 bits in base 3, against a 68-bit cap. The constants of (1) are not computed, so (1) cannot be tested numerically at all. The adversarial burden therefore falls on (7), which §3.2 and §3.3 attacked without success.

## 4. Findings

### Critical

None.

### Major

None.

### Minor

**m1. Result (1) is asymptotic, its constants are not computed, and its threshold is never stated.** The note only says "for every sufficiently large n" and "This explicit result has a smaller asymptotic range".

Here is a rough count from the constants displayed in §3 "Evaluation", ignoring the O(1) factor in each transport step. The shifts have size at most l/4 + 8 and cost `z^(l/2+16)`. The approximant error is `(128l)^(33l) z^(−l−1)`. The error exponent is therefore `−l/2 + 15 + 33l·log(128l)/log z`, and it must be at most `−l/16`.

- At the top of the range, `l = z^(1/80)`, the margin of 2/80 between −7/80 and −5/80 must absorb `33·log 128/log z`. That needs `log z > 40·33·log 128 ≈ 6405`, that is, `z > 10^2781`.
- If 128l ≤ z^(1/80), which a smaller c_b allows, the additive +15 alone forces l ≥ 600, and so `z ≥ (128·600)^80 ≈ 10^391`.
- Optimizing over l, the displayed bookkeeping proves (7) for no l at all below `log z ≈ 895`, that is, `z ≈ 10^389`.

So the H(n)-width strip goes beyond the explicit cubic range only at astronomically large n. On every reachable scale, the effective content is the k ≥ 4096 statement with `1024 b^(max(d,m)) ≤ z³`. That statement already excludes BA-292's B = 0 data. Correctness is unaffected.

*Fix.* After (1) and again in §8, add one sentence along these lines:

> (1) is asymptotic. The proof is effective in principle, but c_b, C_b and the threshold are not computed. With the constants of §3 it applies only for z above roughly 10^389, and to the full range `l ≤ z^(1/80)` only above roughly 10^2781. The only effective statement is the k ≥ 4096 cubic-range bound.

### Nits

- **n1. Make the certificate self-describing.** State the actual approximant data: P has degree 72 inside the D = 84 box, every column has degree 72, the determinant is exactly `α(z − 2)` with α > 0, and the largest roster degree is 113. Also consider building the 109 polynomials as integer coefficient lists in the script and requiring each degree to be at most 348. Then the 349-point Newton test would not depend on the prose bounds "at most 344" and "206" alone. Those bounds are correct.
- **n2. Base scope of the B = 0 check.** §6 introduces the shifted B = 0 data as a binary construction. However, `controls(3)` also runs the index and cubic test for the old shifted single spike in base 3, with c = 3/4, and §7 says "per base". Either say that the ternary run is a synthetic analogue (BA-292 is binary) or restrict the check to b = 2.
- **n3. Hybrid label.** "Paper proof using a Finite certificate" is clear but not one of the seven canonical labels. Consider "Paper proof (depends on the Finite certificate of §4)" to keep the labels strictly separate.
- **n4. Name the Kernel-verified declaration.** In §1, name `euler_smooth23_floor_five_halves` and the instantiations (s, u, v) = (1, n, 0) and (2, 0, n).
- **n5. Define "rejected edge" in §5.** For example: "an edge is rejected when its two endpoints are not both exceptional". The current text depends on earlier phases for this definition.
- **n6. Overloaded notation.** Several letters denote several unrelated objects:
  - B: the pigeonhole height, the corner denominator, `B_h = h!` and the BA-292 parameter;
  - D: the factor `b^(v−u)`, the degree `7l/2` and the exponents `D±`;
  - d: the deficit, the digit `d_j` and a continuant numerator;
  - c: the carry, the fourth coordinate, the constant in `a_j` and a continuant;
  - P and Q: the numerators and denominators, the auxiliary polynomial and the components in the rank argument;
  - a: a coordinate, a lattice argument and a continuant numerator.

  Renaming at least within §3 and the §4 certificate would make hostile checking easier.
- **n7. Wording in §2.** Replace "Both Q_k, E_k start with (1,1),(1,3), respectively" with "Q_0 = Q_1 = 1, E_0 = 1, E_1 = 3".

## 5. What I did not verify

- I did not rebuild Lean. I checked the statement of the cited declaration and the absence of `sorry`, `admit` and `axiom` tokens in its file. Its Kernel-verified status rests on earlier phases.
- I could not reconstruct the claim that "the initial checkout was clean". Sibling teams' untracked Phase 65 files are now present.
- I replayed the coarse factorial extra counts only through the verifier.

My reviewer-side scratch tools were not committed and may be cleared:

| Tool | SHA-256 |
|---|---|
| `ast_scan.py` | `0f534209f61a60b0c0510bc1e01cb367620742c2e4a9aa5f39a4767777ba0a3b` |
| `indep_core.py` | `07042c7dd6d5054ec6434f90ec2184d1c059d1b04dafbcac61d638e5b585c52c` |
| `lll_attack.py` | `7b5787bcac8a6de286074181458bfdd8efe7a26381c7872e4af27a7cb8ba5b53` |
| `cert_check.py` | `8ef2843c026dce5c13400ca717fd3348a685922d84df6d541ecb89efa9f6a0ba` |

## 6. Summary

**The strip exclusion survives a hostile derivation.** The identities and bounds behind (1) and its explicit version all check, and no step relies on what it proves:

- the first-hit envelope, the carry Y = c + εR_v and the reduction m = K − g_{i+1} ∈ [1, K];
- transport (4) and identities (5)–(6), with the height `64(z+2)² b^(max(d,m))`;
- the rank argument and the Siegel evaluation behind (7);
- the exponents 1/80 and 79/80, and the base dependence of c_b;
- the explicit k ≥ 4096 version with `78 log_b z`, which also excludes BA-292's shifted escape after reduction.

**Independent evidence.** Exact checks of (6), the LLL attack on (7) and an exact-polynomial re-audit of the 109-polynomial certificate found nothing. The certificate determinant is exactly α(z − 2).

**Replay.** Both modes on Windows and Hail exited 0 with empty stderr and gave the same 774-byte LF stdout, SHA-256 `92cd4b00…da92b58`. The audited files are unchanged.

**Verdict.** Accept with minor fixes, with Critical 0, Major 0, Minor 1 and Nit 7. This cross-provider AI review is internal review. It is not independent human peer review.
