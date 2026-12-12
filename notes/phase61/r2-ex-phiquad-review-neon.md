# Phase 61 Wave II Skeptical Referee Review (`R2-Ex-PhiQuad-Neon`)

**Audited artifacts**
- Note: [`notes/phase61/w2-ex-phiquad-bdh-astra.md`](w2-ex-phiquad-bdh-astra.md) (29,419 LF bytes, SHA-256 `55cd978ab3fa8401a279011a45acd56091493509946793033666eb55592569d0`)
- Verifier: [`scripts/phase61_w2_ex_phiquad_bdh_astra.py`](../../scripts/phase61_w2_ex_phiquad_bdh_astra.py) (18,354 LF bytes, SHA-256 `a23941bc725281c25006a11f100367d9e6f84ed432c7c583355c38e3c74769bb`)

**Base revision:** `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`
**Referee:** `R2-Ex-PhiQuad-Neon` (cross-provider skeptical review; read-only on all audited and existing repository files)

> **Peer-review disclaimer:** Cross-provider AI review is **not** independent human peer review. No benchmark promotion or registry status change is authorized by this review.

---

## Verdict

**Accept with minor fixes.**

- **Critical:** 0
- **Major:** 0
- **Minor:** 2
- **Nit:** 2

All mathematical proofs, inequalities, countermodels, conditional reductions, exact integer/rational verifications, hash receipts, and evidence-label boundaries in `W2-Ex-PhiQuad-BDH` withstand independent skeptical audit. Two minor precision/hardening issues are recorded below (most notably an ambiguous "65,536 positive carry indices" phrasing in §3 that combines 32,768 indices per root across two roots).

---

## 1. Mathematical Audit

### 1.1 Ternary `φ` / `√5` (§1–§2)

1. **One-norm characterization of `1 → 3H+` (Eq. (1)) — Verified.**
   - *Forward:* On a genuine `i ≥ 4` positive branch-1 exit, `u_i < 1/10` forces `c_i = a = c_{i+1} = b = 0`, hence `E_i = 4F_i` and `E_{i+1}/Q_{i+1} = 12F_i/Q_i`. Successor `3H` means `j' = ⌈E_{i+1}/Q_{i+1}⌉ = 3` and `T_{i+1}/Q_{i+1} = 3 - E_{i+1}/Q_{i+1} > 1/2`, i.e., `2 < 12F_i/Q_i < 5/2`, giving `1/6 < F_i/Q_i < 5/24`.
   - *Converse:* `g(u) = √5 u - u²/Q_i` is strictly increasing on `[0, 1]` for `Q_i ≥ 81`, and `g(1/10) ≥ √5/10 - 1/8100 > 5/24`. Hence (1) forces `u_i < 1/10`, `c_i = a = c_{i+1} = b = 0`, `E_i/Q_i = 4F_i/Q_i ∈ (2/3, 5/6)` (so `j = 1`, `T_i/Q_i = 1 - 4F_i/Q_i ∈ (1/6, 1/3) ⊂ W`, `T_i = Q_i - 4F_i` odd, sign `+`), and `E_{i+1}/Q_{i+1} = 12F_i/Q_i ∈ (2, 5/2)` (successor `3H`). Confirmed exhaustively on `4 ≤ n ≤ 4096`.

2. **247 depth-10 cylinders and refined `> 58.3816%` forcing target — Verified.**
   - Outward enclosure in `cylinder_misses` is sound uniformly for `n ≥ 12` (`Q_{n+i} ≥ 3^{12+i}`): since `SQ5/10^9 < √5 < (SQ5+1)/10^9` and `z ∈ [low/width, high/width] ⊂ [0, 1)`, `lower < t√5 z - z²/Q < upper`, and requiring `0 < branch - upper ≤ branch - lower < 1` locks the ceiling `branch` (and `j`) with zero integer-wrap ambiguity. Requiring `(2*l)//width == (2*h)//width` on odd `width = 3^{10-i}` locks the carry `c` across the closed interval.
   - Disjointness from Wave I's three-cut target holds cleanly: all 247 cylinders strictly miss `A ∪ N ∪ W_even` at offsets `0, …, 4` (hence at `0, 1, 2`), and at offset `1` satisfy `j = 3` and `T'/Q' > 1/2` (high), so offset `1` is not odd-wide and cannot be a marked exit from `s+1` to `s+2`. Independent check also confirms zero overlap with Wave I's explicit `[229, 230]/2187` and `[691, 692]/6561` intervals (all 247 cylinders lie strictly below `1/10`, whereas `229/2187 > 0.1047`).
   - Exact sum: `579024/10^6 + 4/6561 + 247/59049 = 2154611761/3690562500 ≈ 0.58381663 > 583816/10^6`.
   - Census cross-check: 583 odd-wide runs (`4 ≤ n ≤ 4096`, max length 8, uncensored at 4,096), probe hits `212 / 72 / 62 / 48` and `189` misses; 16 marked misses (13 from `2>2H-`, 2 from `3>4L-`, 0 from `4>2L-`, 1 from `3>5H-` with odd-wide predecessor at cut `2216`); 13 disjoint `1>3H+` hits (`[453, 738, 1075, 1102, 1114, 1434, 1789, 2180, 2257, 2541, 3499, 4030, 4084]`, none for `4 ≤ n < 12`); first cylinder `[4402, 4403]/59049` has ternary word `0020001001`; unique outer-only adjacent `1>3H+` pair is `(738, 741)` (738 misses probes 1–4, 741 hits at 744).

3. **Irrational rotation test between two genuine positive branch-1 exits (Eq. (2)) — Verified.**
   - With `4 ≤ m < n ≤ 2m`, `B = 3^{n-m} ≥ 3`, `A = 3^{2m-n} ≥ 1`, `Q_m = AB`, `Q_n = AB²`, `w = P_n - B P_m ≥ 0` (in fact `w ≥ 1` because `u_m > 1/(6√5)` and `u_n < 1/10`), and `B u_m = w + u_n`, the identity `t = F_m/A - √5 w = √5 u_n - u_m²/A = F_n/Q_n + u_n²/Q_n - u_m²/A` is exact. Since `u_n²/Q_n - u_m²/A = (u_n² - (B u_m)²)/Q_n ≤ 0`, `u_m < 1/10`, and `1/6 < F_n/Q_n < 5/24`, one gets `1/6 - 1/(100A) < t < 5/24` (inside `(0, 1)`). Since `A | Q_m`, `F_m + r ≡ 0 (mod A)` for `r = P_m² mod A`, so `{√5 w + r/A} = 1 - t ∈ (19/24, 5/6 + 1/(100A))`. At `n = 2m` (`A = 1, r = 0`), `F_m - √5 w = t ∈ (0, 1)` yields `F_m = ⌊√5 w⌋ + 1` and `19/24 < {√5 w} < 253/300`.
   - The script's `return_arc(w, p, scale)` is an **exact** equivalence for `w > 0`: `unit = 600 A` scales `√5 w + r/A` to an irrational real strictly between `N = isqrt(5(unit·w)²) + 600 r` and `N + 1`, while the endpoints scale to exact integers `475 A` and `500 A + 6`, so `475 A ≤ N mod unit < 500 A + 6` holds iff (2) holds.
   - Independent 120-digit `Decimal` verification of the 128-word control at cuts `40, 80` (`b = 00202` followed by 7 independent choices from `{a = 02002, b = 00202}`) confirms **exactly 7 pass and 121 fail** (minimum boundary margin `> 0.00269`). Unique near-doubling positive pair in `4..4096` with `0 ≤ d ≤ 6` is `(1631, 3256)` (`d = 6`). Exact doubling cuts `m = 5850, 10452, 12611` pass both (1) at `m, 2m` and `F_m = ⌊√5 w⌋ + 1`.

4. **Modular avoiding construction, companion model, and Fourier exclusion — Verified.**
   - Two-cut transports `v = 2w + c_n - B c_m`, `F_n = B² F_m + B(Q_m - 2P_m)w - w²`, `E_n = B² E_m - 2B S_m v - v²` are exact algebraic identities on all joint floors of `(x, 2x - 1)`.
   - `a = 02002` (56) and `b = 00202` (20) each contain one `002` token (gaps `3, 5, 7`), giving exact phase-model positive branch-1 exit density `1/5`.
   - For `M = 3^e M'` (`3 ∤ M'`), `t = 243`, `t^k ≡ 1 (mod M')`, the two words `b a a^{k-1} b a^e` and `b b a^{k-1} a a^e` differ by `36(t^k - 1)t^e` (a nonzero multiple of `M`). Prepending common blocks beginning in `b` (≥ `h + 1` trits so the carry at offset `+h` is determined) and appending common blocks (≥ `h` trits) fixes all floor residues mod `M`, carries, norm residues, and reduced two-cut transports across `[-h, h]` around every long-block boundary.
   - *Divisibility / injectivity check:* Because both long words are distinct integers in `[0, 3^L - 1]`, any `s` independent long-block choices produce `2^s` pairwise distinct integers in `[0, 3^{Ls} - 1]`. Thus `0 < |W(ε) - W(ε')| < 3^{Ls} ≤ d` holds as an integer inequality even if `gcd(D, d) > 1`; multiplying by a suffix power of 3 preserves distinctness mod `d` since `gcd(d, 30) = 1`. Together with the late valuation bounds `v_2 ≤ 2, v_3 ≤ 4, v_5 ≤ 1` (product `1620`), `2^{ω(d)}` roots per carry, and `exp(o(n))` divisor bound, Borel–Cantelli yields `gcd = 3^{o(n)}` and surface avoidance a.s., preserving any finite genuine joint prefix (plus finitely many reflected binary digits/carries) via an interior ternary cylinder.
   - *Companion model:* Placing independent `{a, b}` blocks in `y` near `√5` and setting `x = (y + 1)/2` fixes `c_i = (S_i + Q_i) mod 2` past the graft (all trits even), gives `P_i = (S_i + Q_i - c_i)/2`, preserves `v_3(S_i) ≤ 2`, yields `v_3(P_i) = v_3(S_i) ≤ 2` when `c_i = 0` and `3 ∤ P_i` when `c_i = 1` (since `S_i mod 3 ∈ {0, 2}`), and keeps `2` invertible mod `d`.
   - *Fourier exclusion:* At long-block boundaries `m = s + kL` and `n = 2m - d` (`d = s mod L`), `n = s + (⌊s/L⌋ + 2k)L` is a long-block boundary with `l = (n - m)/L → ∞`. Conditional on the prefix through `m`, `r/3^d` is fixed and the first Fourier coefficient modulus `∏_{j=0}^{l-1} |cos(π D √5 T^j)|` (`T = 3^L, D ≠ 0`) tends to `0` independently of the prefix (otherwise `‖D√5 T^j‖ → 0` forces eventual multiplication of signed remainders by `T`, contradicting irrationality of `D√5`). Since `(19/24, 5/6 + 1/(100A)) ⊂ [3/4, 11/12]` where `-sin(2πx) ≥ 1/2` (vs. `≥ -1` globally), conditional pass probability is uniformly `≤ 2/3 + o(1)`. Multiplying over disjoint intervals yields probability-one failure of infinitely many tests (2).

### 1.2 Reflected Binary Quadratics `2 - √2` and `2 - φ` (§3)

1. **Exact integer carry gate on isolated gaps (Eq. (3)) — Verified.**
   - From Wave I Eq. (9), `U_R(∞) = W_R + ∑_{j>0} a_{R+j} 2^{-j} = 8 T_{R-3} + D_R` with `D_R = √Δ(1 + u_R) + 2^{-R}(1 + u_R)²`.
   - For `R - p ≥ 3` (`R ≥ 4`, `T_{R-3} ≥ 0`) and `V - R ≥ 6` (`u_R < 2^{-5} = 1/32`), `D_R < (33/32)√8 + (33/32)²/16 ≈ 2.9833 < 3`. Truncating at `h + 3` (`h = ⌈log₂ S(p)⌉`) loses `≤ S(p) 2^{-(h+3)} ≤ 1/8`, while `D_R - 1/8 > √5 - 1/8 > 2` (since `(17/8)² = 289/64 < 5`). Hence `8 T_{R-3} + 2 < U_R(h + 3) < 8 T_{R-3} + 3`, proving `⌊U_R(h + 3)⌋ = 8 T_{R-3} + 2`.
   - Zero carry `T_{R-3} = 0` requires the exact integer value `2`, forcing `r_{R-2} = 0` and `r_R + 2r_{R-1} ≤ 2`.

2. **Unified barrier item 2 (balanced mod-`M` `Θ(N^{3/4})` obstruction) vs. off-root carry limit — Verified.**
   - Independently verified Wave I's balanced abstract support (`b_j = ⌊π j²/8⌋`, `N_i = (4M_i)^4`, `K = ⌊3√N_i/4⌋`, `e_j ≡ M_i + (j mod M_i) (mod 4M_i)`): `|S(n) - √(8/π)√n| ≤ 2`, fixed-modulus equidistribution, uniform relative balance mod `M_i`, upper-half gaps satisfy `R - p ≥ (√π/2 - o(1))√N_i > K' + 2M_i + 2` (`√π/2 ≈ 0.8862 > 0.75`), forcing `Φ_g(N_i) = Θ_g(N_i^{3/4})` while `U_R(h_R + 6) = 0` on a `1 - o(1)` fraction of upper-half gaps.
   - Off-root confinement proof: `2^{-m} T_m = -C + H ∑_{j≤m} d_j 2^{-j} - ∑_{s≤m} r_s 2^{-s} → -C + Hx - x²` by absolute convergence of the Cauchy product. Whenever `x` is not a root, `|T_m| ≍ 2^m` has only finitely many zeros, proving that abstract `Φ_g` countermodels obstruct the **unweighted majorant** inference, not `J_0` directly.
   - Conditional Candidate P reduction (`G(N) = o(N^{3/5}) ⇔ J_0(N) = o(N^{3/5})` under the `S(t) ≤ √(8/π)√t + K_0 t^{1/10} + O(1)` contrary envelope) is exact from Wave I Eq. (8).

3. **Finite computation at `N = 16384, 32768` — Verified (with Minor Finding #1).**
   - Supports (`8155, 16422` for `2 - √2`; `8175, 16350` for `2 - φ`), `Φ_4` (`15344, 30823`; `15386, 30769`), mod-11 TVs at `16384` (`202/12815`; `29/3597`), full residue coverage mod `2..32`, and unweighted `∑ B_R` dropping from **`4,084 → 1`** (passing gap `(p, R) = (1, 4), R - 3 = 1`) and **`4,147 → 1`** (passing gap `(p, R) = (3, 8), R - 3 = 5`) at cut `32,768`, with Eq. (3) verified at all `118` and `128` isolated gaps, all match exact replay.
   - Packed Kronecker squaring (`stride = 2`, `len(points) < 65536`) is carry-free; `fresh` removal formula `sum(bits[a]*bits[s-a]*(1 if s-a >= R else 2) for a in range(R, s))` exactly removes all ordered pairs with `max(x, y) ≥ R`.
   - See **Minor Finding #1** regarding the "full 65,536 positive carry indices" wording in Line 128.

### 1.3 Euler's `e` (§4)

1. **Sampling countermodel barrier vs. literal `e` boundary — Verified.**
   - Wave I's sparse orbit `a x = ∑_{j≥j_0} b^{-n_j}` (`n_j = ⌊c q^{t_j} 2^{j - t_j}⌋`, `q = 33/32`, `t_j = ⌊log_q j⌋`) satisfies the greedy rule, waiting envelope `t(u) ≤ 2u + O_b(1)`, and Phase 60 spacing hypotheses with `J ≍ log N`, only `O(log log N)` ordinary resets, and Euler-label ratio `λ / 2^{j - t_j} ∈ [12/11 - o(1), 9/8 + o(1)] ⊂ (1, 8/7)`, missing every dyadic tube and every annulus `[(8/7)8^k, (7/4)8^k]` (lower density `17/224`). Thus the sampling hypotheses alone allow upper exceptional share `1`.
   - Literal signed edge reduction: `ε_v = b^{v-u} ε_u - C` (`C = m_v - b^{v-u} m_u`). An empty triple intersection certifies at least one ordinary endpoint. On each connected path component of `l` rejected edges, minimum vertex cover = maximum matching = `⌈l/2⌉` (sharp by Kőnig's theorem). With exact endpoint decisions, `O_J - 1 ≤ R_J ≤ 2 O_J`, so positive lower rejected-edge share is equivalent to positive lower ordinary share; with certified enclosures, `liminf R_J / J ≥ η > 0` gives `θ ≤ 1 - η/2` and the stated discrepancy coefficient. The note explicitly states that even a strict coefficient gain leaves `D^-(e; 2) < 1` open.

2. **Exact ternary Euler certificate (`4,655` starts, `4,654` rejected edges) — Verified.**
   - Divide-and-conquer `factorial_interval(1, 20001)` + upper tail `R_T < 1/(T·T!)` certifies `head = ⌊2·3^{131072} e⌋` exactly.
   - 24-trit windows (`unit = 3^{24}`) resolve every nearest integer, ordinary status (`γ(u) = (3/4)3^{-7u/8} < 3^{-24}` for `7u ≥ 192`; minimum certified lower distance `45891713/3^{24}`), first hit (`1/4 ≤ {2·3^h e} ≤ 3/4`), and signed edge rejection (`4,654/4,654`, greedy max matching `2,327`).
   - *Annulus threshold equivalence:* Eligible labels at lower balancing index `k` (`q_k ≤ 3^{15u/16} < q_{k+1}`) form `[⌊(k+1)/3⌋, ⌊(k+2)/3⌋ + 2]`, which intersects `[a, b']` iff `3a - 8 ≤ k ≤ 3b' + 1`, equivalently `q_{3a-8} ≤ 3^{15u/16} < q_{3b'+2}`. Independent direct verification of `q_k ≤ 3^{15u/16} < q_{k+1}` on 38 boundary and endpoint starts (including all starts within `±60` of all 8 thresholds `[(19, 49), (326, 567), (3831, 6265), (40157, 64491)]` and the last start `131023`) yielded **0 mismatches**, confirming annulus counts `[0, 0, 88, 876]`, `3,691` non-annular starts, `0` hits in the first 60 starts (`starts[59] = 3560 < 3831`), `starts[128] = 5466`, `starts[-1] = 131023`, last hit `131024`, and last balancing labels `[13622, 13623, 13624, 13625]` (`k = 40867`).

---

## 2. Independent Replay, Hash Parity, and AST Audit

### 2.1 Dual-Mode Replay & SHA-256 Parity

Executed independently on Windows from `C:\Users\chaos\MathematicsResearch`:
```sh
python -I -B scripts/phase61_w2_ex_phiquad_bdh_astra.py
python -I -B -O scripts/phase61_w2_ex_phiquad_bdh_astra.py
```

| Check | Expected (Note Receipt) | Independent Measurement | Status |
| --- | --- | --- | --- |
| Base `HEAD` | `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` | `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` | PASS |
| Checker bytes / LF | 18,354 LF bytes | 18,354 bytes (`\r\n` absent) | PASS |
| Checker SHA-256 | `a23941bc725281c25006a11f100367d9e6f84ed432c7c583355c38e3c74769bb` | `a23941bc725281c25006a11f100367d9e6f84ed432c7c583355c38e3c74769bb` | PASS |
| `-I -B` exit / stderr | exit 0 / 0 bytes (`e3b0c442…`) | exit 0 / 0 bytes (`e3b0c442…`) | PASS |
| `-I -B -O` exit / stderr | exit 0 / 0 bytes (`e3b0c442…`) | exit 0 / 0 bytes (`e3b0c442…`) | PASS |
| Stdout parity / LF | 1,126 LF bytes, byte-identical | 1,126 LF bytes, byte-identical | PASS |
| Stdout SHA-256 | `fb87820e3f3ee0ea0193c09e80681410da14f8ec766cb4e2c57a7000ab44a72e` | `fb87820e3f3ee0ea0193c09e80681410da14f8ec766cb4e2c57a7000ab44a72e` | PASS |
| `p61-phi-exits-results.json` | `dfda45b8b118b338a8fe6fb047cfa92ad71472467556fd2d4648d3c12215e1d5` | exact match (11,138 bytes) | PASS |
| `p61-quad-mod-charge-results.json` | `372f3d90f2e9efa278eead59eee5d7df20f99b06774c2520d7d042d90870afdf` | exact match (24,609 bytes) | PASS |
| `phase61_w1_b_phi_astra.py` | `618edd416b4fa4d42495f9e580817cc75ef64793c0098d2095575369e38034f6` | exact match (20,077 bytes) | PASS |
| `phase61_w1_d1_euler_quad_astra.py` | `7cf07859eefb4ff3b1aabbb4c71ccffa82450bd24137484f50b6dd4e4fc467a7` | exact match (12,514 bytes) | PASS |

### 2.2 Independent AST Audit

Full AST walk over `scripts/phase61_w2_ex_phiquad_bdh_astra.py`:
- **Imports (stdlib only):** `ast`, `collections.Counter`, `fractions.Fraction`, `functools.cache`, `math.gcd`, `math.isqrt`, `pathlib.Path`, `sys` — zero third-party imports, zero floating-point `math` functions.
- **Forbidden nodes/literals/names:** 0 `float` literals/names/attrs, 0 `complex` literals/names/attrs, 0 `ast.Div` (binary or augmented), 0 `ast.Assert`, 0 `eval`/`exec`/`compile`/`__import__`/`pow`/`truediv`.
- **Exponents (`ast.Pow`):** All 27 `ast.Pow` sites (lines 37, 43, 44, 48, 54, 93, 100, 120, 126, 144, 147, 174, 183, 184, 188, 189, 198, 222, 232×2, 256, 327, 346×2, 355, 359, 366) were individually inspected and have provably nonnegative integer bases and exponents (`10**9`, `3**depth`, `3**k`, `3**i`, `3**(12+i)`, `(unit*w)**2`, `3**top`, `3**n`, `3**(n-m)` with `n > m`, `3**m`, `3**lag` with `lag ∈ 0..6`, `10**6`, `radix**k` with `k ≥ 1`, `radix**padding` with `padding ≥ 0`, `int**2`, `8**(j+1)`, `8**j`, `q**16`, `3**(15*mid)` with `mid ≥ 0`, `8**6`).
- **Markdown links:** All 20 local file/heading/line links in `w2-ex-phiquad-bdh-astra.md` resolve to existing files, headings, and lines (including `NormalityChecker/Phase56ClassicalRecurrence.lean#L247` → `theorem ternary_full_alphabet_goldenRatio_iff`).

---

## 3. Evidence-Label Discipline & Open-Problem Integrity

- Every section strictly separates **`Paper proof`**, **`Finite certificate`**, **`Conditional`**, **`External input`** (Schlickewei's `p`-adic Subspace Theorem via Evertse; Euler's CF / Davis), and **`Open`**.
- No finite statistic is promoted to an asymptotic claim, and `BA-282`/`BA-283` are explicitly marked as candidate identifiers awaiting phase integration (verified: `BA-281` is currently the highest registered barrier ID in `docs/registry/GF.toml`).
- Confirmed open status preserved both in the note and in repository benchmarks:
  - `OB-01` (binary digit positive lower frequency for `√2` / opposite-orientation Candidate P zero-carry bound) remains **`Open`**.
  - `OB-02` (ternary full-alphabet recurrence / middle-trit recurrence for `√2`, `φ`, `√5`) remains **`Open`**.
  - `D^-(e; 2) < 1` and a positive lower ordinary departure share for literal `e` over growing complete horizons remain **`Open`**.
- Line 159 explicitly records: *"The proofs received author self-review. Cross-model review is not independent human peer review. OB-01, OB-02 and the stated discrepancy questions remain open."*

---

## 4. Severity-Classified Findings

### Critical
None.

### Major
None.

### Minor

1. **Ambiguous per-root vs. combined carry horizon and provenance split in §3 ([`w2-ex-phiquad-bdh-astra.md:128`](w2-ex-phiquad-bdh-astra.md#L128)).**
   - *Observation:* Line 128 writes: *"At `N = 16384, 32768` ... Across the full 65,536 positive carry indices the two zero sets are `{1,4,6,9,10}` and `{5,12,21}`."* Immediately following `N = 16384, 32768`, this phrasing can be read as certifying indices `1..65,536` per root (or as computed by the Wave II script through `65,536`). In fact, both `scripts/phase61_w2_ex_phiquad_bdh_astra.py` (`limit = 32768`) and the Hail packet (`scripts/phase61_hail_quad.py`, `manifests/w1-hail-crosscheck.json`: `"equal_carries": 32768` per root) certify `32,768` positive carry indices per root (`65,536` combined across both roots). Additionally, the W1-H BA-279 charges `1,665` and `4,825` cited at the end of Line 128 come from the sealed Hail packet rather than the Wave II script, whereas §2 Line 70 explicitly distinguishes script-reproduced vs. packet-imported counts.
   - *Verification note:* An independent referee computation through `65,536` per root confirms that the zero sets on `1..65,536` are indeed still `{1,4,6,9,10}` and `{5,12,21}` (post-zero minima `2` and `1`), so no factual falsehood occurred; only the stated certified horizon per root is ambiguous.
   - *Suggested fix:* Clarify *"Across the 32,768 positive carry indices per root (65,536 combined)"* and note explicitly that the BA-279 charges `1,665` and `4,825` come from the sealed Hail packet.

2. **Embedded AST guard completeness ([`phase61_w2_ex_phiquad_bdh_astra.py:17-32`](../../scripts/phase61_w2_ex_phiquad_bdh_astra.py#L17-L32)).**
   - *Observation:* The embedded `audit(source)` check only rejects `ast.Pow` when `node.right` is a direct `ast.UnaryOp(ast.USub)`, and does not inspect `ast.ImportFrom` alias names or float-returning `math` attributes. Probing `audit()` confirms it returns `True` on synthetic strings such as `"x = 2 ** (0 - 1)"`, `"x = (2).__pow__(-1)"`, `"from operator import truediv"`, and `"import math; math.sqrt(5)"`.
   - *Impact:* None on the audited script itself, which passed our independent full-AST and manual audit with zero violations.
   - *Suggested fix:* Optionally whitelist imports (e.g., `math` limited to `gcd`/`isqrt`), forbid `__pow__`, and inspect `ast.ImportFrom` names if reusing this guard template in later phases.

### Nit

1. **Local variable reuse across adjacent paragraphs in §2 ([`w2-ex-phiquad-bdh-astra.md:86`](w2-ex-phiquad-bdh-astra.md#L86) vs. [`w2-ex-phiquad-bdh-astra.md:90`](w2-ex-phiquad-bdh-astra.md#L90)).**
   - Line 86 uses `s` for the number of freed long blocks and `d` for a norm divisor coprime to `30`, whereas Line 90 reuses `s` for the initial cut of the long blocks and `d = s mod L`. Both are locally introduced so there is no logical ambiguity; distinct symbols (e.g., `r` for freed blocks as in Wave I, or `s_0` for the graft cut) would improve readability.

2. **Hail-imported Euler sub-details not re-asserted in the Wave II script ([`w2-ex-phiquad-bdh-astra.md:142`](w2-ex-phiquad-bdh-astra.md#L142)).**
   - Line 142 states that the first 60 starts have zero annular coverage and the Hail maximum label is `13,625`. Both are verified in the cited Hail packet (`manifests/p61-quad-mod-charge-results.json`) and independently confirmed here (`starts[59] = 3560 < 3831`, `last_balancing_labels = [13622, 13623, 13624, 13625]`), while the Wave II script asserts the stronger sentinel `thresholds[3*13626] > 131023` rather than checking those two quantities explicitly. Clarifying the packet attribution (or adding a one-line check) is optional.
