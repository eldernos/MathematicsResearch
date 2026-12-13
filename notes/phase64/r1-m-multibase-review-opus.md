# Phase 64 Wave I — Referee R1-M (Claude Opus 5.5): Adversarial Review of Team M `W1-M-MultiBase-Neon`

- **Referee:** R1-M, independent cross-provider referee (Claude Opus 5.5). The builder was Gemini 4 Neon.
- **Worktree / branch:** `C:\Users\chaos\MathematicsResearch-phase64`, `research/phase-64-classical-digit-laws` (HEAD `eb07a77d`; deliverables untracked).
- **Audited files (read-only):** `notes/phase64/w1-m-multibase-neon.md` (263 lines), `scripts/phase64_w1_m_multibase_neon.py` (41,830 bytes, SHA-256 `4dca7ff8…6c52ec6a`).
- **Also consulted (read-only):** `NormalityChecker/Phase62MultiBaseLimsup.lean` (`limsupScale`, `multIndep_limsup_discrepancy_ge`, `six_twelve_limsup_discrepancy`), `notes/phase63/w2-ex-multibase-fw-neon.md` (FW-1(4), FW-2C, FW-3A, the definitions of `w*` and `C_rev`), `docs/registry/GF.toml` (`GF-544`), `docs/atlas/barriers.toml` (`BA-293`).
- **Scope disclaimer:** This is a cross-model AI review. It is **not** independent human peer review. It does not change any evidence label or benchmark status.

---

## Verdict

**ACCEPT WITH MAJOR REVISIONS. There are no Critical findings.**

None of the three main theorems is refuted. The following independently re-derived parts are correct:
- the LCM subadditivity identity and inequality (M-1(1));
- the spanning-tree constant for `(6, 10, 15)` (M-1(2));
- the common-grid lock and the exact valuation identity (M-2(1));
- the deep-trough `O(log* X)` ceiling (M-2(2));
- the volumetric bound (M-3(1));
- the `x_alt` construction and its common-horizon contrast (M-3(3));
- both GF-544/BA-293 errata.

However, three problems must be fixed before integration:
1. The headline **"> 2.04×" upgrade of `six_twelve_limsup_discrepancy`** is wrongly attributed to Theorem M-1 and to the existing Lean architecture. If the LCM improvement is put into the kernel-verified theorem's architecture, the gain is only **1.1877×**, giving 0.40066. The extra factor log 72 / log 12 comes from Phase 63's paper-level single-base reverse branch, not from M-1 (Major 1).
2. **Theorem M-2(3)** claims the constant `(1 − o(1))`. Under its own stated range hypothesis it only holds with `(1/2 − o(1))` (Major 2).
3. The **finite certificate for `x_alt`** runs on surrogate stages, not on stages of `x_alt` as defined. The labels also slightly overstate several audits (Minor 1, Notes).

---

## Independent replay (step 1 of the protocol)

| Check | Result |
| :--- | :--- |
| `python -I -B scripts/phase64_w1_m_multibase_neon.py` | exit `0`, stderr `0` bytes |
| `python -I -B -O scripts/phase64_w1_m_multibase_neon.py` | exit `0`, stderr `0` bytes |
| Dual-mode stdout | byte-identical, `381` bytes, SHA-256 `bc340bd0e693e843756673bcfb26fe88c4f5ad17f00461a7d506e8dd30e1ea6d` (matches note) |
| Script SHA-256 / size | `4dca7ff85bd120f61b27a28218c4b9a56c39cf1d7a23f1fb08e7803c6e52ec6a` / `41,830` bytes (matches note) |
| CR bytes (script, note) | `0`, `0` |
| `--fail` control | exit `1` |
| Imports | `ast`, `fractions.Fraction`, `pathlib.Path`, `sys` only; the only `/`, `**`, `float` tokens are inside AST-scanner strings and negative fixtures; division uses `frac_div` |
| Reported totals | `TOTAL_EXACT_CHECKS=13843 FAILURES=0` reproduced. This is the count of `check()` invocations. It includes the 8,053 per-node AST checks, so it is **not** 13,843 mathematical checks (see Note 3). |

**Zero floats confirmed.** All logarithms are computed as rigorous rational brackets: range reduction followed by an atanh series with an explicit tail bound.

---

## Independent recomputation of constants (float cross-check by the referee, outside the certificate)

| Quantity | Note | Referee |
| :--- | :--- | :--- |
| Λ_lcm(6, 12) = 2 log 2 / log 12 + log 3 / log 6 | 1.171033 | 1.1710331 ✓ |
| λ_lcm(6, 12) | 1.148871 | 1.1488706 ✓ |
| Λ_lcm(6, 15), Λ_lcm(10, 15), Λ_lcm(6, 10) | 1.594316, –, – | 1.5943161, 1.4056839, 1.6989700 ✓ |
| Minimum-bottleneck tree on {6, 10, 15} | {6–15, 10–15} | ✓. Both other trees contain 6–10, whose Λ is 1.699. |
| 1/log λ_T | 2.858298 | 2.8582984 ✓; ratio to 1/log φ is 1.375447 ✓ |
| Forward (6, 12): 1/((log 72) log λ_lcm) | 1.6849 | 1.6848827 ✓ |
| 1/C_rev(6, 12) = 1/((log 12) log(log 12 / (2 log 2))) | 0.68956 | 0.6895631 ✓ |
| Ratio to Lean 1/((log 72) log 2) = 0.3373411 | > 2.04× | 2.04411 ✓ (but see Major 1) |
| FW-3A, ν = 1: (6, 12) / (6, 10) / (4, 6) | 0.48931 / 0.40561 / 0.49725 | 0.4893070 / 0.4056167 / 0.4972521 ✓ |
| Lift of c_δ: log 2 / log 1.79248 | 1.1878× | 1.1877077 ✓ |
| EF forward D = 2: 1/((1 + log 136)(log 3)(log 72)) | 0.035997 | 0.0359971 ✓ |
| EF reverse D = 3: 1/((1 + log 132)(log 4)(log 12)) | 0.049345 | 0.0493458 ✓ |
| EF forward D = 5, (6, 12): 1/((1 + log 520)(log 6)(log 72)) | **0.01802** (§1.3 table) | **0.0179907** ✗ (Minor 2) |
| FW-1(4), (2, 3): 1/((1 + log 520)(log 6)²) | **0.04296** (§1.3 table) | **0.0429411** ✗ (Minor 2) |
| D = 2 vs D = 5 forward ratio | > 2.00× | 2.0009 ✓ (narrow margin) |
| K_{6,12}, K_{4,6}, K_{6,10} | 1, 3, 45 | 1, 3, 45 ✓ |

---

## Findings

### Critical

None.

### Major

**Major 1: The "> 2.04×" upgrade of `six_twelve_limsup_discrepancy` is misattributed, and the Lean blueprint would not deliver it (§Executive table, M-1(3), §2.3 step 3, Audit 2).**

The kernel-verified theorem (`Phase62MultiBaseLimsup.lean:1639`) has the following structure:
- It bounds limsup max(R_6, R_12) from below by 1/((log b + log c) · log A).
- It uses **one** window-growth constant, `limsupScale b c = max 2 (w*(b,c)⁻¹) (w*(c,b)⁻¹)` (lines 443–444).
- `six_twelve_scale` proves that this constant equals 2.
- The denominator always carries log(bc) = log 72.

Putting the LCM improvement into that architecture replaces the "2" in `limsupScale` by Λ_lcm (single-ratio ladder) or λ_lcm (2-tier induction). Either way A(6, 12) = max(1.171 or 1.149, 1.631, **1.79248**) = 1.79248. The bound then becomes 1/((log 72) log 1.79248) = **0.40066**, a **1.1877×** gain. This is the same factor the note itself reports for c_δ in M-1(4).

The value 0.68956 = 1/((log 12) log(1/w_12(2))) has **log 12**, not log 72, in the denominator. That comes from the **single-base normalisation of the reverse branch** in Phase 63 FW-2C(3)/FW-1(4) (paper level), combined with a new forward/reverse dichotomy, min(forward, 1/C_rev). M-1's contribution is only the lift of the forward branch from 0.3373 to 1.6849, which lets the reverse branch bind. That contribution is real and necessary: without LCM the forward branch, even at φ, gives only 0.4859 and would still bind. But it is not by itself a 2.04× upgrade of the Lean statement. Consequently:
- (a) Step 3 of §2.3 ("instantiate … in `Phase62MultiBaseLimsup.lean` on `{6, 12}`") would give 0.40066, not 0.68956. Formalising 0.68956 also requires formalising the FW-2C(3) single-base reverse ladder and the eventual-distinct versus cofinal-equal dichotomy. Neither is in the current Lean.
- (b) The headline should be split:
  - a Lean-architecture upgrade of 1.1877× (0.33734 → 0.40066), a formalisation target;
  - a separate `Paper proof` dichotomy bound of 0.68956, which depends on Phase 63 FW-2C(3).
- (c) Do not call the 2.04× figure "an upgrade of `six_twelve_limsup_discrepancy`" without saying that it changes the proof architecture.

I found **no missing prime valuation or orientation** in the value itself:
- `w*(6,12) = w_6(3)` gives the cost (log 6) log(1/0.6131) = 0.8766.
- `w*(12,6) = w_12(2)` gives (log 12) log(1.79248) = 1.4502.
- The max is 1.4502, matching both the Phase 63 definition and the script's `c_rev_bounds`.

**Required fix:** restate M-1(3) and the Executive row as described above, and amend §2.3.

**Major 2: Theorem M-2(3) overstates its constant under its own stated hypothesis (§3.1 Part 3, §3.2 Part 3).**

The proof yields roughly (log ñ₂ − 2 log log N₂)(log log ñ₂) / K_rev marks, and then "substitutes log ñ₂ ≥ (1 − o(1)) log N₁". That gives the stated (1 − o(1))(log N₁)(log log N₁) only if log log N₂ = o(log N₁), that is, N₂ ≤ exp(N₁^{o(1)}).

The theorem instead asserts the bound "in particular for every … pair N₂ ≤ exp(N₁^{1/4})". In that range 2 log log N₂ can be as large as (1/2) log N₁. When ñ₂ sits near its lower bracket Ω(N₁^{1−ρ₁}), the bracket is then only (1/2 − o(1)) log N₁. Two corrections are possible:
- state the general form η₂ log N₂ ≥ (1 − 2θ − o(1)) K_rev⁻¹ (log N₁)(log log N₁) for N₂ ≤ exp(N₁^θ), θ < 1/2; or
- restrict the (1 − o(1)) form to N₂ ≤ exp(N₁^{o(1)}).

The qualitative log log upgrade survives. This part carries the label `External input` (Evertse–Ferretti), with priority withheld.

### Minor

**Minor 1: The `x_alt` finite certificate is run on surrogates, not on stages of `x_alt` (§5 Audit 4, M-3(3)).**

`x_alt` is defined with e₁ = 6 and e_{j+1} = 2^{4e_j}. That gives q₂ = 3^{2^{24}} and N₁ = 2^{20}. The audit instead uses:
- Instance A: q₂ = 3^{600} and horizon N = 256;
- Instance B: q₁ = 2^3, q₂ = 3^4, q₃ = 2^{2000} and horizon N = 540. Here e₁ = 3, which even contradicts e₁ = 6.

These are valid finite surrogates with the same alternating-coprime mechanism, and the results reproduce: G₆ < 7, G₁₂ < 4, G₂ < 7, G₃ > 220 at N = 256, and the mirror case at N = 540. But §5 and the Executive table describe them as "concrete `x_alt` stages" and "audited". Relabel them as "finite surrogate stages (not stages of x_alt)", as was already done for the Q8.5 dyadic surrogate 2⁻⁴ + 2⁻⁶⁴, which is also not the h-sequence (h₂ = 2^{16}).

**Minor 2: Two baseline constants in the §1.3 table are overstated.**
- EF forward (6, 12) at D = 5: the table says 0.01802; the value is **0.017990**.
- FW-1(4) (2, 3) at D = 5: the table says 0.04296; the value is **0.042941**.

The script's rigorous check `c_fwd_d2_lo / c_fwd_d5_hi > 2` is correct, with true ratio 2.0009. The narrow margin should be stated, and the typos fixed.

**Minor 3: The valuation statements for `x_alt` should be inequalities (§4.1 item 2, §4.2 Part 3).**
- At odd j, u_j is chosen coprime to 2 only, so 3 | u_j is possible and v₃(r₆) = e_j + v₃(u_j) ≥ e_j.
- At even j, v₂(r₁₂) = 2e_j + v₂(u_j) ≥ 2e_j.

The orientations (base 6 wins at odd j, base 12 at even j) depend only on the true depths (e_j, ⌈e_j/2⌉) and (e_j, e_j), so they are unaffected. Replace "=" with "≥", or choose u_j coprime to 6.

**Minor 4: Replacing log 2 by log λ_lcm, rather than log Λ_lcm, in FW-2A and FW-3A needs an explicit argument (M-1(4)).**

FW-2A and FW-3A in Phase 63 use a **single-ratio ladder**, (2 + δ)^j N^α. Converting that ladder to the 2-tier golden-type induction is asserted ("zero loss") rather than proved; the induction must hold on a finite range [N^α, N] and hand off to Case 2. The safe replacement for 2 is Λ_lcm. This makes no difference for (6, 12), where w*⁻¹ = 1.79248 dominates A. It does matter for the FW-3A floors:
- with Λ instead of λ, (6, 10) falls from 0.4056 to about 0.3282;
- (4, 6) falls from 0.4973 to about 0.4173.

Either supply the 2-tier finite-range argument or quote the Λ-based values as the proven ones.

**Minor 5: The scope of the volumetric obstruction must be explicit (M-3(1)).**

The bound |𝒞| ≥ (k^k/k!)((D − 1)/r)^k is correct:
- Vol Δ_k = (D − 1)^k / k!;
- AM–GM gives box volume ≤ (r/k)^k;
- k^k/k! ≥ 2^{k−1}, with equality at k = 1, 2 (verified up to k = 50).

But it constrains only coverings fixed **independently of x and of the window**, where every point of the ordered simplex must be covered. An x-adaptive covering of only the ≤ L realised profiles needs only L boxes. "Arbitrary adaptive non-uniform" must therefore mean adaptive widths, not x-dependent choice. Say so, and present M-3(1) as a method barrier of the profile-discretisation architecture (BA-293 style), not as an unconditional limitation. The phrase "exact equality at J = 2, 3" refers to the second inequality only.

**Minor 6: M-3(2) is a constraint-level countermodel (an abstract scale sequence), not a real number x.** The wording "obeying every … shared-prime valuation bound with exponential slack" is not specified or audited. The audit checks only t_{k+1} < t_k + (Λ_lo − 1)t_{k−1}, which uses the conservative bracket and is correct, plus monotonicity. State that the countermodel is a satisfiable scale configuration. Also note that M-1 already gives M = Θ(1) from these constraints, so the countermodel shows M-1 is order-optimal within this information class.

**Minor 7: Priority withholding has gaps.**
- Y1 and Y2 could not be read: ResearchGate returned 403.
- The Question 8.5 "verbatim" quote comes from web-search excerpts, not the primary PDF. Label it "quoted from secondary excerpt; primary text not accessed".
- Y2 §6 already treats collective gcd = 1 (Theorems 6.11, 6.19). M-1(2)'s qualitative spanning-tree/collective-gcd mechanism should therefore also be listed as "priority unassessed (primary not read)". Only the explicit repository-relative constants should be claimed.

### Notes

1. **M-1(1) is correct.** log lcm = Σ_p max(w_b(p)S_b, w_c(p)S_c). The two-case bound and the sum over p | bc give S_b + (Λ − 1)S_c. Δ is divisible by gcd(b^{p_b}, c^{p_c}), which gives the bound 1/((b − 1)(c − 1) lcm).
2. **The M-1(2) induction is consistent.**
   - hmax plus hmin, with the monotonicity of max + (Λ − 1)min, give the bound λ²Q_j on every tree edge.
   - A new hit preserves both invariants.
   - Exhaustion of all-equal cuts is valid: for each prime p some d ∈ B has p ∤ d, so v_p(q) ≤ v_p(d − 1) and q | lcm(d − 1).
   - Connectedness of 𝒯 forces some edge to have distinct cuts.
   - Formalising the tree restriction needs a short new lemma: equality propagates along the tree.
3. **Some audit labels overstate what is checked.**
   - The Audit 2 "60 Lean-4 invariant steps" is a toy update simulation of z values, not a check of the Lean induction.
   - The Lemma M-1a grid compares an *upper* bracket of ln lcm against an *upper* bracket of the RHS plus a 10⁻⁹ tolerance. That is not a rigorous one-sided certificate, though the lemma is exact algebra and equality cases (n = 0 or m = 0) exist. A rigorous version would check per prime: max(n v_p(b), m v_p(c)) against the weighted form.
   - "13,843 exact checks" counts AST nodes.
4. **M-2(1) is correct.**
   - The K_{b,c} case analysis is right, including the depths for (6, 12): n = max(a, b) and m = max(⌈a/2⌉, b).
   - In v_p(Δ) = min(e₁, e₂) for e₁ ≠ e₂: p ∤ u₂ because p | q₂.
   - The bound ñ₂ log d₂ > U₁ − log(q₁/gcd) − log(2(b − 1)) holds. Cut precision 1/(2(d − 1)d^k) ≤ e^{−U} for d ≥ 2.
   - In the M-2(2) bracket, the derivation gives the subtraction term L₁. The note's (log c / log b)L₁ is weaker but valid.
5. **The M-2(2) deep-trough count is correct.** η log N = O(1) and ρ₁ = O(1/log N₁) give log N₂ ≫ N₁, hence O(log* X). For shallow troughs, log log N_{j+1} ≥ (1 − α)⁻¹ log log N_j − O(1), hence O(log log log X). The `x_alt` lower bound of Θ(log* X) holds via N_{j+1} = 2^{64N_j − 4}.
6. **The `x_alt` analysis (M-3(3)) checks out.**
   - The coprime choice of u_{j+1} among two consecutive integers is always possible.
   - Δ ∈ [1, 2q_j − 1], the tail is < 3/q_{j+1}, and x_alt is irrational.
   - 12^{N_j} · 3 · 2^{−e_{j+1}} < 3 · 2^{−3e_{j+1}/4}.
   - log₁₂ N_j = 1.11577e_j − 1.11577 > e_j + 1 for e_j ≥ 19, so j ≥ 2.
   - The base-3 orbit mod 2^e consists of the classes ≡ u, 3u (mod 8), with period 2^{e−2}.
   - 2 is a primitive root mod 3^e.
   - The perturbation term 2/T + 2/N is correct: each ε-interval holds at most one residue class, which recurs about N/T times.
   - T/N → 0 at both parities.
   - Bézout Δ = 1 works only at even→odd transitions, where 2 is a primitive root mod 3^e. The note correctly restricts it to even j. The choice u_{j+1} = (u_j q_{j+1} + 1)/q_j coincides with the "floor + 1" rule.
7. **Both GF-544/BA-293 errata are confirmed against the live files.**
   - `docs/registry/GF.toml:8387` cites "Ann. of Math. 177, 1–59". The published pagination is 513–590.
   - `GF.toml:8383` and `docs/atlas/barriers.toml:4719–4720` still say "2R − 1 base-12 changes". The repaired Phase 63 construction gives exactly 2R; this was Major 2 in `r2-ex-multibase-fw-review-astra.md`, closed in `r2-ex-fw-recheck-astra.md`.
   - The script's toy fixture confirms 2R = 16 shifted (both index conventions) against 2R − 1 = 15 unshifted.
   - Shared files were correctly left untouched.
8. **The Q8.5 liminf = 0 example is correct.** DC₆ + DC₁₂ ≤ about 1.5h_j + 2, and h_j = log₂ log₂(8N_j). Question 8.5 asks about unboundedness, not divergence.
9. **The EF D = 2 / D = 3 admissibility arithmetic reproduces**: row-0 sums of −0.4112 and −0.4237, both < −3/8. The structural row-0 formulas ((3/2)Λ, −15/8, 3 min w) are inherited from `w1-f` and were not re-derived here. Priority is withheld and the result does not break BA-293, as the note says.

---

## Required changes before integration

1. Fix Major 1: split the 1.1877× Lean-architecture upgrade from the 0.68956 paper-level dichotomy, and amend the §2.3 blueprint.
2. Fix Major 2: correct the M-2(3) constant to (1 − 2θ − o(1)), or restrict the range.
3. Fix Minors 1–3 (relabel the surrogates, correct 0.01802 → 0.01799 and 0.04296 → 0.04294, use "≥" for the valuations). Address Minor 4 by proving the 2-tier step or quoting the Λ-based floors. Add the scoping text for Minors 5–7.

**Evidence labels as they stand after these fixes:**
- M-1(1)–(2) and M-2(1)–(2): `Paper proof`, zero external inputs.
- M-1(3) 0.68956: `Paper proof` depending on Phase 63 FW-2C(3).
- M-1(4) FW-3A: `Conditional`.
- M-2(3) and the D = 2 / D = 3 observations: `Paper proof` + `External input`, priority withheld.
- M-3: `Paper proof` (method barrier and constraint countermodel) + `Finite certificate` on surrogates.

Nothing here is `Kernel-verified`. No benchmark status changes.

*Reminder: this report is a cross-model AI review (Claude Opus 5.5 reviewing Gemini 4 Neon). It is not independent human peer review.*
