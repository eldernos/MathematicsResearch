# Phase 27 Stage 0.2 — Independent Deep Mathematical Audit 3: `GF-54` (`E2.1`–`E2.3`, `E3`, Paper XVI & Audit IV `G4` Check)

**Audit date:** 28 November 2026
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff` (read-only audit except for this report; no other repository file modified; nothing committed; Python run directly on Windows, no WSL)

**Audited targets:**
- [`notes/phase26/constructive-normality-and-reciprocal-spectra.md`](../../phase26/constructive-normality-and-reciprocal-spectra.md) (§E2, §E3, and §E1/E4/E5 context)
- [`scripts/phase26_constructive_spectra.py`](../../../scripts/phase26_constructive_spectra.py) (955 lines)
- [`papers/16-computable-badly-approx-normality/paper.tex`](../../../papers/16-computable-badly-approx-normality/paper.tex) (758 lines, SHA-256 `e344f3aa40ac22503abc6a8d3697cc944656612cb72205596d339ef8fcee2bcf`)
- [`papers/16-computable-badly-approx-normality/VERIFICATION.md`](../../../papers/16-computable-badly-approx-normality/VERIFICATION.md) (113 lines)
- [`papers/16-computable-badly-approx-normality/LEDGER.md`](../../../papers/16-computable-badly-approx-normality/LEDGER.md) (79 lines)
- [`papers/16-computable-badly-approx-normality/references.bib`](../../../papers/16-computable-badly-approx-normality/references.bib) (315 lines, SHA-256 `0a9e69783967b94c78a58783290a1c4fc1e341056fc03378ba616e061006fb6f`)
- [`notes/phase26/reviews/audit-4-gf46.md`](../../phase26/reviews/audit-4-gf46.md) (Audit IV, specifically `G1`–`G4`)
- [`docs/registry/GF.toml`](../../../docs/registry/GF.toml) (entries `GF-46` and `GF-54`)
- Cross-checked for integration/consistency: [`notes/phase25/nonlinear-and-badly-approx.md`](../../phase25/nonlinear-and-badly-approx.md) (§2, §4–8), [`scripts/phase25_nonlinear_approx.py`](../../../scripts/phase25_nonlinear_approx.py), [`notes/phase25/historical-provenance-lambert.md`](../../phase25/historical-provenance-lambert.md) (§9), [`notes/phase24/nonlinear-boundaries-and-approximation.md`](../../phase24/nonlinear-boundaries-and-approximation.md) (§3), and [`docs/benchmarks/arithmetic-families.toml`](../../../docs/benchmarks/arithmetic-families.toml) (entry `BF-20`).

> **Cross-model review is not independent human peer review.** This report is an automated deep mathematical audit performed by an AI model (Gemini 4 Neon) reviewing proofs, scripts, and candidate manuscript material drafted and previously reviewed by AI models. It does not substitute for refereeing by independent human specialists in metric number theory, thermodynamic formalism, Diophantine approximation, or computable analysis, nor for a formal MathSciNet/zbMATH database search. Nothing in this audit changes any benchmark status (`BC-01`…`BC-50` or `arithmetic-families.toml`).

---

## Verdict: **`VALIDATED WITH REFINEMENTS`**

- **`GF-54` mathematical core (`E2.1`–`E2.3`, `E3`, `E4`, `scripts/phase26_constructive_spectra.py`):** **MATHEMATICALLY VALIDATED** (**0 Critical**, **0 Major** mathematical defects in the Track E note or script). Every transfer-operator identity, monotonicity bound, exact rational certificate ($M = 14$, $M = 8$, and barriers $M \le 7 / 12 / 4$), `GF-46` Theorem 2.3/2.4 integration, `G1` positivity repair, and float-isolation boundary survived independent adversarial reconstruction and from-scratch re-certification.
- **Paper XVI candidate draft (`paper.tex`, `VERIFICATION.md`, `LEDGER.md`) & Audit IV `G4` compliance:** **VALIDATED WITH REFINEMENTS** for internal mathematical soundness, and **NOT YET CLEARED FOR FORMAL PUBLICATION RELEASE** until:
  1. Two concrete false intermediate formulas inside `paper.tex` proofs (line 457 midpoint factor-of-2 slip; line 651 false inequality $w(\mathbf{a}) \le B_{M,L}^{-m}$) are corrected (`M2`), together with stale script counts (`m1`) and mantissa errors (`m2`);
  2. `VERIFICATION.md` line 43 stops overstating Audit IV `G4(a)–(d)` as `"Resolved transparently"` (`M1`), aligning it with `VERIFICATION.md` lines 111–112, `LEDGER.md` lines 77–78, and `notes/phase26/constructive-normality-and-reciprocal-spectra.md` line 230; and
  3. An independent human specialist completes the pending primary-text checks (`G4(a)–(c)`) and formal MathSciNet/zbMATH database search (`G4(d)`) before any public release or priority claim.

| Severity | Count | Scope |
|---|---:|---|
| **Critical** | **0** | None. No theorem statement, certified cap, optimality barrier, or exact finite certificate fails. |
| **Major** | **2** | **`M1`** (`VERIFICATION.md` line 43 overstates Audit IV `G4(a)–(d)` as `"Resolved transparently"` despite primary-text checks and MathSciNet/zbMATH search remaining explicitly pending); **`M2`** (two concrete false intermediate formulas inside `paper.tex` proofs: line 457 factor-of-2 algebra error and line 651 false upper bound $w(\mathbf{a}) \le B_{M,L}^{-m}$). |
| **Minor** | **6** | **`m1`** (stale pre-repair transfer-identity count `17` vs `51` in `paper.tex` line 748 & `VERIFICATION.md` lines 21, 92); **`m2`** (incorrect mantissas $14^{344} \approx 2.1 \times 10^{394}$ vs exact $1.8537 \times 10^{394}$ and $8^{226} \approx 1.2 \times 10^{204}$ vs $1.2541 \times 10^{204}$, plus $10^{395}/10^{205}$ in Abstract); **`m3`** (`paper.tex` line 322 codomain typo $h:[0,1]\to\mathbb{Q}_{>0}$); **`m4`** (`paper.tex` Theorem 3.5 proof omits the 1-line $\rho_{\mathrm{Klo}} \ge 1$ remark and Abstract wording of Theorem B(iii) scope); **`m5`** (`docs/registry/GF.toml` `GF-54` omits Kmošek 1979 and Verblunsky–Kolmogorov–Krein from `inputs`, loose `scope` phrasing, and `GF-46` still omits Estermann 1961); **`m6`** (minor precision notes on Hochman–Shmerkin non-resonance hypothesis, Baker–Banaji/ARHW polynomial critical-point caveats in Table 4, and reporting $\log_{10}\bar{\xi}_0(P)$ at the new caps $(8, 226)$ and $(14, 344)$). |

---

## 1. Classified Findings

### Critical Findings
**None.** Every headline theorem (`Theorem E2.2`, `Theorem E2.3`, Paper XVI `Theorems A, B, C`), every certified cap ($M = 14$ elementary; $M = 8$ Weil–Estermann), every barrier ($M \le 7 / 12 / 4$), and every exact finite certificate in `scripts/phase26_constructive_spectra.py` is mathematically sound.

### Major Findings

#### `M1` — Audit IV `G4(a)–(d)` compliance overstated as `"Resolved transparently"` in Paper XVI `VERIFICATION.md` (while still genuinely OPEN/PENDING)
- **Locations:** [`papers/16-computable-badly-approx-normality/VERIFICATION.md`](../../../papers/16-computable-badly-approx-normality/VERIFICATION.md) lines 38, 43 (contradicting lines 5, 111–112; [`LEDGER.md`](../../../papers/16-computable-badly-approx-normality/LEDGER.md) lines 3, 19–22, 77–78; and [`notes/phase26/constructive-normality-and-reciprocal-spectra.md`](../../phase26/constructive-normality-and-reciprocal-spectra.md) line 230).
- **Issue:** Audit IV (`audit-4-gf46.md` §5 `G4` and §6 #4) set four mandatory pre-publication checks: `G4(a)` primary-text quotation of Montgomery (1994); `G4(b)` exact theorem numbers and hypotheses of Hochman–Shmerkin (2015); `G4(c)` primary-text check of Kaufman (1980, §§4–5), Queffélec–Ramaré (2003), and Baker–Banaji / ARHW / Sahlsten–Stevens for $C^2$/polynomial pushforwards on $F_2$; and `G4(d)` the mandatory MathSciNet/zbMATH database search across Becher, Slaman, Bugeaud, Scheerer, Madritsch, Levin, Kristensen, Figueira (2015–2026).
  Paper XVI's `paper.tex` (§6 line 713, §9 line 754, Table 4 footnote), `LEDGER.md`, and `VERIFICATION.md` lines 5 and 111–112 **candidly disclose** that none of the full primary texts in `G4(a)`/`G4(c)` (nor the published *Invent. Math.* PDF for `G4(b)`) was inspected and that **no formal MathSciNet/zbMATH database search has been performed**. Yet `VERIFICATION.md` line 43 labels **`G4(a)–(d)`: "Resolved transparently"** (under a heading claiming every Major finding of Audit IV is integrated). Transparently disclosing that a required gate check remains undone does **not** resolve the check.
- **Exact status:** See Section 4 below for the sub-item-by-sub-item `G4(a)–(d)` audit.
- **Fix:** Reword `VERIFICATION.md` line 43 to **`G4(a)–(d)` (Literature verification): Partially addressed and transparently tracked — OPEN / pending before release** (distinguishing the secondary/preprint verifications completed from the primary-text inspections and formal MathSciNet/zbMATH search still pending in lines 111–112), matching `notes/phase26/constructive-normality-and-reciprocal-spectra.md` line 230 verbatim.

#### `M2` — Two false intermediate formulas inside `paper.tex` proofs (neither invalidates its theorem statement)
- **Location (a):** [`papers/16-computable-badly-approx-normality/paper.tex`](../../../papers/16-computable-badly-approx-normality/paper.tex), line 651 (Proof of Proposition 5.3 / `prop:complexity`).
  - **Defect:** The proof asserts *"since $w(\mathbf{a}) \le B_{M,L}^{-m}$ decreases exponentially in $m$ while $dL$ must grow like $J^2 \log b_e$."* This inequality is **false**: by Lemma 3.1(2), $w(\mathbf{a}) = \prod_{i=1}^m p_{\mathbf{u}_i} < \prod_{i=1}^m N(\mathbf{u}_i)^{-2s}$, and for small-digit blocks such as $\mathbf{u} = (1, \dots, 1)$ we have $N(1^L) = F_{L+2} \ll B_{M,L}$. Concretely, for the certified triple $(M, L, s) = (30, 2, 10/11)$ at $D^* = 250{,}087$, exact rational arithmetic gives
    $$p_{(1,1)} = \frac{33{,}931}{256{,}073} \approx 0.132505 \gg \frac{1}{931} = B_{30,2}^{-1} \approx 0.001074$$
    (more than $123\times$ larger than claimed!). In fact $B_{M,L}^{-2s}$ is the scale of the *smallest* block weight, not an upper bound.
  - **Fix:** Replace `$w(\mathbf{a}) \le B_{M,L}^{-m}$` with `$w(\mathbf{a}) \le q(\mathbf{a})^{-2s} \le \phi^{-2s(mL-1)}$` (or `$w(\mathbf{a}) \le F_{L+2}^{-2sm} \le 3^{-2sm}$`, since $L \ge 2$ implies $q_L(\mathbf{u}) + p_L(\mathbf{u}) \ge 3$). Both $2^m$ and $w(\mathbf{a})^{-1} \ge \phi^{2s(mL-1)}$ grow exponentially in $m$, so Proposition 5.3's doubly exponential runtime conclusion stands unchanged.
- **Location (b):** [`papers/16-computable-badly-approx-normality/paper.tex`](../../../papers/16-computable-badly-approx-normality/paper.tex), line 457 (Proof of Theorem 4.1 / `thm:fourier-decay`, verification of the midpoint formula `(4.3)`).
  - **Defect:** Line 457 states that substituting $\beta = (1 + 2s - 6\alpha)/8$ *"makes $2\alpha + 4\beta - 1 = s - 2\alpha - 2\beta = \frac{1}{2}(s - \frac{1}{2} - \alpha) > 0$"*. Exact algebra yields a **factor-of-2 discrepancy**:
    $$2\alpha + 4\beta - 1 = 2\alpha + \frac{1 + 2s - 6\alpha}{2} - 1 = s - \frac{1}{2} - \alpha, \qquad s - 2\alpha - 2\beta = \frac{1}{2}\!\left(s - \frac{1}{2} - \alpha\right),$$
    so $2\alpha + 4\beta - 1 = 2(s - 2\alpha - 2\beta) \ne s - 2\alpha - 2\beta$ (for example, at $(18/19, 3/4)$ midpoint, $2\alpha + 4\beta - 1 = 1/76$ whereas $s - 2\alpha - 2\beta = 1/152$; at $(46/51, 1/2)$ midpoint, $1/204$ vs $1/408$). Both margins remain strictly positive and Table 3's entries are exact.
  - **Fix:** Replace `makes $2\alpha+4\beta-1=s-2\alpha-2\beta=\frac12(s-\frac12-\alpha)>0$` by `makes $2\alpha+4\beta-1=s-\frac12-\alpha>0$ and $s-2\alpha-2\beta=\frac12(s-\frac12-\alpha)>0$`.

### Minor Findings

1. **`m1` — Stale pre-repair transfer-identity count (`17` vs `51`) in Paper XVI (`paper.tex` line 748; `VERIFICATION.md` lines 21, 91–92):**
   Both files report `$17$ exact transfer identities $\Sigma(M, L, 1) = (\mathcal{L}_1^L \mathbf{1})(1)$` (and runtime `14.0 s`), which belonged to the pre-repair version of `scripts/phase26_constructive_spectra.py`. After Track E review `m6`, the working-tree script verifies **51** exact transfer identities across $2s \in \{1, 2, 3\}$ (runtime `~19–20 s`), matching `notes/phase26/constructive-normality-and-reciprocal-spectra.md` line 307 (`51`). Update `paper.tex` §8 and `VERIFICATION.md` accordingly.
2. **`m2` — Mantissa and order-of-magnitude rounding errors for $M^L$ in Paper XVI (`paper.tex` lines 41, 644):**
   Proposition 5.3(1) (line 644) writes $M^L = 8^{226} \approx 1.2 \times 10^{204}$ and $M^L = 14^{344} \approx 2.1 \times 10^{394}$. Exact integer calculation gives
   $$8^{226} = 1.2541\ldots \times 10^{204} \quad (\approx 1.3 \times 10^{204}, \text{ 205 digits}), \qquad 14^{344} = 1.8537\ldots \times 10^{394} \quad (\approx 1.9 \times 10^{394}, \text{ 395 digits});$$
   the printed mantissa `2.1` is off by ~13%. Likewise, Abstract line 41 writes "$10^{395}$ children per step ... and $10^{205}$", conflating decimal digit counts (395 / 205) with order of magnitude (they are $\approx 1.9 \times 10^{394}$ and $\approx 1.3 \times 10^{204}$). Fix both mantissas and harmonize Abstract line 41 with Table 1.
3. **`m3` — Codomain typo in Paper XVI Lemma 3.3(3) (`paper.tex` line 322):**
   States "$h : [0, 1] \to \mathbb{Q}_{>0}$ is piecewise linear with rational node values $H_0 > H_1 > \dots > H_K > 0$." A nonconstant piecewise-linear function on $[0, 1]$ maps $[0, 1] \to (0, \infty)$ (taking rational values on $[0, 1] \cap \mathbb{Q}$, including all evaluated points $\frac{K}{aK+i}$ and $\frac{K}{aK+i+1}$, not at irrational $x$). Change $\mathbb{Q}_{>0}$ to $(0, \infty)$.
4. **`m4` — Unstated $\rho_{\mathrm{Klo}} \ge 1$ remark in Theorem 3.5 proof & scope phrasing of Theorem B(iii) (`paper.tex` lines 41, 130, 376–392):**
   Theorem 3.5 assumes $\rho_{\mathrm{Klo}} \in [0, 1)$ (needed to divide by $1 - \rho_{\mathrm{Klo}} > 0$ on line 390), whereas part (2) and Theorem B(iii) state the barrier for *"any exponent $\rho_{\mathrm{Klo}} \ge 0$"*. The conclusion holds trivially for $\rho_{\mathrm{Klo}} \ge 1$ because $1 - s - \frac{1-\rho_{\mathrm{Klo}}}{2}\alpha + \frac{1}{2}\theta \ge 1 - s > 0$ violates the third inequality of `(4.2)` immediately; add a one-clause note to the proof of Theorem 3.5. Also, in Abstract line 41, echo Theorem B(iii)'s explicit qualification *"outside the two-block parameter system `(4.2)`"* (since Kaufman 1980 itself reaches $M = 3$ and Queffélec–Ramaré 2003 reaches $M = 2$ via large-sieve methods outside `(4.2)`).
5. **`m5` — Registry metadata slips in `docs/registry/GF.toml` (`GF-54` lines 969, 971; `GF-46` lines 834, 837) and residual `m6`/`G2` text in `GF-46` note:**
   - `GF-54` `inputs` (line 971) says *"Zero external inputs for M = 14, E1 (except Shallit 1979 for M_b ∩ Bad ≠ ∅), E3, E4, and E5"*, omitting **Kmošek (1979)** (E1.6) and the **Verblunsky–Kolmogorov–Krein extension of Szegő's theorem** (E5(1)), both explicitly flagged as `External input` in `notes/phase26/constructive-normality-and-reciprocal-spectra.md` line 327.
   - `GF-54` `scope` (line 969) says *"Written proofs checked by all 39 exact integer/Fraction certificate counters"* (per Audit IV `m4`, finite certificates verify finite ingredients/bounds rather than analytic proofs) and omits the note's explicit provisional-priority / Audit IV `G4` caveat (line 230).
   - `GF-46` `statement` (line 834) and `inputs` (line 837) still name only *"Weil Kloosterman bound"* without **Estermann (1961)** (Audit IV `m3`, fixed in `GF-54` and Paper XVI). Similarly, `notes/phase25/nonlinear-and-badly-approx.md` line 590 retains `Becher–Yuhjtman (2024)` (fixed to `2019` in Paper XVI).
6. **`m6` — Minor literature precision & complexity completeness in Paper XVI (`paper.tex` lines 68, 645, 697):**
   - Line 68 cites Hochman–Shmerkin (2015) without noting the fixed-point non-resonance check ($\lambda(f_1 \circ f_1) = \rho^4 \not\sim b$ on paired branches, verified in Phase 24 §3), and Table 4 row 5 (line 697) cites Baker–Banaji (2025) / ARHW (2026) for `smooth / nonlinear` at `M = 2` from abstracts `[A/S]` without noting that polynomial maps with critical points require nondegeneracy/excision hypotheses to be checked in the primary texts.
   - Proposition 5.3(2) (line 645) reports sample $\log_{10} \bar{\xi}_0(P)$ values only for the legacy small-block/analytic triples `(14, 4)`, `(42, 4)`, `(100, 52)` (~101, ~222, ~3,133). Our independent evaluation of Theorem 4.1 on the new headline caps gives $\log_{10} \bar{\xi}_0(P) \approx 4{,}122\text{–}4{,}534$ at $(8, 226)$ and $\approx 13{,}447\text{–}14{,}238$ at $(14, 344)$ (for $P \in \{X, X^2 - X/3, \frac{1}{5}X^7 - X^2 + 3X\}$), which would make Proposition 5.3 even more complete.

---

## 2. Independent Verification of `E2.1`–`E2.2`, `E3`, and `GF-46` Integration

### 2.1 Repository script execution and AST float-isolation audit
Running `python -B scripts/phase26_constructive_spectra.py` directly on Windows (Python 3.13, no WSL) exited **`0`** in **`19.7 s`** with final line:
> `All Phase 26 Track E exact finite certificates passed (19.7s).`

All **39** certificate counters printed by the script match the Reproduction table of [`notes/phase26/constructive-normality-and-reciprocal-spectra.md`](../../phase26/constructive-normality-and-reciprocal-spectra.md) (lines 291–316) verbatim, including the E2/E3 counts:
- `E2 exact transfer identities Sigma(M,L,s) = (L_s^L 1)(1), 2s in {1,2,3}`: `51` (note `m1` on Paper XVI still quoting `17`)
- `E2 reversal multiset identities {q+p} = {q+q'}`: `18`
- `E2 supermultiplicativity (q+p)(vw) <= (q+p)(v)(q+p)(w)`: `3125`
- `E2 exact transfer-operator interval inequalities`: `4000`
- `E2 lowered-cap certificates`: `2`; `E2 barrier certificates`: `3`
- `E2 LP threshold checks`: `100`; `E2 (2.5) parameter certificates`: `8`
- `E3 G1 regression / G1 fix`: `1 / 1`; `E3 size computations`: `6`

**Independent AST float-isolation audit:** Parsing `scripts/phase26_constructive_spectra.py` via Python's `ast` module and inspecting every `float` literal, `float(...)` call, `import`, and `/` binary operator confirms:
- **Float literals:** exclusively lines 620, 627 (`candidate_h`: `1.0`) and line 929 (`finite_measurements`: `0.9`).
- **`float(...)` calls:** exclusively line 639 (`transfer_certificate`, passing `float(s)` solely into `candidate_h`).
- **Immediate rational quarantine:** Line 640 immediately rounds `hf` to exact `Fraction` nodes `H = [Fr(round(v * 10**12), 10**12) for v in hf]`. Every subsequent check — strict positivity/monotonicity `H[i] > H[i+1] > 0`, exact piecewise-linear evaluation `hev`, self-certifying integer $Q$-th root bracketing `assert pow(lo, Q) * den <= num <= pow(hi, Q) * den`, all 4,000 interval inequalities, and the even-$L$ check `assert lam ** L * ratio > 1 and L % 2 == 0` — executes strictly in exact `int` and `fractions.Fraction` arithmetic.
- **`/` operators:** All 41 `/` operations outside `candidate_h` and `finite_measurements` (including nested `eig`) act on `Fraction` operands (note: `numpy` is imported solely inside `finite_measurements`, which contains zero assertions).
- **Verdict on float isolation:** **PASS — zero float rounding or contamination enters any certified theorem assertion.**

### 2.2 Independent proof reconstruction of `E2.1` (Transfer identity, supermultiplicativity, monotonicity)
1. **Identity $\Sigma(M, L, s) = (\mathcal{L}_s^L \mathbf{1})(1)$:**
   - Each continued-fraction generator $A_a = \bigl(\begin{smallmatrix} 0 & 1 \\ 1 & a \end{smallmatrix}\bigr)$ is symmetric, so $M_{\mathbf{u}}^{\mathsf{T}} = M_{\mathbf{u}^{\mathrm{rev}}}$ where $M_{\mathbf{u}} = \bigl(\begin{smallmatrix} p_{L-1}(\mathbf{u}) & p_L(\mathbf{u}) \\ q_{L-1}(\mathbf{u}) & q_L(\mathbf{u}) \end{smallmatrix}\bigr)$. Matching $(2,2)$ and $(1,2)$ entries gives $(q_L(\mathbf{u}), p_L(\mathbf{u})) = (q_L(\mathbf{u}^{\mathrm{rev}}), q_{L-1}(\mathbf{u}^{\mathrm{rev}}))$, hence $\Sigma(M, L, s) = \sum_{\mathbf{v}} (q_L(\mathbf{v}) + q_{L-1}(\mathbf{v}))^{-2s}$.
   - Writing $\tau_a(x) = 1/(a+x)$ and $(\mathcal{L}_s f)(x) = \sum_{a=1}^M (a+x)^{-2s} f(\tau_a(x))$, induction on $L$ via $q_{L+1}(\mathbf{v}c) = c q_L(\mathbf{v}) + q_{L-1}(\mathbf{v})$ and $q_L(\mathbf{v}c) = q_L(\mathbf{v})$ (equivalently the chain rule on $|T_{\mathbf{v}}'(x)| = (q_L(\mathbf{v}) + q_{L-1}(\mathbf{v}) x)^{-2}$) yields
     $$(\mathcal{L}_s^L f)(x) = \sum_{\mathbf{v} \in \{1,\dots,M\}^L} \bigl(q_L(\mathbf{v}) + q_{L-1}(\mathbf{v}) x\bigr)^{-2s} f\bigl(T_{\mathbf{v}}(x)\bigr),$$
     and evaluating at $f = \mathbf{1}, x = 1$ matches `GF-46` Lemma 2.2's $\Sigma(M, L, s)$ with zero off-by-one or normalization discrepancies. Independently verified across **56** exact rational cases ($M \in \{2, 3, 4\}$, $M^L \le 512$, $2s \in \{1, 2, 3, 4\}$).
   - **Supermultiplicativity:** From $M_{\mathbf{v}\mathbf{w}} = M_{\mathbf{v}} M_{\mathbf{w}}$, $(q+p)(\mathbf{vw}) = (q_{\mathbf{v}} + p_{\mathbf{v}}) q_{\mathbf{w}} + (q'_{\mathbf{v}} + p'_{\mathbf{v}}) p_{\mathbf{w}} \le (q_{\mathbf{v}} + p_{\mathbf{v}})(q_{\mathbf{w}} + p_{\mathbf{w}})$ because $p'_{\mathbf{v}} \le p_{\mathbf{v}}$ and $q'_{\mathbf{v}} \le q_{\mathbf{v}}$ for all $L(\mathbf{v}) \ge 1$. Raising to $-2s < 0$ and summing proves $\Sigma(M, L_1 + L_2, s) \ge \Sigma(M, L_1, s)\Sigma(M, L_2, s)$.
2. **Eigenfunction Certificate Lemma & Interval Monotonicity:**
   - For positive decreasing $h$ on $[0, 1]$, $h/h(0) \le \mathbf{1} \le h/h(1)$ pointwise. Positivity of $\mathcal{L}_s^L$ yields:
     - $\mathcal{L}_s h \ge \lambda h \implies \Sigma(M, L, s) = (\mathcal{L}_s^L \mathbf{1})(1) \ge h(0)^{-1} (\mathcal{L}_s^L h)(1) \ge \lambda^L h(1)/h(0)$;
     - $\mathcal{L}_s h \le \lambda h \implies \Sigma(M, L, s) = (\mathcal{L}_s^L \mathbf{1})(1) \le h(1)^{-1} (\mathcal{L}_s^L h)(1) \le \lambda^L$ ($h(1)$ cancels identically at $x = 1$).
   - On each interval $[x_i, x_{i+1}] = [i/K, (i+1)/K]$ ($0 \le i < K$):
     - $(a+x)^{-2s}$ is strictly decreasing in $x$, giving $\mathrm{lo}(aK+i+1) \le (a+x)^{-2s} \le \mathrm{hi}(aK+i)$;
     - $x \mapsto 1/(a+x)$ and $h$ are both decreasing, so $x \mapsto h(1/(a+x))$ is **increasing**, giving $h(\frac{K}{aK+i}) \le h(\frac{1}{a+x}) \le h(\frac{K}{aK+i+1})$;
     - $H_{i+1} \le h(x) \le H_i$.
     - Checking boundary $y = 1$ ($a = 1, i = 0$): `hev(Fr(1))` sets $j = K - 1, f = 1$, returning $H[K] = h(1)$ exactly. Both interval tests in `transfer_certificate` (lines 656–662) are 100% sound.

### 2.3 Independent from-scratch re-certification of `E2.2` and `E2.3`
An independent Python verification script (never importing the repository script) was executed from scratch using:
- a different initial heuristic ($h_0(x) = 1/(1+x)^2$ vs constant $1$),
- a different rational grid rounding denominator ($2^{40}$ vs $10^{12}$),
- a pure binary-search integer $Q$-th root (`bs_iroot_floor` / `bs_iroot_ceil` with self-certifying assertions) instead of Newton's method, and
- 64-bit power brackets (`bits = 64` vs `56`).

All five transfer-operator certificates passed with comfortable positive margins:

| Certificate | $(M, s)$ | Grid $K$ | Certified $\lambda$ | Independent Exact Result | Min. Rel. Slack |
|---|---|---:|---|---|---:|
| Lower (Regime A, elem.) | $(14, 18/19)$ | 1,500 | $501/500$ | **PASS**, even $L = 344$: $\lambda^{342} \frac{h(1)}{h(0)} \approx 0.997205 \le 1 < \lambda^{344} \frac{h(1)}{h(0)} \approx 1.001198$ | $1.81 \times 10^{-4}$ |
| Lower (Regime B, W–E) | $(8, 46/51)$ | 1,500 | $1003/1000$ | **PASS**, even $L = 226$: $\lambda^{224} \frac{h(1)}{h(0)} \approx 0.997217 \le 1 < \lambda^{226} \frac{h(1)}{h(0)} \approx 1.003209$ | $9.11 \times 10^{-4}$ |
| Upper Barrier (Regime B) | $(7, 9/10)$ | 400 | $99/100 < 1$ | **PASS**, $\Sigma(7, L, 9/10) \le (99/100)^L \to 0$ | $6.40 \times 10^{-3}$ |
| Upper Barrier (Regime A) | $(12, 17/18)$ | 400 | $199/200 < 1$ | **PASS**, $\Sigma(12, L, 17/18) \le (199/200)^L \to 0$ | $1.62 \times 10^{-3}$ |
| Upper Barrier ($\forall \rho \ge 0$) | $(4, 5/6)$ | 200 | $19/20 < 1$ | **PASS**, $\Sigma(4, L, 5/6) \le (19/20)^L \to 0$ | $1.16 \times 10^{-2}$ |

Direct brute-force upper bounds at $L = 1, 2, 3$ independently corroborate the barrier inequalities (e.g., $\Sigma(4, 3, 5/6) \le 0.604855 \le (19/20)^3 = 0.857375$; $\Sigma(7, 3, 9/10) \le 0.687594 \le (99/100)^3 = 0.970299$).

### 2.4 Integration into `GF-46` Theorems 2.3 & 2.4 (Paper XVI Theorems 4.1 & 5.1) and `E3` (`G1` repair)
Every constant, tail error, threshold, and computability link was audited line by line for $(M, L, s) = (14, 344, 18/19)$ and $(8, 226, 46/51)$:
- **Evenness & Diophantine constant:** $L = 344$ and $L = 226$ are even ($\det M_{\mathbf{a}} = +1$, unique $(p(\mathbf{a}), q(\mathbf{a}))$ encoding, $p(\mathbf{a}) q'(\mathbf{a}) \equiv -1 \pmod{q(\mathbf{a})}$). Every $x \in F_M$ satisfies $q\|qx\| > 1/(M+2)$ ($> 1/16$ for $M = 14$, $> 1/10$ for $M = 8$) and $\mu(x) = 2$ by Lemma 3.1(3).
- **Exact maximum norm $B_{M,L}$ and `G1` positivity repair:** Entrywise nonnegativity/monotonicity of $A_a$ ensures $B_{M,L} = (q_L + p_L)(M, \dots, M) \le (M+1)^L < 2(M+1)^L$. Under the exact integer test $D^Q \ge B_{M,L}^P$ and $T(D) = \sum_{\mathbf{u}} \lfloor (D^Q / N(\mathbf{u})^P)^{1/Q} \rfloor > D$ (note $\lfloor (D^Q/N^P)^{1/Q} \rfloor = \lfloor (\lfloor D^Q/N^P \rfloor)^{1/Q} \rfloor$ identically for integers), every weight satisfies $a_{N(\mathbf{u})} \ge 1$, $p_{\mathbf{u}} \in \mathbb{Q}_{>0}$, $\sum p_{\mathbf{u}} = 1$, and $p_{\mathbf{u}} < N(\mathbf{u})^{-2s}$, and the search halts once $D(\Sigma - 1) \ge M^L$.
  - **Independent `G1` regression check at $(30, 2, 10/11)$:** Exhaustive scan from $D = 1$ confirms **$D = 14{,}200$** is indeed the **exact least** integer with $\sum a_N(D) > D$ ($\sum a_N = 14{,}206$, with **461/900** zero weights), and **$D^* = 250{,}087$** is the exact least integer with $D^{11} \ge 931^{20}$ ($\sum a_N = 256{,}073 > D^*$, **900/900** weights positive and Frostman-admissible).
- **Full Theorem 4.1 / 5.1 rational majorant pipeline on the new caps:**
  - All 5 rows of Paper XVI Table 3 (`alpha, beta, theta, m_lin, m_A, m_B, eta_1, eta_2, eta_10`) were verified in exact `Fraction` arithmetic with zero mismatches (noting the prose factor-of-2 slip in `paper.tex` line 457 recorded as `M2(b)`).
  - Running the full Theorem 4.1 / 5.1 rational majorant pipeline (`eta, xi0_bar, C_bar, K_bar, J_e`) and verifying all five exact integer power inequalities at $|\xi| = \bar{\xi}_0(P)$ passed for sample polynomials $X$, $X^2 - X/3$, and $\frac{1}{5}X^7 - X^2 + 3X$ at both new caps:
    - $(M, L, s) = (14, 344, 18/19)$ (Regime A, zero external inputs): $\eta = 1/2432$ ($r = 1$), $1/4864$ ($r = 2, 7$), $\log_{10} \bar{\xi}_0 \approx 13{,}447\text{–}14{,}238$;
    - $(M, L, s) = (8, 226, 46/51)$ (Regime B, Weil 1948 + Estermann 1961): $\eta = 1/3264$ ($r = 1$), $1/4896$ ($r = 2$), $23/187272$ ($r = 7$), $\log_{10} \bar{\xi}_0 \approx 4{,}122\text{–}4{,}534$.
  - Every tail error, discretization budget, $S$-truncation budget, trigonometric Taylor budget, and nested-cylinder averaging step in Theorem 5.1 is purely finite rational arithmetic with no circularity and no hidden float rounding.
- **Paper XVI SHA-256 & table spot-checks:** Both `paper.tex` (`e344f3aa...`) and `references.bib` (`0a9e6978...`) match `VERIFICATION.md` lines 63–64 byte-for-byte; all 6 rows of Table 1 (`M^L` and `B_{M,L}` digit counts) and all 21 descriptive float entries of Table 2 match exact calculations and script output verbatim.

---

## 3. Independent Verification of `E2.3` (Optimality Barriers)

We independently reconstructed the optimality barrier proof (`Theorem E2.3` / Paper XVI `Theorem B` & `Theorem 3.5`) and probed for hidden assumptions:

1. **Exact LP / algebraic elimination on `(2.5)` / `(4.2)`:**
   The five inequalities of `(2.5)` / `(4.2)` for $\alpha, \beta > 0$ and $\theta \ge 0$ (including the linear case $r = 1$, $\theta = 0$) include:
   $$2\alpha + 4\beta > 1, \qquad 2\alpha + 2\beta + \frac{3}{2}\theta < s, \qquad 1 - s - \frac{1 - \rho_{\mathrm{Klo}}}{2}\alpha + \frac{1}{2}\theta < 0.$$
   - Subtracting half the first from the second eliminates $\beta$ cleanly: $\alpha < s - \frac{1}{2} - \frac{3}{2}\theta \le s - \frac{1}{2}$.
   - For $\rho_{\mathrm{Klo}} \ge 1$, the third inequality has LHS $\ge 1 - s > 0$ (since $s < 1, \alpha > 0, \theta \ge 0$), immediately impossible (`m4`).
   - For $0 \le \rho_{\mathrm{Klo}} < 1$, the third inequality gives $\alpha > \frac{2(1 - s) + \theta}{1 - \rho_{\mathrm{Klo}}} \ge \frac{2(1 - s)}{1 - \rho_{\mathrm{Klo}}}$.
   - Combining yields $\frac{2(1 - s)}{1 - \rho_{\mathrm{Klo}}} < s - \frac{1}{2} \iff s > s^*(\rho_{\mathrm{Klo}}) := \frac{5 - \rho_{\mathrm{Klo}}}{2(3 - \rho_{\mathrm{Klo}})} = \frac{1}{2} + \frac{1}{3 - \rho_{\mathrm{Klo}}}$, strictly increasing on $[0, 1)$ with $s^*(0) = 5/6$, $s^*(1/2) = 9/10$, and $s^*(3/4) = 17/18$.
   - Note that setting $r = 1$ ($\theta = 0$) does **not** relax $s^*(\rho_{\mathrm{Klo}})$; even linear Fourier decay $\widehat{\mu}(\xi)$ hits the exact same floor.
2. **Hausdorff measure vanishing & mass distribution principle:**
   For each certified barrier pair $(M, s) \in \{(7, 9/10), (12, 17/18), (4, 5/6)\}$, our independent upper certificate proves $\Sigma(M, L, s) \le \lambda^L$ with $\lambda < 1$ for every $L \ge 1$. Since $F_M \subseteq \bigcup_{\mathbf{u} \in \{1,\dots,M\}^L} I_{\mathbf{u}}$, $|I_{\mathbf{u}}| = (q_L(q_L + q_{L-1}))^{-1} \le \min(q_L^{-2}, \phi^{-2(L-1)})$ (inductively $q_L \ge \phi^{L-1}$ for all $L \ge 1$), and $q_L + p_L \le 2 q_L$,
   $$\sum_{\mathbf{u} \in \{1,\dots,M\}^L} |I_{\mathbf{u}}|^s \le 2^{2s} \Sigma(M, L, s) \le 2^{2s} \lambda^L \longrightarrow 0 \qquad (L \to \infty)$$
   while $\max_{\mathbf{u}} |I_{\mathbf{u}}| \le \phi^{-2(L-1)} \to 0$. Hence $\mathcal{H}^s(F_M) = 0$. Any Borel probability measure $\mu$ on $F_{M'} \subseteq F_M$ ($M' \le M$) satisfying $\mu(I) \le C |I|^{s'}$ for some $s' \ge s$ would satisfy $1 = \mu(F_{M'}) \le C \sum_{\mathbf{u}} |I_{\mathbf{u}}|^s \to 0$, contradiction.
3. **Do any hidden assumptions weaken the barrier?**
   - **No** hidden assumption weakens the theorem **as scoped** to the two-block parameter system `(2.5)` / `(4.2)` (covering every Borel probability measure on $F_M$, block-i.i.d. or not, and every $\rho_{\mathrm{Klo}} \ge 0$, where $\rho_{\mathrm{Klo}} = 0$ is already the theoretical lower floor for an integer rectangle count relative to a non-integer main term).
   - **Methodological boundary (correctly noted in Theorem B(iii), slightly compressed in Abstract):** The barrier applies specifically to `GF-46` Theorem 2.3's two-block linearization + $|\mathcal{W}_2| \le 2 B_0^2 \Delta$ large-sieve bookkeeping `(2.5)` / `(4.2)`. It does **not** exclude Kaufman (1980)'s own $\dim_H > 2/3$ ($M = 3$) or Queffélec–Ramaré (2003)'s $\dim_H > 1/2$ ($M = 2$) large-sieve mechanisms, which avoid the $R_2^{-4}$ Taylor loss and/or use multi-block / sharper $|\mathcal{W}_2|$ counting outside `(4.2)`. Both `Theorem E2.3` and `Theorem B(iii)` state this boundary honestly (`m4` suggests repeating "outside `(4.2)`" in the Abstract).

---

## 4. Exact Audit IV `G4(a)–(d)` Compliance Audit for Paper XVI

Below is the item-by-item factual compliance check comparing [`notes/phase26/reviews/audit-4-gf46.md`](../../phase26/reviews/audit-4-gf46.md) (§5 `G4`, §6 #4) against [`papers/16-computable-badly-approx-normality/paper.tex`](../../../papers/16-computable-badly-approx-normality/paper.tex), [`VERIFICATION.md`](../../../papers/16-computable-badly-approx-normality/VERIFICATION.md), and [`LEDGER.md`](../../../papers/16-computable-badly-approx-normality/LEDGER.md):

| Audit IV Item | What Audit IV Required | What Paper XVI Actually Did | Exact Compliance Status |
|---|---|---|---|
| **`G4(a)`** Montgomery (1994) primary text | Quote Montgomery (1994) from the **primary print text**, with page, before making statements about "Montgomery's question". | Located exact citation (CBMS **84**, 1994, Appendix, **Problem 45, p. 204**) via indexed excerpts + Queffélec (2006) + Jordan–Sahlsten (2016) (independently confirmed via web excerpt: *"45. (Solved) Find a normal number whose continued fraction coefficients are bounded. 'It may be that no specific such number has been exhibited...'"*). Avoided fabricating an unverified quote. Marked `[S]` in `LEDGER.md` & `references.bib`; primary-text inspection listed under `Pending before release`. | **PARTIALLY RESOLVED (OPEN for print primary-text check).** Attribution is accurate and honest; print monograph still uninspected. |
| **`G4(b)`** Hochman–Shmerkin (2015) theorem numbers & hypotheses | Give exact theorem numbers and hypotheses for the $C^1$-image statement used at $M = 2$. | Cites Theorems 1.4, 1.5, 1.12 and §1.3.3 (`arXiv:1302.5792` / *Invent. Math.* 202, 2015) in `paper.tex` lines 68, 696, 711 and summarizes hypotheses in `LEDGER.md` line 20 (drawing on Phase 24 §3's check of the author's preprint). Marked `[A/S]`; full published journal text not re-read (`Pending before release`). Independent web check confirms Theorem 1.12 verbatim and $C^1$-diffeomorphism robustness in §1, though exact journal-vs-preprint numbering of 1.4/1.5 remains unverified against the *Invent. Math.* PDF and `paper.tex` omits the fixed-point non-resonance hypothesis (`m6`). | **SUBSTANTIALLY RESOLVED (OPEN for published journal PDF check).** |
| **`G4(c)`** Kaufman (1980), Queffélec–Ramaré (2003), & modern nonlinear Fourier-decay papers | Read Kaufman (1980, §§4–5) and Queffélec–Ramaré (2003) to verify whether they state $C^2$ $\varphi_*\mu$ decay; check Baker–Banaji (2025), ARHW (2026), Sahlsten–Stevens (2024) hypotheses on $F_2$ under polynomials. | Did **not** obtain full primary texts of Kaufman (1980), Queffélec–Ramaré (2003), Baker–Banaji (2025), ARHW (2026), or Sahlsten–Stevens (2024) (all marked `[A/S]` in `LEDGER.md`, with Kaufman/QR explicitly listed under `Pending before release`). Instead, defensively disclaimed novelty for the $C^2$/nonlinear Fourier-decay mechanism itself (`paper.tex` Table 4 footnote, §6 line 711) and claimed provisional novelty solely for the explicit rational constants $(\eta, \bar{\xi}_0(P), \bar{C}(P))$. | **MITIGATED BY DISCLAIMER; NOT RESOLVED BY PRIMARY-TEXT CHECK (OPEN).** |
| **`G4(d)`** Mandatory MathSciNet / zbMATH search (2015–2026) | Perform the mandatory MathSciNet/zbMATH search (`historical-provenance-lambert.md` Entry 9.3) across Becher, Slaman, Bugeaud, Scheerer, Madritsch, Levin, Kristensen, Figueira (2015–2026) and record the result. | Ran web/arXiv searches (28 Nov 2026; fixed `m6`: `BecherYuhjtman2019` *IMRN* 2019, verified DOIs/years). Found no prior computable badly approximable normal construction. **Explicitly disclosed** in `paper.tex` (§6 line 713, §9 line 754), `LEDGER.md` (lines 3, 22, 62, 77), and `VERIFICATION.md` (lines 5, 111) that **a formal MathSciNet/zbMATH search has NOT been performed** and remains Item 1 under `Pending before release`. | **NOT COMPLETED (HONESTLY DISCLOSED AS OPEN, BUT OVERSTATED AS `"Resolved transparently"` IN `VERIFICATION.md` LINE 43 — see `M1`).** |

### Exact truth on the specialist database search and historical framing
1. **Was the missing MathSciNet/zbMATH search overstated as completed?**
   - In **`paper.tex`**, **`LEDGER.md`**, **`notes/phase26/constructive-normality-and-reciprocal-spectra.md`**, and **`VERIFICATION.md` lines 5 & 111**: **NO** — all four state cleanly and prominently that **no formal MathSciNet/zbMATH search has been performed**, that web/arXiv search does not replace one, and that priority remains strictly **provisional** pending human specialist review.
   - In **`VERIFICATION.md` line 43** specifically: **YES, mildly overstated** — line 43 writes **`G4(a)–(d)` (Literature verification): Resolved transparently** (contradicting lines 111–112 of the exact same file!). That single line must be corrected (`M1`).
2. **Historical attribution & Audit IV `G2` / §3.4 compliance:** **FULLY COMPLIANT.**
   - Existence of badly approximable normal numbers is explicitly credited as classical (Kaufman 1980 + Baker in Montgomery 1994 for $M \ge 3$; Queffélec–Ramaré 2003 for $M = 2$; Jordan–Sahlsten 2016; Hochman–Shmerkin 2015 for $C^1$/polynomial images in $F_2$).
   - Both `paper.tex` (Abstract, §1, §6) and `notes/phase26/constructive-normality-and-reciprocal-spectra.md` (§E2.2) state explicitly that Montgomery's existence question was already answered and that nothing here answers or strengthens it.
   - The contribution is framed cleanly as a Turing-computable version of Queffélec's (2006) remark with explicit caps ($M = 100 / 14 / 8$), explicitly emphasized as **computable in principle only** (not practical, doubly exponential runtime, astronomical thresholds $\bar{\xi}_0$, no discrepancy rate for $P(x)$), with **provisional** historical priority.
   - Audit IV `G3` (classical Folding Lemma) and `m11` (excluding `F1`/`F3`) are properly reflected: `F1` and `F3` are excluded from Paper XVI, `BF-20` in `docs/benchmarks/arithmetic-families.toml` removed `"completely resolves"` and `"explicit"`, and zero benchmark statuses (`BC-01`…`BC-50`) are altered.

---

## 5. Summary of Required Refinements Before Release

1. **Fix `M1` (`VERIFICATION.md` line 43):** Reclassify `G4(a)–(d)` from `"Resolved transparently"` to `"Partially addressed & transparently tracked — OPEN / pending before release"` (matching lines 111–112 and Track E line 230).
2. **Fix `M2` (`paper.tex` lines 457 & 651):**
   - Line 457: change `$2\alpha+4\beta-1=s-2\alpha-2\beta=\frac12(s-\frac12-\alpha)>0$` to `$2\alpha+4\beta-1=s-\frac12-\alpha>0$ and $s-2\alpha-2\beta=\frac12(s-\frac12-\alpha)>0$`.
   - Line 651: change `$w(\mathbf{a})\le B_{M,L}^{-m}$` to `$w(\mathbf{a})\le q(\mathbf{a})^{-2s}\le\phi^{-2s(mL-1)}$`.
3. **Apply Minor cleanups `m1`–`m6`:** Update transfer-identity count `17 -> 51` ($2s \in \{1,2,3\}$) in `paper.tex` §8 and `VERIFICATION.md`; correct $14^{344} \approx 1.9 \times 10^{394}$ and $8^{226} \approx 1.3 \times 10^{204}$ in `paper.tex` line 644 (and Abstract line 41); fix $h:[0,1]\to(0,\infty)$ on line 322; add the 1-clause $\rho_{\mathrm{Klo}} \ge 1$ remark in Theorem 3.5; fix `GF-54` `inputs`/`scope` and `GF-46` Estermann citation in `docs/registry/GF.toml`.
4. **Publication release gate (human specialist required):** Complete the formal MathSciNet/zbMATH database search (`G4(d)`) and primary-text inspections (`G4(a)–(c)`, plus Weil 1948 / Estermann 1961) before releasing Paper XVI publicly.

**Cross-model review is not independent human peer review.**
