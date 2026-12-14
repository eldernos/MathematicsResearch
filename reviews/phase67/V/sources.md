# Phase 67 Team V & R3 · External Source Ledger, Novelty Audit, and Five-Constant / Algebraic Transfer

**Date:** 13 December 2026
**Scope:** Independent source verification (Brief §§2, 7 V.1–V.5) and complete R3 transfer analysis (Brief §6 R3) for $e$, $\sqrt{2}$, $\varphi$, $\ln 2$, $\pi$, and every real irrational algebraic number.
**Evidence vocabulary:** `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. Internal AI review is **not** independent human peer review. No repository files, branches, commits, benchmarks, or archived papers were modified.

---

See [the final transfer note](Transfers.md) for the stronger published algebraic consequence via Proposition ABL, the newer denominator input for logarithms, and the distinction between ordinary and lag ceilings. The following audit reports the input state at intake.

## 1. Baseline Intake & Input Reconciliation (Brief §2)

All repository pins and Phase 66 standalone inputs were verified read-only on 13 December 2026:

| Input | Pinned commit / SHA-256 | Verification status |
|---|---|---|
| Phase 65 frozen mathematics | [`3d6cdd17fec4052534dc342a7fe4e061d44367da`](https://github.com/eldernos/MathematicsResearch/tree/3d6cdd17fec4052534dc342a7fe4e061d44367da), tree `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd` | Verified exact match against local read-only checkout. |
| Phase 65 receipt & phase tip (`research/phase-65-classical-repetitions`) | [`5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`](https://github.com/eldernos/MathematicsResearch/commit/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd), tree `fb9df5ca1d019cc1b7347be6cedd07a50a746b96` | Verified exact match at intake when the review checkout was on this commit (`research/phase-67-recurring-digits` tip equals `5a7a92ca`). |
| Remote `origin/main` at launch | `0d3d79ae960faf15d0d405b69c10f8a70c760d14`, tree `037b3961c10cd9b04cc60e4d8c36492d4afac469` | Verified: PR #7 publication merge; `5a7a92ca` is **not** an ancestor of `origin/main` or local `main` (local `main` is at Phase 43 commit `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, merge base with `5a7a92ca`). Retained verified Phase 65 line (`5a7a92ca` / math `3d6cdd17`). |
| Standalone `Phase66.zip` | SHA-256 `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244` | Exact match with Brief §2. |
| Standalone `SHA256SUMS` | SHA-256 `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d` | Exact match with Brief §2. All **65/65** loose files match `SHA256SUMS` (`0` mismatches). |
| Phase 66 Lean sources (`R1.lean`, `AllBases.lean`, `Density.lean`, `Limit.lean`, `TwoLags.lean`, `D-Markov.lean`) | SHA-256 prefixes `2074df69`, `1674e478`, `e86371dc`, `6e4338b7`, `b2e2cde4`, `5445fce1` | All **6/6** match `gate.log` (Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; standalone replay only, no repo gate, zero benchmark changes). |

### Baseline registry & barrier spot-check (`GF-480`, `GF-502`, `GF-550`, `GF-556`–`GF-564`, `BA-302`–`BA-307`)

- **`GF-480`** ([`docs/registry/GF.toml`](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/docs/registry/GF.toml#L7045-L7055)): `Paper proof` + `Finite certificate` + published `External input` (Ridout 1957, Adamczewski–Bugeaud 2007, Bugeaud–Evertse 2008). Sixth-band balanced-ternary alternation, two-of-three ternary-1 dichotomy, Zeckendorf tripling descent, and Ostrowski shadowing; single-constant ternary `1` recurrence for $\varphi$ and $\sqrt{2}$ remains `Open`.
- **`GF-502`** ([`NormalityChecker/Phase56ClassicalRecurrence.lean`](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase56ClassicalRecurrence.lean#L212-L239)): `Kernel-verified`. Proves $\min(C_0(N;x), C_2(N;x)) \ge \lfloor C_1(N;2x)/2\rfloor$ and full ternary alphabet recurrence in $x \iff$ recurrence of `1` in both $x$ and $2x$ (specialized to $(\varphi,\sqrt{5})$ and $(\sqrt{2},\sqrt{8})$).
- **`GF-550`, `GF-556`–`GF-564`, `BA-302`–`BA-307`**: Verified consistent with the Phase 65 receipt ([`notes/phase65/verification.md`](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/verification.md)) and Phase 66 `V-baseline.md`: preserve `GF-550`'s restricted $O_{b,s,U}(\log X)$ scope for arbitrary bases prime to $30$, `GF-559`'s split (`Kernel-verified` decimal $418/5$ floor for $n\ge 449$, `Finite certificate` for $2\le n\le 448$), and Paper P's future-only quartic radicand correction $1756683/125000$ (leaving archived papers untouched).
- **Phase 34 external-input ledger** ([`notes/phase34/external-inputs.md`](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase34/external-inputs.md)): Re-checked live against current upstream heads below. Note that `openai/math` `main` advanced from `3344da59` (30 Nov 2026) to `0a7d702b` (12 Dec 2026), while all `017` ($\pi$) files remain byte-identical to initial commit `adc7f124` (6 Oct 2026).

---

## 2. Verified External Source Ledger

All sources below were inspected directly in their primary LaTeX, Lean, YAML, or comparator files on **13 December 2026**.

### 2.1. Unrefereed 2026 preprints & external formalizations (`External input` — **not** established repository inputs)

#### S1. OpenAI (24 September 2026) — *The irrationality exponent of $\pi$ is 2*
- **Pinned upstream:** [`openai/math`](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) `main` = `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 Dec 2026). All `017` files — [`lean/docs/017.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/017.md), [`lean/ComparatorChallenges/PiExponent.lean`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/PiExponent.lean), [`lean/ComparatorChallenges/PiExponent.json`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/PiExponent.json), [`lean/OAI/NumberTheory/PiExponent/Main.lean`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/PiExponent/Main.lean), and [`preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf) — are unchanged since initial commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a` (6 Oct 2026).
- **Exact pinned Lean statement (`OAI.PiExponent.main`):**
  ```lean
  theorem main :
    (∀ ν : ℝ, 2 < ν → ∃ Q : ℤ, 2 ≤ Q ∧
      ∀ p q : ℤ, Q ≤ q →
        (q : ℝ) ^ (-ν) ≤ |Real.pi - (p : ℝ) / (q : ℝ)|) ∧
    sSup {ν : ℝ | 0 < ν ∧
      Set.Infinite {r : ℚ | 2 ≤ r.den ∧
        0 < |Real.pi - (r : ℝ)| ∧
        |Real.pi - (r : ℝ)| < (r.den : ℝ) ^ (-ν)}} = 2
  ```
  The first conjunct gives the ineffective eventual bound for **unreduced** integer fractions $(p,q)$ with $q \ge Q(\nu)$ and non-strict $\le$ (equivalent to strict $<$ by varying $\nu > 2$); the second gives $\mu(\pi)=2$. `Main.lean` also proves `OAI.PiExponent.flint_hills_summable`, which `lean/docs/017.md` and `PiExponent.json` explicitly place outside the pinned comparator target.
- **Dependency & catalogue status:** Toolchain `leanprover/lean4:v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. `PiExponent.json` sets `permitted_axioms: ["propext", "Quot.sound", "Classical.choice"]` and `enable_nanoda: false`. **Catalogue gap verified:** `PiExponent` / `017` is **not listed in `lean/formalization.yaml`** at `0a7d702ba7` (all entries that appear in `formalization.yaml`, such as the 12 Dec `OAI.NumberTheory.Transcendence.CurvePeriods.irrationality_exponent`, carry `review.status: unchecked`). Moreover, **this repository has not rebuilt or `leanchecker`-replayed `OAI.NumberTheory.PiExponent.Main`** (Phase 65 replayed `OAI.NumberTheory.ABC.Polar` only). No effective threshold $Q(\nu)$ and no $c/q^2$ bound are claimed.
- **Evidence label:** `External input` (unrefereed preprint; external Lean artifact not replayed here). Any project deduction using it is `Conditional`.

#### S2. Liu, Jiang, and Zhang — `arXiv:2610.10192v3`
- **Citation & version history:** J. Liu, K. Jiang, and P. Zhang, *Irrationality exponents of logarithms of positive rational numbers*, [arXiv:2610.10192v3](https://arxiv.org/abs/2610.10192v3) (v1 7 Oct 2026; v2 8 Oct 2026; **v3 5 Nov 2026**, 18 pp., latest version as of 13 Dec 2026). Inspected directly from TeX source `log_rational_direct_proof_related_work_first.tex`.
- **Exact statements:**
  - **Theorem 1 (`thm:main`):** For every $r \in \mathbb{Q}_{>0}\setminus\{1\}$ and real $\nu > 2$, there exists $Q(r,\nu) \in \mathbb{Z}_{\ge 1}$ such that $|\log r - p/q| > q^{-\nu}$ for all $p \in \mathbb{Z}$ and all $q \ge Q(r,\nu)$; hence $\mu(\log r) = 2$ (unreduced allowed; ineffective because the centre-dependent Serre-vanishing threshold in Corollary `thm:MI` is not estimated).
  - **Corollary 12 (`cor:log-combinations`):** $\mu(u\xi+v)=2$ for any nonzero $\xi = \sum c_k \log r_k$ ($c_k \in \mathbb{Q}$, $r_k \in \mathbb{Q}_{>0}$) and $u \in \mathbb{Q}^\times$, $v \in \mathbb{Q}$.
  - **Corollary 13 (`cor:rational-powers`):** $\mu(\log \alpha)=2$ whenever $\alpha > 0$, $\alpha \ne 1$, and $\alpha^D \in \mathbb{Q}$ for some $D \in \mathbb{Z}_{\ge 1}$.
- **Dependency & formalization status:** Explicitly builds on OpenAI's $\pi$ manuscript (S1, `\cite{source}`, especially §§2–4 and the parameter choice Lemma 5 requiring $\nu > 2$). While v3's metadata abstract drops v1's "research draft under audit" caveat and the paper body asserts *"The results presented in this paper have been formally verified in Lean"*, **arXiv hosts no ancillary Lean files** and no formalization has been replayed here.
- **Evidence label:** `External input` (unrefereed preprint; unverified formalization claim). Any deduction for $\ln 2$ using it is `Conditional`.

#### S3. Yin-Kai Yu — `arXiv:2612.11441v1`
- **Citation & pinned companion repo:** Y.-K. Yu, *Ridout's theorem for $\pi$*, [arXiv:2612.11441v1](https://arxiv.org/abs/2612.11441v1) (submitted **7 Dec 2026**, 24 pp., latest version v1 as of 13 Dec 2026; also Hexagon `2612.00506v1`). Companion Lean 4 repository [`YinkaiYu/pi-ridout-theorem`](https://github.com/YinkaiYu/pi-ridout-theorem/tree/cd15c3cb954bcfae74d765b29ef142d2dbb22352) at commit `cd15c3cb954bcfae74d765b29ef142d2dbb22352` (8 Dec 2026). Inspected directly from `main.tex`, `lakefile.lean`, `lean-toolchain`, `lake-manifest.json`, and `lean/Main.lean`.
- **Exact statements:**
  - **Theorem 1.1 (`thm:main`):** For any finite sets of primes $P, D$ (possibly overlapping) and $\varepsilon > 0$, there exists $Q(P,D,\varepsilon)\ge 1$ such that $|\pi - p/q| > s_P(|p|)\,s_D(q)\,q^{-(2+\varepsilon)}$ for all $q \ge Q$ and all nonzero $p \in \mathbb{Z}$ (unreduced allowed; ineffective; $s_S(n) = \prod_{\ell\in S}\ell^{v_\ell(n)}$).
  - **Theorem 1.3 (`thm:first-repeat`):** For every integer base $b \ge 2$,
    $$\limsup_{k\to\infty}\frac{p_b(k)}{k} \ge \limsup_{k\to\infty}\frac{r_b^{\mathrm{Yu}}(k)}{k} \ge 2,$$
    where $r_b^{\mathrm{Yu}}(k) = \min\{r \ge 1 : \exists\, 0 \le i < r,\ d[i,i+k) = d[r,r+k)\}$ is the **0-based second-occurrence offset** ($= r_0(k) = r_b^{\mathrm{proj}}(k) - k$). Translated to project/Bugeaud–Kim prefix-length notation, this states $\limsup_{k\to\infty} r_b^{\mathrm{proj}}(k)/k \ge 3$.
  - **Theorem 1.4 (`thm:fifteen`) & Corollary 1.5 (`cor:hamming`):** Any 15 consecutive equal-length blocks near the start take $\ge 3$ distinct values; superlogarithmic Hamming distance from binary $k$-uniform substitution codings.
  - **Theorem 1.6 (`thm:barrier`):** Uncountably many transcendental numbers satisfy all two-sided Ridout inequalities yet have all $T$-invariant probability measures as empirical-measure limit points in every base $b \ge 2$ (every digit has lower frequency $0$ and upper frequency $1$).
- **Dependency & formalization status:** On paper, Yu explicitly takes OpenAI's separated-weight interpolation theorem (`\cite[Theorem~2.1]{openai2026}`, Theorem `thm:interp`) as an input. In Lean, `lakefile.lean` pins `leanprover/lean4:v4.36.0` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, **vendors OpenAI's library via `.submodules \`OAI`**, and exports 37 declarations in `lean/Main.lean` (`pi_prime_parts_expanded`, `PiBlocks.pi_initial_two`, `PiBlocks.pi_complexity_two`, etc.). The TeX acknowledgements disclose AI generation (GPT-6.2 Astra + Gemini) with the author noting partial understanding of technical details. **Important distinction:** Phase 65 `GF-524`/`GF-530` independently rebuilt Yu's *earlier* Hexagon fixed-base $\mu_b(\pi)=1$ leaf (`96ae451c`), **not** `2612.11441v1` / `cd15c3cb`.
- **Evidence label:** `External input` (unrefereed preprint; inherits S1's unrefereed interpolation dependency; `cd15c3cb` not replayed here).

#### S4. Related unrefereed 2026 preprints audited for R3 boundaries
- **Chudnovsky, `arXiv:2611.30820v1`** (23 Nov 2026): Linear forms in logarithms of positive rationals; for $n=1$ ($\mu(\log a)=2$) explicitly imports the 1-logarithm result from Liu–Jiang–Zhang / `arXiv:2610.28079` (`rationalLogarithm_strict_eventualLowerBound`), so it is **not** an independent source for $\mu(\ln 2)=2$. `External input` (unrefereed).
- **Krisman (Hexagon 2026, `MuBLog`) & Yu (`yu2026`, commit `96ae451c`)**: Restricted-denominator bounds $\mu_b(\ln 2)=1$ and $\mu_b(\pi)=1$ for pure powers $q = b^k$ (independently rebuilt on Hail in Phase 65 `GF-524`/`GF-530`, still unrefereed `External input`). **Crucial R3 scope limit:** $\mu_b(x)=1$ alone does **not** bound unrestricted difference denominators $q = b^j - b^i = b^i(b^{j-i}-1)$ when $j - i$ is unbounded (see §4.5 below).

---

### 2.2. Published literature & survey inputs (`External input`)

#### S5. Bugeaud and Kim — `arXiv:1510.00279v3` (published 2019)
- **Citation:** Y. Bugeaud and D. H. Kim, *A new complexity function, repetitions in Sturmian words, and irrationality exponents of Sturmian numbers*, [arXiv:1510.00279v3](https://arxiv.org/abs/1510.00279v3) (v1 1 Oct 2015; **v3 23 Aug 2017**, 38 pp.); published in *Ann. Sc. Norm. Super. Pisa Cl. Sci.* (5) **19** (2019), 931–959, [doi:10.2422/2036-2145.201603_002](https://doi.org/10.2422/2036-2145.201603_002).
- **Verified convention & theorems (`main.tex`):** $r^{\mathrm{BK}}(n,\mathbf{x}) = \min\{m \ge 1 : \exists\, 1 \le i \le m-n,\, x_i^{i+n-1}=x_{m-n+1}^m\} = n + r_0(n) = r_b^{\mathrm{proj}}(n)$ (shortest prefix length containing two possibly overlapping length-$n$ copies); $\operatorname{rep}(\mathbf{x}) = \liminf_{n\to\infty} r^{\mathrm{BK}}(n,\mathbf{x})/n$.
  - **Lemma 2.2 (`ubound`):** $r^{\mathrm{BK}}(n,\mathbf{x}) \le p(n,\mathbf{x}) + n$.
  - **Theorem 2.3 (`thm_periodic`):** Eventually periodic $\iff r^{\mathrm{BK}}(n,\mathbf{x}) \le 2n$ for all large $n$.
  - **Theorem 2.4 (`thm_sturmian`):** Sturmian $\iff r^{\mathrm{BK}}(n,\mathbf{x}) \le 2n+1$ for all $n\ge 1$ with equality infinitely often.
  - **Theorem 4.2 (`minmurep`):** For any non-eventually-periodic $b$-ary expansion $\mathbf{x}$ of $\xi = \sum_{k\ge 1} x_k b^{-k}$,
    $$\mu(\xi) \ge \frac{\operatorname{rep}(\mathbf{x})}{\operatorname{rep}(\mathbf{x}) - 1}.$$
    Equivalently, $\mu(\xi) \le \mu_0 \implies \liminf_{n\to\infty} r_b^{\mathrm{proj}}(n)/n \ge \mu_0/(\mu_0-1)$, and $\mu(\xi)=2 \implies \liminf_{n\to\infty} r_b^{\mathrm{proj}}(n)/n \ge 2$.
- **Scope gap:** Gives $\liminf$ bounds only; contains no natural-density-1 theorem over lengths $n$ for $r_b^{\mathrm{proj}}(n) > 2n + h(n)$ and no finite exception count.

#### S6. Bugeaud and Kim — `arXiv:2510.02059v2` (published 2026)
- **Citation:** Y. Bugeaud and D. H. Kim, *On the $b$-ary expansion of a real number whose irrationality exponent is close to 2*, [arXiv:2510.02059v2](https://arxiv.org/abs/2510.02059v2) (v1 2 Oct 2025; **v2 20 Apr 2026**, 14 pp.); published in *Math. Scand.* **132** (2026), 319–333.
- **Verified convention, theorems & citation repair (`PMB_Math_Scand.tex`):** Same prefix-length $r^{\mathrm{BK}}(n,\mathbf{x}) = r_b^{\mathrm{proj}}(n)$; $\operatorname{Rep}(\mathbf{x}) = \limsup_{n\to\infty} r^{\mathrm{BK}}(n,\mathbf{x})/n$.
  - **Theorem 1.4 (`PisaBis`):** Global factor complexity bounds for $\mu < 2.324\dots$; at $\mu = 2$, $\liminf p(n,\xi,b)/n \ge 8/7$ and $\limsup p(n,\xi,b)/n \ge (1+\sqrt{2})/2$.
  - **Proposition 1.6 (`RrepImpr`):** $\operatorname{Rep}(\mathbf{x}) \ge \frac{\operatorname{rep}+1}{2} + \frac{\sqrt{\operatorname{rep}^2(\operatorname{rep}-1)^2 + 4(\operatorname{rep}-1)}}{2\operatorname{rep}}$. At $\operatorname{rep}=2$, this yields $\operatorname{Rep}(\mathbf{x}) \ge (3+\sqrt{2})/2 \approx 2.2071$ (i.e. $\limsup r_0(n)/n \ge (1+\sqrt{2})/2$).
  - **Reference check.** In the [compiled v2 PDF](https://arxiv.org/pdf/2510.02059v2#page=5), Notation 2.4 precedes Lemma 2.5, the period-to-repeat implication. The draft suggestion to renumber it from the TeX source was incorrect.

#### S7. Bugeaud, Kaneko, and Kim — `arXiv:2510.17177v3` (published online Nov 2026)
- **Citation:** Y. Bugeaud, H. Kaneko, and D. H. Kim, *On the irrationality exponent of real numbers with low complexity expansion*, [arXiv:2510.17177v3](https://arxiv.org/abs/2510.17177v3) (v3 20 Mar 2026); *Monatsh. Math.*, online 24 Nov 2026, [doi:10.1007/s00605-026-02243-w](https://doi.org/10.1007/s00605-026-02243-w).
- **Verified notation shift & theorem (`ArXiv3.tex`):** Unlike S5–S6, this paper defines $r^{\mathrm{BKK}}(n,\mathbf{x}) = \min\{m \ge 1 : \exists\, 0 \le i < m,\, x_{m+1}\cdots x_{m+n} = x_{i+1}\cdots x_{i+n}\} = r_0(n) = r_b^{\mathrm{proj}}(n) - n$. **Theorem 1.3 (`thm1`)** gives $\limsup p(n,\xi,b)/n \ge 4/3$ at $\mu=2$ (nontrivial for $\mu < 11/5$). No density-1 result over lengths $n$.

#### S8. Nicholson and Rampersad — `arXiv:1507.08206v3`
- **Citation:** J. Nicholson and N. Rampersad, *Initial non-repetitive complexity of infinite words*, [arXiv:1507.08206v3](https://arxiv.org/abs/1507.08206v3) (v1 29 Jul 2015; **v3 14 Jan 2016**, 21 pp.).
- **Verified convention & key counterexample (`Non-Repetitive_Complexity.tex`):** Credits Moothathu (2012) and studies $\operatorname{nsc}_{\mathbf{w}}(n)$ = number of distinct length-$n$ factors appearing before the first repetition $= r_0(n) = r_b^{\mathrm{proj}}(n) - n$. Proves ultimate-periodicity criteria ($\limsup \operatorname{nsc}(n)/n < 1/(1+\varphi^2)$), exact formulas for Thue–Morse, Fibonacci, and Tribonacci, and constructs an explicit word with **maximal** factor complexity $p(n)=q^n$ yet $\operatorname{nsc}(n) \le 4n$ for all $n\ge 1$ (confirming that superlinear or even exponential $p(n)$ does **not** force large $r_0(n)$).

#### S9. Classical published Diophantine & exponential-sum inputs
- **Roth (1955):** K. F. Roth, *Rational approximations to algebraic numbers*, *Mathematika* **2** (1955), 1–20, [doi:10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644). Gives $\mu(\alpha)=2$ for every irrational algebraic $\alpha$ (ineffective; not in Mathlib `fc4f59e5` or `NormalityChecker`).
- **Ridout (1957):** D. Ridout, *Rational approximations to algebraic numbers*, *Mathematika* **4** (1957), 125–131. Two-sided finite-prime strengthening of Roth for algebraic irrationals (ineffective).
- **Adamczewski and Bugeaud (2007):** *On the complexity of algebraic numbers I. Expansions in integer bases*, *Ann. of Math.* **165** (2007), 547–565. Gives $\lim_{n\to\infty} p_b(n;\alpha)/n = \infty$ for every irrational algebraic $\alpha$ (does not imply density-1 of $r_b^{\mathrm{proj}}(n)>2n+h(n)$).
- **Marcovecchio (2009):** R. Marcovecchio, *The Rhin–Viola method for $\log 2$*, *Acta Arith.* **139** (2009), 147–184. Gives $\mu(\ln 2) \le 3.57455391$.
- **Zeilberger and Zudilin (2020):** D. Zeilberger and W. Zudilin, *The irrationality measure of $\pi$ is at most $7.103205334137\dots$*, *Moscow J. Comb. Number Theory* **9** (2020), 407–419 ([arXiv:1912.06345v2](https://arxiv.org/abs/1912.06345v2)). Exact value $< 7.103205334138$.
- **Shparlinski — `arXiv:1103.2879v4`** (for Team T2 Candidate B): I. E. Shparlinski, *Modular Hyperbolas*, [arXiv:1103.2879v4](https://arxiv.org/abs/1103.2879v4) (revised 3 Jun 2012). Verified directly from `main.tex`: **Theorem 13 (`thm:UD Gen`)** prints the following claim, which fails for arbitrary translates as shown in [T2 ?3](../T2/proof.md). It states $\sum_{(x,y)\in\mathcal{H}_{a,m},\, x\in\mathcal{X},\, y\in\mathcal{Y}_x} 1 = \frac{\varphi(m)}{m^2}XY + O(m^{1/2+o(1)})$ for $\gcd(a,m)=1$ and intervals $\mathcal{X}=\{U+1,\ldots,U+X\}$, $\mathcal{Y}_x=\{V_x+1,\ldots,V_x+Y\}$ with $1\le X,Y<m$; **equation (10) (`eq:Standard`)** is the fixed-rectangle specialization $V_x = V$, $\#\mathcal{H}_{a,m}(\mathcal{X},\mathcal{Y}) = \frac{\varphi(m)}{m^2}XY + O(m^{1/2+o(1)})$. Nontriviality requires $XY \gg m^{3/2+o(1)}$ (Shparlinski notes $XY < m^\alpha$ for $\alpha < 3/2$ is out of reach).

---

## 3. Translation Dictionary & Novelty Comparison vs. Bugeaud–Kim and Yu

For fractional digits indexed from $1$ ($d_1 d_2 \dots$, equivalently $0$-based $w_0 w_1 \dots$), let $L(i,j)$ be the common prefix length starting at $0$-based offsets $0 \le i < j$.

| Source | Function symbol | Exact definition | Translation to project $r_b(n)$ |
|---|---|---|---|
| **Project / Phase 66–67** (`Limit.lean`, `Euler.md`) | $r_0(n)$ and $r_b(n)$ | $r_0(n) = \min\{j\ge 1 : \exists\,0\le i<j,\, L(i,j)\ge n\}$; $r_b(n) = n + r_0(n)$ | $r_b(n) = n + r_0(n)$ (prefix length) |
| **Bugeaud–Kim** (`1510.00279v3`, `2510.02059v2`) | $r(n,\mathbf{x})$ | Shortest prefix length containing two (possibly overlapping) length-$n$ copies | $r^{\mathrm{BK}}(n,\mathbf{x}) = r_b(n) = n + r_0(n)$ |
| **Nicholson–Rampersad** (`1507.08206v3`) | $\operatorname{nsc}_{\mathbf{w}}(n)$ | Distinct length-$n$ factors before first repetition | $\operatorname{nsc}_{\mathbf{w}}(n) = r_0(n) = r_b(n) - n$ |
| **Bugeaud–Kaneko–Kim** (`2510.17177v3`) | $r(n,\mathbf{x})$ | Least $m\ge 1$ with $x_{m+1}\dots x_{m+n} = x_{i+1}\dots x_{i+n}$ ($0\le i<m$) | $r^{\mathrm{BKK}}(n,\mathbf{x}) = r_0(n) = r_b(n) - n$ |
| **Yu** (`2612.11441v1`) | $r_b(k)$ | Least $r\ge 1$ with $d[r,r+k) = d[i,i+k)$ ($0\le i<r$) | $r_b^{\mathrm{Yu}}(k) = r_0(k) = r_b(k) - k$ |

### Quantifier & novelty separation

1. **Vs. Bugeaud–Kim (`1510.00279v3`, `2510.02059v2`) and Bugeaud–Kaneko–Kim (`2510.17177v3`):**
   - From $\mu(\xi)=2$, Bugeaud–Kim `1510.00279v3` Theorem 4.2 gives $\liminf r_b(n)/n \ge 2$, `2510.02059v2` Proposition 1.6 gives $\limsup r_b(n)/n \ge (3+\sqrt{2})/2 \approx 2.2071$ (and $\liminf p_b(n)/n \ge 8/7$), and `2510.17177v3` Theorem 1.3 gives $\limsup p_b(n)/n \ge 4/3$.
   - **Genuine addition of Phase 66–67 R1 + R3:** None of those papers proves that **natural density $1$ of lengths $n$** satisfy $r_b(n) > 2n + h(n)$ for every prescribed $h(n) = o(n)$ (equivalently $r_0(n) > n + h(n)$), nor do they give the finite exception bounds $E_b(X,0) = O_b(\log^2(2X))$ for $e$ and $E_b(X,0) = O_{\alpha,b}(\log(2X))$ for quadratic irrationals. Conversely, R1 + R3 does **not** improve Bugeaud–Kim's or BKK's global factor-complexity coefficients $8/7$ or $4/3$.
2. **Vs. Yu (`2612.11441v1` Theorem 1.3):**
   - In project prefix-length notation, Yu's Theorem 1.3 states $\limsup_{k\to\infty} r_b(k;\pi)/k \ge 3$ (conditional on Yu's unrefereed Ridout theorem for $\pi$, which uses OpenAI's unrefereed interpolation theorem).
   - **Strict incomparability of quantifiers:**
     - **Yu $\not\Rightarrow$ R1+R3:** A $\limsup \ge 3$ holds along a subsequence of lengths and does not prevent $r_b(n) \le 2n$ on a positive upper density of lengths (for example, words alternating long de Bruijn prefixes with huge zero runs achieve $\limsup r_b(n)/n = \infty$ while failing $r_b(n) > 2n$ on positive upper density).
     - **R1+R3 $\not\Rightarrow$ Yu:** The Kempner–Shallit number $\xi = \sum_{m\ge 1} 2^{-2^m}$ has bounded partial quotients, hence $\mu(\xi)=2$ (in fact $L(i,j) \le j + O(1)$), so R1 + R3 applies to $\xi$ and gives density-1 of $r_2(n;\xi) > 2n + h(n)$ for every $h=o(n)$ (with $O(\log(2X))$ exceptions at $h=0$). Yet $\limsup_{k\to\infty} r_2(k;\xi)/k = 5/2 < 3$ (Bugeaud–Kim `1510.00279v3`, verified in Yu §4), so $\mu=2$ and density-1 above $2n+o(n)$ cannot force $\limsup \ge 3$.
     - **Dependency difference:** Yu's proof of the repeat bound uses the denominator side of Ridout (which is published for irrational algebraic numbers via Ridout 1957, and unrefereed for $\pi$ via S3+S1). For $e$, $\sqrt{2}$, and $\varphi$, Phase 66–67 R1+R3 uses **zero external inputs**; for degree-$\ge 3$ algebraic irrationals it needs only Roth (1955), not Ridout.
3. **Historical priority caveat (Brief §7 V.1):** Direct text verification establishes non-overlap with S1–S9 above; absolute historical priority across the full combinatorics-on-words literature (e.g., MathSciNet / zbMATH beyond these sources) remains `Open` pending human literature review.

---

## 4. R3 Transfer Analysis: Five Constants & All Irrational Algebraic Numbers

### 4.1. Match-to-approximation inequality (`Kernel-verified` in Phase 65)

**Lemma R3.1.** *Let $x \in \mathbb{R}$, let $b \ge 2$ be an integer, and let $0 \le i < j$ and $L \ge 0$ be integers. If the length-$L$ base-$b$ fractional blocks starting at $0$-based offsets $i$ and $j$ agree, then with $q = b^j - b^i \in \mathbb{Z}_{\ge 1}$ we have*
$$\|(b^j - b^i)x\| < b^{-L}, \qquad \text{with } \frac{1}{2}b^j \le b^{j-1} \le q < b^j.$$

*Proof.* Write $W = \lfloor b^L \{b^i x\}\rfloor = \lfloor b^L \{b^j x\}\rfloor$. Both $b^L\{b^i x\}$ and $b^L\{b^j x\}$ lie in $[W, W+1)$, so $|b^L(\{b^j x\} - \{b^i x\})| < 1$. Setting $p = \lfloor b^j x\rfloor - \lfloor b^i x\rfloor \in \mathbb{Z}$ gives $qx - p = \{b^j x\} - \{b^i x\}$, hence $\|qx\| \le |qx - p| < b^{-L}$. Since $i \le j - 1$ and $b \ge 2$, $q = b^j - b^i \ge b^j - b^{j-1} = (1 - b^{-1})b^j \ge \frac{1}{2}b^j \ge b^{j-1}$ and $q < b^j$. $\square$

*Formal status:* Already **Kernel-verified** for all $x \in \mathbb{R}$ as `NormalityChecker.Phase65EulerVariableLags.wordAt_dist` ([lines 479–501](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65EulerVariableLags.lean#L479-L501)). Note that no irrationality assumption is needed for Lemma R3.1; irrationality ensures $L(i,j) < \infty$ for all $i < j$.

### 4.2. General transfer from eventual rational approximation exponent $\mu_0 \ge 2$ (`Paper proof`)

**Proposition R3.2.** *Let $x \in \mathbb{R}\setminus\mathbb{Q}$ and $\mu_0 \ge 2$. Assume that for every $\varepsilon > 0$ there exists $Q(\varepsilon) \ge 2$ such that $|x - p/q| \ge q^{-(\mu_0+\varepsilon)}$ for all $p \in \mathbb{Z}$ and all $q \ge Q(\varepsilon)$ (equivalently $\mu(x) \le \mu_0$). Fix any integer base $b \ge 2$. Then:*
1. *(Pointwise match ceiling)* For every $\varepsilon > 0$, setting $J_0(b,\varepsilon) = 1 + \lceil \log_b Q(\varepsilon)\rceil$, every pair $0 \le i < j$ with $j \ge J_0(b,\varepsilon)$ satisfies the strict bound
   $$L(i,j) < (\mu_0 - 1 + \varepsilon)\,j.$$
2. *(Lower repetition exponent)* $\displaystyle\liminf_{n\to\infty}\frac{r_b(n;x)}{n} \ge 1 + \frac{1}{\mu_0 - 1} = \frac{\mu_0}{\mu_0 - 1}$.
3. *(Density-one transfer at $\mu_0 = 2$)* If $\mu_0 = 2$, then the uniform excess $H_x(Y) := 1 + \max_{0\le i<j\le Y}(L(i,j)-j)_+$ satisfies $H_x(Y) = o(Y)$ as $Y \to \infty$, and $\liminf_{n\to\infty} r_b(n;x)/n \ge 2$. Consequently, by the general word theorem **R1** (Phase 67 R1 / `Euler.md` §4), for every prescribed $h : \mathbb{N} \to \mathbb{N}$ with $h(n)/n \to 0$,
   $$\lim_{X\to\infty}\frac{\#\{1\le n\le X : r_b(n;x) > 2n + h(n)\}}{X} = 1.$$

*Proof.*
(1) For $j \ge J_0(b,\varepsilon)$ we have $q = b^j - b^i \ge b^{j-1} \ge Q(\varepsilon)$, so $\|qx\| = q|x - p/q| \ge q^{1-\mu_0-\varepsilon}$. Since $0 < q < b^j$ and $1 - \mu_0 - \varepsilon < 0$, we get $q^{1-\mu_0-\varepsilon} > (b^j)^{1-\mu_0-\varepsilon} = b^{-(\mu_0-1+\varepsilon)j}$. By Lemma R3.1, $b^{-L(i,j)} > \|qx\| > b^{-(\mu_0-1+\varepsilon)j}$, whence $L(i,j) < (\mu_0-1+\varepsilon)j$.
(2) Because $x \notin \mathbb{Q}$, $M_0 := \max_{0\le i<j<J_0} L(i,j) < \infty$. For any $n > M_0$, the minimizing second offset $j = r_0(n)$ satisfies $L(i,j)\ge n > M_0$, forcing $j \ge J_0(b,\varepsilon)$. Hence $n \le L(i,j) < (\mu_0-1+\varepsilon)j$, so $r_b(n) = n + j > (1 + (\mu_0-1+\varepsilon)^{-1})n$. Letting $\varepsilon \downarrow 0$ yields (2).
(3) At $\mu_0 = 2$, given $\varepsilon > 0$, apply (1) with $\varepsilon/2$: for $j < J_0(b,\varepsilon/2)$ we have $(L(i,j)-j)_+ \le M_0$, and for $J_0 \le j \le Y$ we have $(L(i,j)-j)_+ < (\varepsilon/2)j \le (\varepsilon/2)Y$. Thus $H_x(Y) \le 1 + \max(M_0, (\varepsilon/2)Y) < \varepsilon Y$ for all $Y > 2(1+M_0)/\varepsilon$, giving $H_x(Y) = o(Y)$. Feeding $H_x(Y)=o(Y)$ into R1 gives density $1$ of $r_b(n;x) > 2n + h(n)$. $\square$

### 4.3. Self-contained constant match ceiling for every real quadratic irrational (`Paper proof`, zero external inputs)

**Proposition R3.3.** *Let $\alpha \in \mathbb{R}\setminus\mathbb{Q}$ be a quadratic irrational with minimal polynomial $AX^2 + BX + C \in \mathbb{Z}[X]$ ($A > 0$, discriminant $\Delta = B^2 - 4AC > 0$, conjugate $\alpha'$). Then:*
1. *For every integer $q \ge 1$,*
   $$q\|q\alpha\| \ge \frac{1}{\sqrt{\Delta} + A/2}.$$
2. *In every integer base $b \ge 2$, setting $H_0(\alpha,b) := 1 + \max\bigl(0,\, \lfloor \log_b(\sqrt{\Delta} + A/2)\rfloor\bigr)$ when $\sqrt{\Delta} + A/2 \ge 1$ (always true since $\Delta \ge 5$), every pair $0 \le i < j$ satisfies the constant strict ceiling*
   $$L(i,j) < j + H_0(\alpha,b), \qquad\text{and hence}\qquad r_b(n;\alpha) \ge 2n - \bigl(H_0(\alpha,b) - 1\bigr)\quad (\forall\, n \ge 1).$$
   *Specifically:*
   - *For $\varphi = (1+\sqrt{5})/2$ ($A=1, \Delta=5, \sqrt{5}+1/2 \approx 2.7361 < 3$): $H_0(\varphi, 2) = 2$ ($L \le j+1$, $r_2(n) \ge 2n - 1$), and **$H_0(\varphi, b) = 1$ for every $b \ge 3$** ($L \le j$, so **$r_b(n;\varphi) \ge 2n$ for every $n \ge 1$** — sharp at $n=2$ in base $3$, where $r_3(2;\varphi)=4$).*
   - *For $\sqrt{2}$ ($A=1, \Delta=8, 2\sqrt{2}+1/2 \approx 3.3285 < 4$): $H_0(\sqrt{2}, b) = 2$ for $b \in \{2,3\}$ ($L \le j+1$, $r_b(n) \ge 2n - 1$), and **$H_0(\sqrt{2}, b) = 1$ for every $b \ge 4$** ($L \le j$, so **$r_b(n;\sqrt{2}) \ge 2n$ for every $n \ge 1$** — sharp at $n=2$ in base $4$, where $r_4(2;\sqrt{2})=4$).*
3. *Plugging the constant $H = H_0(\alpha,b)$ into the Phase 66 single-interval collapse lemma (`AllBases.lean` / `Euler.md` §§3–4) yields, for all $X \ge 1$ and $K \ge 0$,*
   $$E_b(X, K; \alpha) \le 320\bigl(1 + \lfloor\log_2(X+K)\rfloor\bigr)\bigl(K + H_0(\alpha,b)\bigr) = O_{\alpha,b}\bigl((K+1)\log(2(X+K))\bigr)$$
   *(in particular **$O_{\alpha,b}(\log(2X))$ exceptions at $K = 0$**, saving a full $\log X$ factor over Euler's $O_b(\log^2(2X))$), and natural density $1$ of $r_b(n;\alpha) > 2n + h(n)$ for every $h(n) = o(n)$.*

*Proof.* For $q \ge 1$ and $p$ a nearest integer to $q\alpha$, $|p - q\alpha| = \|q\alpha\| \le 1/2$, and $Ap^2 + Bpq + Cq^2 = A(p-q\alpha)(p-q\alpha')$ is a nonzero integer. Thus
$$1 \le A\|q\alpha\|\cdot |p - q\alpha'| \le A\|q\alpha\|\bigl(q|\alpha-\alpha'| + 1/2\bigr) = \|q\alpha\|\bigl(q\sqrt{\Delta} + A/2\bigr) \le q\|q\alpha\|\bigl(\sqrt{\Delta} + A/2\bigr),$$
giving (1). By Lemma R3.1 and $q = b^j - b^i < b^j$, $b^{L(i,j)} < \|q\alpha\|^{-1} \le (\sqrt{\Delta}+A/2)q < (\sqrt{\Delta}+A/2)b^j \le b^{j + H_0(\alpha,b)}$, proving $L(i,j) < j + H_0(\alpha,b)$ and hence $r_0(n) \ge n - (H_0 - 1)$, $r_b(n) \ge 2n - (H_0 - 1)$. Part (3) follows immediately from `Euler.md` §§3–4 with constant ceiling $H = H_0(\alpha,b)$. $\square$

### 4.4. Single clean result for every irrational algebraic number

**Theorem R3.4 (All irrational algebraic numbers).** *Let $\alpha \in \mathbb{R}\setminus\mathbb{Q}$ be algebraic, let $b \ge 2$ be an integer, and let $h : \mathbb{N} \to \mathbb{N}$ satisfy $h(n)/n \to 0$. Then*
$$\lim_{X\to\infty}\frac{\#\{1\le n\le X : r_b(n;\alpha) > 2n + h(n)\}}{X} = 1.$$
- **Degree $d = 2$ (quadratic irrationals, including $\sqrt{2}$ and $\varphi$):** Self-contained `Paper proof` (zero external inputs) via Proposition R3.3 + R1, with the stronger finite count $E_b(X,0;\alpha) = O_{\alpha,b}(\log(2X))$ and pointwise lower bound $r_b(n;\alpha) \ge 2n - (H_0 - 1)$.
- **Degree $d \ge 3$ (higher-degree algebraic irrationals):** `Paper proof` with **Roth's theorem (1955)** as published `External input` (which supplies $\mu(\alpha) = 2$, feeding Proposition R3.2(3) + R1). Because Roth's theorem is ineffective and yields no $O(\log q)$ or $O(1)$ ceiling on $(q\|q\alpha\|)^{-1}$, it gives natural density $1$ for every $h = o(n)$ and $\liminf r_b(n;\alpha)/n \ge 2$, but **not** an $O(\log X)$ or $O(\log^2 X)$ finite exception count at $K = 0$.
- **Lean specialization note:** Any conditional Lean theorem of the form `IrrationalityExponentTwo x → ∀ b ≥ 2, ∀ h = o(n), DensityOne (r_b n > 2n + h n)` can be formalized end-to-end as a parameterized `Prop`-hypothesis theorem (never encoding Roth, OpenAI `017`, or Liu–Jiang–Zhang as axioms), matching the `Phase65JointDigits` discipline.

### 4.5. Why restricted-denominator bounds $\mu_b(x) = 1$ do NOT suffice for R3

A tempting shortcut for $\ln 2$ and $\pi$ is to invoke Krisman (2026, $\mu_b(\ln 2)=1$) or Yu's earlier Hexagon preprint (`yu2026`, $\mu_b(\pi)=1$). **That transfer fails without full $\mu(x) = 2$ (or an explicit two-term denominator bound):** Lemma R3.1 produces the denominator $q = b^j - b^i = b^i(b^{j-i} - 1)$. The factor $b^{j-i} - 1$ is coprime to $b$ and can be as large as $b^j - 1$ (e.g., at $i = 0$). A pure power-of-$b$ bound $\|b^j x\| \ge b^{-(1+\varepsilon)j}$ controls only $q = b^j$ (runs and fixed-period repeats where $b^{j-i}-1 = O(1)$), **not** unrestricted pairs $(i,j)$ with growing lag $j - i$. Thus R3 for $\ln 2$ and $\pi$ genuinely requires full $\mu(\ln 2) = 2$ (S2) and $\mu(\pi) = 2$ (S1 or S3 with $P=D=\varnothing$).

### 4.6. Master Five-Constant & All-Algebraics Transfer Summary

| Constant / class | Unconditional / published result (every base $b \ge 2$) | Unconditional evidence & dependency | Conditional 2026 result (unrefereed external inputs) | Conditional evidence & dependency |
|---|---|---|---|---|
| **$e$** (`BC-16`) | Density $1$ of $r_b(n) > 2n + h(n)$ ($\forall h=o(n)$); $E_b(X,0) = O_b(\log^2(2X))$; $\liminf r_b(n)/n \ge 2$ | **`Kernel-verified`** (standalone Phase 66 `Limit.lean`, `AllBases.lean`, zero external inputs; Padé ceiling $H = O(\log Y)$) | — (already unconditional) | — |
| **$\sqrt{2}$** (`BC-01`) | Density $1$ of $r_b(n) > 2n + h(n)$; $E_b(X,0) = O_b(\log(2X))$; $r_b(n) \ge 2n-1$ ($b\in\{2,3\}$) and **$r_b(n) \ge 2n$** ($b \ge 4$) | **`Paper proof`** (self-contained, zero external inputs, Prop. R3.3 + R1; ready for Lean specialization of R1) | — (already unconditional; Ridout 1957 published also gives $\limsup r_b(n)/n \ge 3$) | Published `External input` (Ridout 1957) only for $\limsup \ge 3$ |
| **$\varphi$** (`BC-04`) | Density $1$ of $r_b(n) > 2n + h(n)$; $E_b(X,0) = O_b(\log(2X))$; $r_2(n) \ge 2n-1$ and **$r_b(n) \ge 2n$** ($b \ge 3$) | **`Paper proof`** (self-contained, zero external inputs, Prop. R3.3 + R1; ready for Lean specialization of R1) | — (already unconditional; Ridout 1957 published also gives $\limsup r_b(n)/n \ge 3$) | Published `External input` (Ridout 1957) only for $\limsup \ge 3$ |
| **All quadratic irrationals** | Density $1$ of $r_b(n) > 2n + h(n)$; $E_b(X,0) = O_{\alpha,b}(\log(2X))$; $r_b(n) \ge 2n - (H_0-1)$ | **`Paper proof`** (self-contained, zero external inputs, Prop. R3.3 + R1) | — | — |
| **All irrational algebraics ($d \ge 3$)** | Density $1$ of $r_b(n) > 2n + h(n)$; $\liminf r_b(n)/n \ge 2$ (no $O(\log X)$ / $O(\log^2 X)$ count from Roth alone) | **`Paper proof`** + published **`External input`** (Roth 1955; conditional Lean specialization via `Prop` hypothesis) | — (Ridout 1957 published also gives $\limsup r_b(n)/n \ge 3$) | Published `External input` (Roth 1955 / Ridout 1957) |
| **$\ln 2$** (`BC-09`) | $\liminf_{n\to\infty} r_b(n)/n \ge 1 + \frac{1}{2.57455391} > 1.3884$ (R1 density-1 threshold $2$ **not** reached unconditionally) | **`Paper proof`** + published **`External input`** (Marcovecchio 2009: $\mu(\ln 2) \le 3.57455391$; note `CC-05` is `Kernel-verified` only for binary transitions at ratio $34$, not an unrestricted $\mu$-bound) | Density $1$ of $r_b(n) > 2n + h(n)$ ($\forall h=o(n)$); $\liminf r_b(n)/n \ge 2$ (no $O(\log^2 X)$ count) | **`Conditional`** on unrefereed **`External input`** S2 (Liu–Jiang–Zhang `2610.10192v3` Thm 1, building on S1; no arXiv Lean files). Krisman `MuBLog` alone does **not** suffice. |
| **$\pi$** (`BC-08`) | $\liminf_{n\to\infty} r_b(n)/n \ge 1 + \frac{1}{6.103205334138} > 1.1638$ (R1 density-1 threshold $2$ **not** reached unconditionally) | **`Paper proof`** + published **`External input`** (Zeilberger–Zudilin 2020: $\mu(\pi) < 7.103205334138$) | (a) Density $1$ of $r_b(n) > 2n + h(n)$ ($\forall h=o(n)$), $\liminf r_b(n)/n \ge 2$; (b) orthogonally, $\limsup r_b(n)/n \ge 3$ | (a) **`Conditional`** on unrefereed **`External input`** S1 (OpenAI `017`, `OAI.PiExponent.main`, not replayed here); (b) **`Conditional`** on unrefereed **`External input`** S3 (Yu `2612.11441v1` Thm 1.3, depending on S1). Earlier `yu2026` alone does **not** suffice. |

**Distribution & benchmark boundary:** None of the results in §4 establishes normality, positive lower digit frequency, strict upper discrepancy $D_b^+ < 1$, or infinite recurrence of a specified digit in any base $b \ge 3$ for any of the five constants (as demonstrated by the Kempner–Shallit witness $\sum 2^{-2^m}$ and Yu's Theorem 1.6). Benchmark diff across `BC-01`–`BC-50`, `BF-01`–`BF-27`, and `OB-*` is **zero**.
