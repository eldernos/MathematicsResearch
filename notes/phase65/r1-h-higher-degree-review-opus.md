# Phase 65 · R1-H referee report: W1-H positive higher-degree binary carries

**Referee.** R1-H-HigherDegree-Opus (Claude Opus 5.5, Anthropic). The author is from a different provider.
**Author under review.** W1-H-HigherDegree (Codex Sol, OpenAI).
**Audited files.** The review did not modify them. Hashes were taken before and after every replay and did not change.

| File | Bytes | CR bytes | SHA-256 |
|---|---:|---:|---|
| `notes/phase65/w1-h-higher-degree-sol.md` | 23,792 | 0 | `0d99a983e278f2720269ca5f14b5a8d9332a169b75ddde1eb7edff6d104f3ae1` |
| `scripts/phase65_w1_h_higher_degree_sol.py` | 16,168 | 0 | `e8d931487ceed18978a9c10ba65ec376fe2350b1d3c8d1d086cc3a785b5489bd` |

**Tree.** Branch `research/phase-65-classical-repetitions`, HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both audited files are untracked.
**Scope.** Read-only audit. This report is the only file written in the repository. There were no edits to the audited files, no commit, no push and no subagents. Referee scratch scripts lived in the session temp directory and are not part of the repository.

> **Cross-provider AI review is internal review. It is not independent human peer review.** It establishes no priority. It changes no benchmark status, no registry entry and no evidence label.

## Verdict: Accept with minor fixes

| Critical | Major | Minor | Nit |
|---:|---:|---:|---:|
| 0 | 0 | 3 | 6 |

- **The §5.4 carry proof is accepted.** I re-derived every step (§3). No line of the brief's short proof fails. W1-H's explicit warm-up, parity and right-boundary bookkeeping is correct. The constants K₃ = 3, K₄ = 12 and C_f = 116, 104, 5747 are exact.
- **β₄ ≥ β₂ is rigorous in exactly the registered normalization (§4.4).** I found no pitfall in the domain, the restriction at the endpoints 0 and 1, the scaling or the certificate normalization. The comparison is β₄ ≥ β₂. It is not β₄ ≥ β₂², and no factorial enters. With the GF-496 435-leaf certificate:
  - the chain is ℓ⁴ ≥ 12β₄ ≥ 12β₂ > 1756683/125000;
  - hence liminf S(N)/N^{1/4} > 1.936180 for the binary ones of √2 + √3;
  - evidence: **Paper proof + Finite certificate**, with zero external arithmetic inputs.
- **The weak-limit normalization is correct in both directions**, including atoms and interval endpoints (§4.1–4.3).
- **¾ excess retention is correct for d = 3, 4.** It is sharp in the abstract positive carry system, because the four-cycle attains equality (§5).
- **All cross-phase numbers are correct**, including the note's identification of the false equality on line 299 of Candidate P v7. The three Minor findings concern attribution and completeness of the record correction, not mathematics (§9).
- **The replay is byte-identical** on Windows (Python 3.13.13) and on Hail Linux (Python 3.14.4) (§1).

## 1. Replay receipt

Commands were run from the repository root in Git Bash, with stdout and stderr redirected to files:

```text
python -I -B scripts/phase65_w1_h_higher_degree_sol.py
python -I -B -O scripts/phase65_w1_h_higher_degree_sol.py
```

| Host | Python | Flags | Exit | stderr bytes | stdout bytes | stdout CR | stdout SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| Windows 11, local | 3.13.13 | `-I -B` | 0 | 0 | 688 | 0 | `becc75dea11abdcdd9bb2f587b887877eaadfab2032ab6be33aff88515bfceb0` |
| Windows 11, local | 3.13.13 | `-I -B -O` | 0 | 0 | 688 | 0 | identical |
| Hail, Linux 7.0.0-43 | 3.14.4 | `-I -B` | 0 | 0 | 688 | 0 | identical |
| Hail, Linux 7.0.0-43 | 3.14.4 | `-I -B -O` | 0 | 0 | 688 | 0 | identical |

- **Identity.** `cmp` reports identical stdout across the two modes on each host. The stdout and source hashes match the note's §5 receipt.
- **LF versus CRLF.** The script writes ASCII bytes through `sys.stdout.buffer`, so Windows performs no newline translation. The raw stdout is LF-only and needs no CRLF normalization. A PowerShell `>` capture re-encodes text and must not be used for hashing.
- **Hail.** I added this replay for independent corroboration. The source was streamed over SSH into a `mktemp -d` directory, arrived byte-exact (same SHA-256), and the directory was deleted afterwards.
- **Git claims.** HEAD is `250deaca…f57`. The local `origin/main` ref `0d3d79ae960faf15d0d405b69c10f8a70c760d14` is an ancestor of HEAD (`git merge-base --is-ancestor`). I did not fetch.
- **Stdout content** matches the note:
  - 11,094 clean edges, which equals 2·Σ_{p≤128}(⌊(2p−1)/3⌋+1);
  - 105 + 210 synthetic intervals;
  - ones, bad columns and T_384 of 175, 378, 7184 for BC-05; 198, 381, 9043 for BC-06; 194, 379, 670577 for BC-07;
  - 73,920 = 384·385/2 intervals per constant;
  - 702 = 2·C(27,2) atomic windows;
  - three positive radical gaps.

## 2. Independent AST audit

I wrote my own scanner (`ast.walk` over the parsed source). It does not reuse the script's `check_ast`.

| Check | Result |
|---|---|
| `float` / `complex` literals | 0 / 0 |
| `Name` or `Attribute` `float` / `complex` (constructors) | 0 / 0 |
| `ast.Div`, including augmented assignment | 0 (augmented operators present: only `Add` and `BitOr`) |
| `ast.Assert` | 0 |
| `ast.MatMult` | 0 |
| `**` | 14 occurrences. Every exponent is 2, 6, `degree` or `degree - 1` with `degree` ∈ {3, 4}, so all are nonnegative integers and no float arises. |
| Imports | `ast`, `sys`, `fractions.Fraction`, `itertools.product`, `math.factorial` (returns `int`), `pathlib.Path` |
| `Fraction` called with string arguments | 0 |

The source is ASCII with zero CR bytes. The script's own guard passes its seven negative fixtures. Its blind spots are listed in N6.

## 3. Re-derivation of the §5.4 carry proof

I checked every step by hand and recomputed every number in exact arithmetic.

1. **Equations and brackets.**
   - The translations are (y+1)³ − 2 = y³+3y²+3y−1, then (y+1)³ − (y+1) − 1 = y³+3y²+2y−1, and (y+3)⁴ − 10(y+3)² + 1 = y⁴+12y³+44y²+48y−8.
   - X³−2 and X³−X−1 increase on (1, 2), with endpoint values (−1, 6) and (−1, 5).
   - X⁴−10X²+1 increases on (√5, ∞), with values −8 at 3 and 97 at 4.
   - The rational root test gives irrationality of the cubic roots. For x = √2 + √3, 1/x = √3 − √2, so x ± 1/x give 2√3 and 2√2 and the field has degree 4.
   - The benchmark identifiers BC-05, BC-06 and BC-07 match `docs/benchmarks/classical-constants.toml`.
2. **Carry identity, positivity and size.**
   - The nonnegative Cauchy expansion gives f(y) = Σ_j R_j 2^{−j}. Hence T_j = 2^j(C − Σ_{n≤j} R_n 2^{−n}) = Σ_{k≥1} 2^{−k} R_{j+k}, with T_0 = C and T_j = 2T_{j−1} − R_j ∈ ℤ.
   - **Positivity.** For i ∈ E with di > j, the diagonal tuple (i, …, i) gives R_{di} ≥ b_d = 1. So T_j ≥ 1.
   - **Tail bound.** Fixing h−1 entries gives c^{(h)}_n ≤ S(n)^{h−1}. Put s = S(j) and q ≤ d−1. If s ≥ 1, then s + k ≤ s(1+k), so (s+k)^q ≤ s^q(1+k)^q ≤ (1+s^{d−1})(1+k)^{d−1}. If s = 0, then k^q ≤ (1+k)^{d−1}. The note omits this one-line step (N2).
   - **Constants.** The moments Σ k^m 2^{−k} for m = 0, …, 3 are 1, 2, 6, 26. Hence M₂ = 1+4+6 = 11, M₃ = 1+6+18+26 = 51, and A_f = 77, 66, 5355.
3. **Deleted columns.**
   - Badness of a column j ≤ V is intrinsic: every tuple summing to j has all entries at most j.
   - Each lower degree h < d hits at most S^h columns. Repeated-coordinate sums lie in {2a + i₃ + ⋯ + i_d}, which has at most S^{d−1} elements. So B ≤ dS^{d−1}, also when S = 0.
   - The lower mass satisfies Σ_{j≤V} L_j ≤ Σ_{h<d} b_h S(V)^h ≤ (Σ_{h<d} b_h)(1+S(V)^{d−1}).
4. **Divisibility and warm-up.**
   - d! = 6 = 3·2 and 24 = 3·8. On a good column R_j = r_j = d!·w_j, so T_j ≡ 2T_{j−1} (mod g) and T_{a+t} ≡ 2^t T_a.
   - With e = log₂ g, both T_{a+e} and T_{a+e+1} are divisible by g. The first settled step is therefore j = a+e+1.
   - T_{a+e−1} ≡ 2^{e−1}T_a fails to be divisible by g for odd T_a, which confirms the off-by-one remark.
5. **Pairing.**
   - On a settled step v_j = 2v_{j−1} − 3w_j with v ≥ 1. If v_{j−1} = 1 then w_j = 0 and v_j = 2; otherwise v_{j−1} ≥ 2. Either way T_{j−1} + T_j ≥ 3g.
   - A retained run of m steps has preceding carries T_p, …, T_{q−1}. Its ⌊m/2⌋ disjoint pairs, each anchored at a settled step, give at least 3g⌊m/2⌋ = K_d(m − (m mod 2)), where K_d = 3g/2.
   - Each run loses at most e + 1 columns, and J ≤ B + 1.
6. **Whole-interval telescoping.**
   - The identity Σ_{U<j≤V} R_j = Σ T_{j−1} + T_U − T_V is exact. Dropping T_U ≥ 1 and the uncounted T_{j−1} ≥ 1 gives Σ r_j ≥ K_d(V−U−B−(e+1)J) − T_V − Σ L_j. This also holds when the bracket is negative.
   - Since B + (e+1)J ≤ (e+2)dS(V)^{d−1} + e + 1, the error coefficient is C_f = K_d((e+2)d+e+1) + A_f + Σ_{h<d} b_h. This gives 33+77+6 = **116**, 33+66+5 = **104** and 288+5355+104 = **5747**.
7. **Effective bound.**
   - At U = 0, Σ_{j≤N} r_j ≤ S(N)^d. For C_f ≥ 1, (S+C_f)^d ≥ S^d + dC_f S^{d−1} + C_f^d ≥ S^d + C_f(1+S^{d−1}). Hence S(N) ≥ (K_dN)^{1/d} − C_f for every N.
   - This error is O(1). Phase 64 Theorem 3 has O(N^{2/9}) and O(N^{3/16}), so the note's comparison is accurate.

**Independent finite evidence (§11).** A recomputation of the three prefixes by a different method reproduces the script's data exactly. A randomized stress test of abstract carry systems with long good runs (330,053 settled steps) confirms all of the following:
- J ≤ B+1;
- unsettled steps ≤ B + eJ;
- the run bound of item 6;
- the telescoping identity.

## 4. Normalization audit (both directions, endpoints)

### 4.1 β_d = 1/λ_*(d)

- **Interval condition and measure domination.**
  - For a finite measure μ on [0, d], μ((u,v]) ≥ λ(v−u) for all 0 ≤ u < v ≤ 1 is equivalent to μ ≥ λσ. A nonnegative continuous test function is approximated from below by step functions on (0, 1] and integrated as a Riemann sum.
  - The point 0 carries nonnegative μ-mass and zero σ-mass. On (1, d] the target vanishes. Domination against all nonnegative continuous tests on a compact metric space implies setwise domination by regularity.
- **The two inequalities.**
  - If ν is feasible with mass M, then ν/M is a probability measure at level M^{−d}. Conversely, a probability measure p at level λ gives λ^{−1/d}p, which has mass power λ^{−1}. Both inequalities are therefore correct.
  - The Abel density t^{1/d−1}/Γ(1/d) has d-fold convolution 1 on (0, ∞) by the beta integral. Truncation to (0, 1] does not change the convolution on [0, 1]. So λ_* ≥ Γ(1+1/d)^d > 0.
  - Attainment follows from weak compactness on [0, 1], weak continuity of convolution and closedness of domination. Together with a closed-mass exclusion this gives strictness.

### 4.2 Forward transfer: empirical measures to the weak limit

- **Lattice identity.** ν_N^{*d}((u,v]) = N^{−1} Σ_{⌊uN⌋<j≤⌊vN⌋} r_j holds exactly. For integer j, uN < j ≤ vN is the same as ⌊uN⌋ < j ≤ ⌊vN⌋. Every tuple summing to j ≤ N has entries at most N.
- **Error.** On a sequence realizing a finite liminf, the error is K_d/N + C_f(1+S(N)^{d−1})/N → 0, uniformly over windows.
- **Portmanteau.** The closed-set form needs convergence of total mass, which holds. Then exhaust (u, v] by [u_m, v] with u_m ↓ u. This is valid with atoms at 0 and at 1.
- **Conclusion.** ν/K_d^{1/d} is feasible, so ℓ^d ≥ K_dβ_d.
- **Agreement with Phase 64.** The step agrees with Phase 64 (2.6) in probability coordinates (`w1-wc-wildcard-neon.md` L198). Restricting to the realizing sequence closes the uniformity gap of Phase 64 referee item M3 (`r1-wc-wildcard-review-opus.md` L108).

### 4.3 Reverse transfer: weak limit to empirical windows

- For open (u, v), the open-set portmanteau gives liminf p_N^{*d}((u,v]) ≥ p^{*d}((u,v)) ≥ λ(v−u).
- A finite mesh of open intervals inside each (u, v], losing at most two mesh widths, makes the estimate uniform in moving endpoints.
- The rescaling ν = ℓp multiplies the level by ℓ^d. This direction is correct. It is not needed for the table, but it confirms that the normalization loses nothing.

### 4.4 β₄ ≥ β₂: pitfall checklist

| Possible pitfall | Check | Result |
|---|---|---|
| Domain | η = ν^{*2}\|[0,1] is a finite positive Borel measure on [0, 1], which is the admissible class for β₂. | No issue |
| Restriction and endpoints | ν^{*2} = η + η′ with η′ supported on (1, 2]. Every 2-fold sum that uses η′ is strictly above 1. So (η^{*2})\|[0,1] = (ν^{*4})\|[0,1], including atoms exactly at 0 and 1. | No issue |
| Domination | η^{*2} ≥ σ on [0, 1], and σ = 0 on (1, 2]. | No issue |
| Scaling | η([0,1]) ≤ ν^{*2}([0,2]) = ν([0,1])², so β₂ ≤ η([0,1])² ≤ ν([0,1])⁴. The result is β₄ ≥ β₂. The squared form β₄ ≥ β₂² would be wrong: ν itself need not be feasible for β₂, and the false form would give ≈ 1.3715. No factorial enters. | No issue |
| Certificate normalization | Five sources define β_h as the infimum of μ([0,1])^h over finite positive measures on [0, 1] with μ^{*h} ≥ Lebesgue on [0, 1]: GF-474 (`GF.toml` L6940), Phase 54 (`w2-ex-q-conv-astra.md` L3), Phase 55 (`w2-ex-q-conv-exchange-astra.md` L14), Candidate Q v4 (paper.tex L73) and the note's §2. | Identical |
| Strictness | Every one of the 435 leaves is strictly negative; the worst, row 374, lies in (−10⁻⁶, 0) as an exact rational. Attainment gives β₂ > 585561/500000. Then β₄ ≥ β₂ gives a strict bound without using attainment for β₄. | No issue |
| Prior acceptance of the lemma | The lemma appears in Phase 55 (exchange L40, R2-Ex-Q-Grok L46), Candidate P v7 (L65, L400) and Candidate Q v4 (L139). | Already accepted |

**Conclusion.** ℓ⁴ ≥ 12β₄ ≥ 12β₂ > 12·585561/500000 = 1756683/125000. The decimal 1.936180 is a strict floor and the six-place floor is maximal (§4.5).

**Margin note.** This constant rests on the narrowest certificate in the chain, row 374. The 411-leaf fallback, 1.936159, has a worst leaf of −12 millionths. The note correctly keeps both in its tables.

### 4.5 Radicals

All bounds were checked by integer powering in my own code. "Maximal" means that adding 10⁻⁶ to the decimal makes its d-th power exceed the radicand.

| Radicand | d | Decimal floor | Gap a·10^{6d} − b·m^d | Maximal |
|---|---:|---:|---:|---|
| 867/250 | 3 | 1.513653 | 221295025980750 | yes |
| 351321/25000 | 4 | 1.936159 | 19765169127767375975000 | yes |
| 1756683/125000 | 4 | 1.936180 | 1887516581692780000000000 | yes |
| 171/50 (GF-474) | 3 | 1.506637 | 86684059157350 | yes |
| 687/50 (GF-474) | 4 | 1.925292 | 486809741257622515200 | yes |

**Exact rational identities, all verified:**
- 12·117107/100000 = 351321/25000;
- 12·585561/500000 = 1756683/125000, which exceeds the former by 39/62500;
- 585561/500000 − 117107/100000 = 13/250000;
- the basis ceilings are 1/(6·289/250) = 125/867, 1/(24·117107/100000) = 12500/351321 and 1/(24·585561/500000) = 62500/1756683.

## 5. ¾ excess retention, cycles and the L² example

- **Charge identity.** Q_j = 6T_{j−1} − 2T_j + P(T_{j−1}) − P(T_j) = 3R_j + T_j + P(T_{j−1}) − P(T_j).
  - The sum Σ Q_j equals 4Σ R_j − 2(T_U − T_V) + P(T_U) − P(T_V), which matches the note.
- **Settled steps.** Put y = 2x − 3w. Then Q_j/g = 2x + 6w + D(x) − D(y).
  - For w = 0 this equals 6 at x = 1, 2, 3, 4 and is at least 10 for x ≥ 5.
  - For w ≥ 1 the surplus over the target 6 + 9(w−1)₊ is y + 3 + D(x) − D(y). When y = 1, x ≡ 2 (mod 3) forces D(x) = 0 and the surplus is 0. When y ≥ 2, D(x) ≥ −2 and D(y) ≤ 0, so the surplus is at least 3.
  - Brute force over 3,002,000 scaled edges with x ≤ 3000 confirms the inequality. The equality set is exactly {w = 0, x ≤ 4} ∪ {y = 1}.
- **Unsettled steps.**
  - The bound Q_j ≥ 3r_j + 1 − 6g uses R_j ≥ r_j, T_j ≥ 1 and P ∈ {4g, −2g, 0}.
  - The target is at most 3r_j + 6g, so the loss is at most 12g − 1, even at a spike.
- **Explicit constant.** The note writes O_f(1 + S(V)^{d−1}). Summing gives
  Σ r_j ≥ K_d(V−U) + ¾ Σ (r_j − d!)₊ − [3g(B+eJ) + g + T_V/2 + Σ L_j].
  - With the bounds of §3, an admissible constant is C′_f = 3g((e+1)d+e) + g + A_f/2 + Σ_{h<d} b_h = 177/2, 82 and 6491/2. This is my derivation.
  - My real-data and randomized tests verify the inequality before S is substituted.
- **Sharpness.**
  - On the four-cycle 1→2→4→8→1 with weights 0, 0, 0, 5, the identity 15g = 6g + ¾·12g holds with equality. Any coefficient c > ¾ fails after enough repetitions of the cycle.
  - The two-cycle 1→2→1 has mass 3g/2 per step and no excess, so K_d cannot be raised on clean trajectories.
  - Both are statements about the abstract positive carry system, as the note says.
- **Relation to Phase 64.** Phase 64 (1.6), with u = 3, corresponds to the potential 12δ and retains ½. The note's potential 2x + D(x) improves this to ¾. This is a genuine strengthening for d = 3 and 4.
- **The L² block example is correct.**
  - The ordered convolution r_A has mass m^d, at most dm nonzero columns and maximum at most m^{d−1}.
  - Cauchy–Schwarz gives energy between m^{2d−1}/d and m^{2d−1} = N.
  - The excess is at most m^d = N^{d/(2d−1)} = o(N^{(d−1)/d}), because d² < (d−1)(2d−1) for d ≥ 3.
  - With the cap H, L² mass of order N gives L¹ mass of order N/H. This is consistent with the L¹/L² caveat in Phase 64 §2.3(3).
- **Remaining labels.** The θ-statement is correctly **Conditional · Paper proof**. The overshoot is correctly **Open**.

## 6. Reconciliation audit

| Item | Claim in the note | Source checked | Status |
|---|---|---|---|
| GF-474 | β₃ > 57/50, β₄ > 229/200; (171/50)^{1/3} > 1.506637 and (687/50)^{1/4} > 1.925292 for both digits, with Ridout | `GF.toml` L6940; Phase 52 `w2-ex-q-sectors-degree-d-sol.md` L92–101 | Correct |
| GF-488 | 231/200 and 117/100, the quartic inheriting the quadratic | `GF.toml` L7180 | Correct |
| GF-496, exchange | 289/250 and 117107/100000 from 64 cubic rows, 411 leaves and the divisor lemma | Phase 55 exchange L14, L40; `GF.toml` L7314 | Correct |
| GF-496, Hail cover | 435 leaves give β₂ > 585561/500000 | Phase 55 `w2-hail-engine-sol.md` L27–28; `r2-hail-review-grok.md` | Correct for β₂. The quartic 585561/500000 is not registered (m1). |
| GF-554 | 51/50, 33/32, 1.4518, 1.8755 | `GF.toml` L8570; Phase 64 Theorem 3 | Correct |
| GF-554 wording | "1.45–2.05× binary … over Adamczewski–Faverjon" uses the Rivoal/Bugeaud ratios | Phase 64 table, L26 and L29: the binary A–F ratios are 2.64–3.45×; 1.45 and 2.05 mix the liminf 1.4518 with the limsup 2.0534 | Correct |
| Candidate P v7 | L299 prints the false equality 12·585561/500000 = 351321/25000 | L299 confirmed; L94 and L194–195 print the 411-leaf quartic; L65 lists β₂ > 585561/500000 and β₄ ≥ β₂ | Correct; see m2 |
| Phase 64 review M1 | Digit sum and nonzero count are kept separate | `r1-wc-wildcard-review-opus.md` L59 | Correct; anchor in N1 |
| No stronger certificate | Strongest registered values are β₂ = 585561/500000, β₃ = 289/250 and β₄ = 117107/100000; BA-256 records failed searches at 1.172–1.175 | grep of `docs/registry`, `notes/phase56–64`, Candidate Q v3/v4; `barriers.toml` L4119 | Correct |
| Brief §5.4 candidate | Brief gave (351321/25000)^{1/4} > 1.936159 for √2 + √3 | Phase 65 dispatch brief, §5.4 | Correctly strengthened to 1.936180 |

## 7. Lean blueprint audit

The cited infrastructure exists and is described accurately:
- `ClassicalDigitBounds.binaryCoefficient` (L550, with `| 0 => 0` and `| n+1 => wordAt 2 1 y n`) and `binaryCoefficient_hasSum` (L573);
- `squareCoefficient` (L608), and `quadraticCarry` from L639;
- `Phase64MonicQuadraticAndWindows.wordCount_fract` (L55);
- `GlobalArithmeticBounds.signedQuadraticCarry_interval_lower` (L2239);
- `wordCount 2 1 y 1 V`, which counts starts n < V with bit d_{n+1} = 1, that is S(V) (`SimpleNormalityKernel.lean` L69).

**Completeness.** The blueprint covers the full finite chain:
- the series;
- the ℤ recurrence and the tail;
- the cap;
- the bad-set images;
- d! divisibility through sorted representatives;
- the run-list-free "settled" count (e+1)B + e;
- the charge cases;
- the `Finset.Ioc` summation;
- instantiation.

It correctly leaves the measure transfer and the Phase 55 certificates as further dependencies. The count (e+1)B + e equals B + e(B+1), which agrees with B + eJ. The displayed public statement is well typed over ℕ under U ≤ V. Corrections are listed in N3.

## 8. Evidence labels

- The theorem labels are correctly separated:
  - **Paper proof** for the interval inequality, the transfer and the composition;
  - **Paper proof + Finite certificate** for the β thresholds;
  - **Finite certificate** for the verifier and the integer comparisons;
  - **External input** (Ridout) only on the historical signed route;
  - **Conditional · Paper proof** for the θ-statement;
  - **Open** for the leading coefficient, the overshoot and the exact β_d.
- Nothing is called **Kernel-verified**. The registry's **Lean-supported paper proof** scopes of GF-474, GF-488 and GF-496 are described correctly.
- Finite prefixes are explicitly given no asymptotic weight.
- The note contains the sentence "Cross-model review is not independent human peer review."
- Two label issues are listed under N3 and N4.

## 9. Findings and exact fixes

### Minor

**m1 · The note's table attributes the composed quartic threshold to GF-496.**
- **Location.** Note §2, the table row "Phase 55, GF-496, Hail cover | 289/250 | 585561/500000".
- **Problem.** GF-496 registers β₄ > 117107/100000 in its title and statement (`GF.toml` L7310, L7314). No Phase 55 document states β₄ > 585561/500000. The value is a Phase 65 composition of GF-496's 435-leaf β₂ with the divisor lemma.
- **Fix.** Relabel the source cell as "Phase 65 composition: GF-496 435-leaf β₂ + divisor lemma (Phase 55 exchange L40)". Add to the scope cell: "not registered in GF-496, whose quartic entry is 117107/100000".

**m2 · The record correction understates what Candidate P v7 already implies.**
- **Location.** Note §2, "Wave IV record correction": "The v7 theorem and table give the still-valid weaker quartic threshold. Phase 65 supplies the stronger quartic constant for the named positive orientation…".
- **Problem.** v7 itself lists β₂ > 585561/500000 and β₄ ≥ β₂ (paper.tex L65; divisor lemma at L400), and its signed Theorem D applies to both orientations with κ₄ = 12 (L299). With the L299 arithmetic corrected, v7's own ingredients already give liminf C_e(N)/N^{1/4} > (1756683/125000)^{1/4} > 1.936180 for **both** binary digits of √2 + √3 and of ∜2. Ridout is the External input. For the quartic constant, Phase 65's new contribution is therefore its Ridout-free proof for the ones; the constant itself is not new.
- **Fix.** Replace the two sentences with: "With L299 corrected, v7's listed results (L65, L400) and its signed Theorem D give (1756683/125000)^{1/4} > 1.936180 for both binary digits of BC-07 (External input: Ridout). v7 prints the weaker 411-leaf radicand at L94, L194–195 and L299. Phase 65 proves the same constant for the ones without Ridout."

**m3 · The understated quartic appears in records the note does not list.**
- **Problem.** The weaker quartic also appears in these places:
  - GF-496: β₄ > 117107/100000 and the h = 4 ceiling < 25000/702642.
  - Candidate Q v3: `paper.tex` L49, L90, L140 and `README.md` L10.
  - Candidate Q v4: `paper.tex` L89, L139 and `README.md` L11.
- **Detail.** Both Candidate Q drafts state β₂ > 585561/500000 and β₄ ≥ β₂ > 117107/100000 side by side. The immediate consequences β₄ > 585561/500000 and limsup n₄(k)/k⁴ < 62500/1756683 appear in the note only in passing (§2, L68).
- **Fix.** Add these locations to the Wave IV correction list. State that the two consequences are new composed paper deductions (**Paper proof + Finite certificate**, zero external inputs) to be registered, for example as a GF-496 erratum or a new GF entry, with no benchmark status change.

### Nit

**N1 · Anchors.**
- "Phase 64 referee M1 and M3" links `r1-wc-wildcard-review-opus.md#L49`, which is a `---` separator. M1 is at L59 and M3 at L108.
- The proof of Phase 64 (2.6) begins at `w1-wc-wildcard-neon.md#L198`. The note uses L197, as the brief did.
- Optional: the "quadratic carry" link could point to `ClassicalDigitBounds.lean#L639`.

**N2 · Precision.**
- In §2, state the admissible class explicitly: "finite positive Borel measures ν on [0, 1]". The whole reconciliation rests on matching GF-474 and Phase 54/55 word for word.
- In §1, item 1, add the one-line step (s+k)^q ≤ s^q(1+k)^q ≤ (1+s^{d−1})(1+k)^{d−1} for s ≥ 1, and k^q ≤ (1+k)^{d−1} for s = 0.

**N3 · Lean blueprint.**
- (a) In step 1, cite and reuse the public `Phase57QuadraticFamily.binaryOnes_eq_one_count : binaryOnes (binaryCoefficient x) N = wordCount 2 1 x 1 N` (`Phase57QuadraticFamily.lean` L803), with `ClassicalDigitBounds.binaryOnes` (L1585), instead of re-translating offsets.
- (b) In step 2, note that `convolution_hasSum` is `private` (`ClassicalDigitBounds.lean` L614). It must be restated in the new module.
- (c) In step 5, "The blueprint is **Paper proof**" assigns an evidence label to a plan. Write instead: "The blueprint is a formalization plan. It adds no Kernel-verified declarations, and the higher-degree formalization is Open." Phase 63 (`w1-g-doubling-window-sol.md` L295) uses comparable wording.

**N4 · Benchmark status.** Add the explicit sentence the brief (§7.4) and project convention require: "No permanent benchmark status changes; BC-05, BC-06 and BC-07 remain open (counts of order N^{1/d} are compatible with zero density)."

**N5 · Finite coverage of settled excess.**
- At the interval level, no settled step with positive excess is ever exercised:
  - synthetic columns lie in {0, 3g}, so w ≤ 1 and the excess is 0;
  - the real prefixes have no settled step.
- The per-edge check (x ≤ 128) and the exact telescoping identity do cover the logic.
- **Fix.** Add randomized abstract trajectories with long good runs. My independent test of this kind (§11; 600 systems, 330,053 settled steps) passes.

**N6 · AST guard blind spots.**
- `check_ast` rejects division, float and complex literals and names, and `assert`. It would not catch a negative or `Fraction`-valued `**` exponent (`2 ** -1` is a float), nor float-returning calls such as `operator.truediv` or `math.sqrt`.
- The current source is clean by my independent scan (§2).
- **Fix.** Reject `ast.Pow` unless the exponent is a nonnegative integer literal or an allowlisted integer name. Reject `math` and `operator` imports other than `factorial`.

## 10. Non-blocking suggestions for later waves

- **First kernel target.** The effective all-N bound needs no measure theory: C₁(N) ≥ (3N)^{1/3} − 116 for BC-05, (3N)^{1/3} − 104 for BC-06 and (12N)^{1/4} − 5747 for BC-07, for every N. It follows from the planned interval theorem at U = 0.
- **∜2.** ∜2 satisfies y⁴ + 4y³ + 6y² + 4y = 1 for y = ∜2 − 1, which is a positive orientation. The same Ridout-free quartic statement therefore applies to its ones, although ∜2 is off the roster.
- **Registration.** Register the following as one family entry, labelled **Paper proof + Finite certificate**, with zero external inputs and no benchmark status change:
  - the positive-orientation interval theorem with explicit C_f;
  - the effective all-N bound;
  - the ¾ retention for d = 3, 4;
  - the composed strict constants.

## 11. Independent check log

All scripts are referee-authored and use exact integer and rational arithmetic. They were run with `python -I -B` on the local host and kept in the session temp directory.

- **`ast_audit.py`** produced the counts in §2.
- **`indep_check.py`** checked:
  - the three translations;
  - M₂ = 11 and M₃ = 51, with tail below 10⁻⁶⁰;
  - A_f and C_f;
  - the five radicals with gaps and six-decimal maximality;
  - the rational identities of §4.5;
  - the charge inequality on 3,002,000 edges and its exact equality set;
  - the two- and four-cycle identities for g = 2 and 8;
  - the block exponents;
  - the counts 11,094 and 351 per degree.
- **`indep_data.py`** recomputed the real prefixes differently:
  - bits by exact integer bisection on the *original* minimal polynomials (x³−2, x³−x−1, x⁴−10x²+1), independent of the translated f;
  - columns by Kronecker-substitution big-integer powers;
  - repeated-coordinate columns from P(z²)·P(z)^{d−2};
  - carries by the direct formula T_j = 2^jC − Σ_{n≤j} R_n 2^{j−n}.

  It reproduced ones 175/198/194, bad 378/381/379 and T_384 = 7184/9043/670577. On all 3 × 73,920 intervals it checked:
  - the carry cap;
  - good-column divisibility;
  - B ≤ dS^{d−1};
  - the lower-mass bound;
  - the baseline theorem with C_f = 116/104/5747;
  - the explicit ¾ form with unsettled ≤ (e+1)B + e.

  It then generated 600 random abstract positive carry systems (seed 20261213, g ∈ {2, 8}, bad-column probabilities 0–0.4, spikes allowed; 22,276 interval starts; 330,053 settled steps). It confirmed:
  - settled-endpoint divisibility;
  - T_{j−1} + T_j ≥ 3g;
  - J ≤ B+1 and unsettled ≤ B + eJ;
  - Σ r ≥ K_d(V−U−B−(e+1)J) − T_V − Σ L;
  - the exact charge identity;
  - the explicit ¾ inequality.

All checks passed. Cross-provider AI review is internal review and is not independent human peer review.
