# Candidate Paper XIV Extension Note — Incorporating `GF-52`, `GF-57`, `GF-64` & Phase 27 Lambert Disjunctivity

> **Separation policy:** Candidate Paper XIV v1.1 ([`paper.tex`](paper.tex), [`references.bib`](references.bib), [`VERIFICATION.md`](VERIFICATION.md)) is preserved **untouched** as the pinned v1.1 candidate draft (Phase 26 Track H2/H3 reproducible build). This standalone note specifies the exact mathematical, Lean 4, and evidence-label upgrades prepared in Phase 27 for a prospective **Paper XIV v1.2 / v2.0** revision (subject to owner release authorization and independent human peer review). **Cross-model review is not independent human peer review.**

---

## 1. What Paper XIV v1.1 Already Covers (Untouched Baseline)

Paper XIV v1.1 establishes:
- **Theorem A (`GF-36`, Kernel-verified in `NormalityChecker/DigitMassTransfer.lean`):** Kummer identity, exact prefix decomposition, $\limsup f_1(N; E(2^k)) \le \frac{29}{20k}$, $D^-(E(2^k); 2) \ge \frac{1}{2} - \frac{29}{20k}$, and simple nonnormality of $E(2^k)$ in every base $2^j$ ($j \ge 1$) for every $k \ge 3$.
- **Theorem B (`GF-44`, Kernel-verified in `NormalityChecker/NafGeometricTransfer.lean`):** Non-adjacent form (NAF) existence, minimality, tail bound, orbit covering, $W_+^{\mathrm{maj}} \le \frac{93694}{100000}$, and for every $k \ge 3$ (including $E_+(8)$), $D_N(E_+(2^k); b) \ge \frac{21}{500}$ ($b \in \{2, 4\}$), non-$4$-normality in base $2$, and non-$2$-normality in base $4$.
- **Theorems C–F (Paper proofs + Finite certificates):** Sharp constant $C_{\mathrm{true}} \in [1.339103, 1.339116]$, Senge–Straus non-dyadic barrier, signed transition-count transfer, four-state transducer, and threshold criteria for $E(4)$ and $E^*(4)$.

Paper XIV v1.1 does **not** prove disjunctivity, base-$2^s$ disjunctivity, disjunctive nonnormality, or $D^+(E_+(2^k); 2) < 1$ for any $k$.

---

## 2. Kernel-Verified Extension Ready for Paper XIV v1.2 (`GF-57` & `GF-58`)

### 2.1 New Main Theorem G — Kernel-Verified Base-$2$ and Base-$2^s$ Disjunctivity (`NormalityChecker/LambertDisjunctivity.lean`, `GF-57`)

**Evidence:** **Kernel-verified** (`2,780` lines, `126` theorems, `0` `sorry`, `0` warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only, independently replayed via `leanchecker` on `hail`).

1. **Unconditional base-$2$ and base-$2^s$ disjunctivity for every $k \ge 1$ and $s \ge 1$:**
   For every integer $k \ge 1$, every integer $s \ge 1$, and every $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$, $F$ is unconditionally disjunctive in base $2$ and in base $2^s$:
   - `erdosBorweinPow_disjunctive_base2`, `erdosBorweinOddPow_disjunctive_base2`, `erdosBorweinPlusPow_disjunctive_base2`;
   - `bc37_erdosBorwein_disjunctive`, `bc38_erdosBorweinOdd_disjunctive`, `bc39_erdosBorweinPlus_disjunctive`;
   - `disjunctive_two_pow_iff` (binary disjunctivity $\iff$ base-$2^s$ disjunctivity for any real $x$), `wordCount_spacer_le` ($\operatorname{Occ}_2(w^*, sN) \le s \operatorname{Occ}_{2^s}(u, N + sL + 1)$);
   - `erdosBorweinPow_disjunctive_two_pow`, `erdosBorweinOddPow_disjunctive_two_pow`, `erdosBorweinPlusPow_disjunctive_two_pow`.
2. **Kernel-verified quantitative lower bounds:**
   For every finite word $w$, `erdosBorweinPow_wordCount_ge_exp`, `erdosBorweinOddPow_wordCount_ge_exp`, `erdosBorweinPlusPow_wordCount_ge_exp` (and their `*_wordCount_two_pow_ge` base-$2^s$ forms) prove $\operatorname{Occ}(w, N) \ge N \exp(-C (\log\log N)^4)$ using Bertrand's postulate alone (Mertens-free Markov divisor bound + CRT planting + Odd-Target Guard-Bit Lemma).
3. **Kernel-verified disjunctive nonnormality ($k \ge 3$):**
   Combining `LambertDisjunctivity.lean` with `DigitMassTransfer.lean` and `NafGeometricTransfer.lean`:
   - `erdosBorweinPow_disjunctive_nonnormal`: for every $k \ge 3$ and $s \ge 1$, $E(2^k)$ is simultaneously disjunctive and nonnormal (in fact not simply normal) in base $2^s$.
   - `erdosBorweinPlusPow_disjunctive_nonnormal_two` and `_four`: for every $k \ge 3$, $E_+(2^k)$ is simultaneously disjunctive and nonnormal in bases $2$ and $4$.
4. **Historical attribution:** Captain Sude (8 September 2026, release `erdos-borwein-disjunctivity-elementary`, commit `d51e93e`) retains priority for Lean-verified base-$2$ disjunctivity of $E(2)$ (`BC-37`). Our module provides an independent self-contained formalization covering all three families $E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)$ across all $k \ge 1$ and all bases $2^s$ ($s \ge 1$).

### 2.2 New Kernel-Verified Carry-Coupled Floor (`NormalityChecker/ExpansionArchitecture.lean`, `GF-58`)

**Evidence:** **Kernel-verified** (Priority #4 declarations in `ExpansionArchitecture.lean`; base-256 application to $E_+(8)$ stays **Lean-supported paper proof** until the $W_+$ Euler-product enclosure is formalized).

- `nine_mul_blockWeightSum`: $9 \sum_{x \in \mathrm{Fin}(2^L)} h_L(x) = 3 L \cdot 2^L - 2^{L+1} + 2(-1)^L$ for all $L \ge 1$ (`blockWeightSum_eight = 626`);
- `blockWeight_average`: closed floor $m_1^{(2^L)} = \frac{1}{3} - \frac{2 + (-1/2)^{L-1}}{9L}$;
- `not_orderNormal_of_light`: base-$2^L$ simple-nonnormality criterion from signed-weight density strictly below $m_1^{(2^L)}$.

---

## 3. Paper-Proof Extensions Available for Paper XIV v1.2 / v2.0

If the author elects to incorporate the Phase 26–27 analytic Lambert advances into Paper XIV (or split them into a follow-up paper per [`notes/phase27/publication-ledger.md`](../../notes/phase27/publication-ledger.md)), the verified paper-proof extensions are:

1. **Sharper global and moving-window disjunctivity (`GF-52`, `GF-64`, Phase 27 Track E):**
   - `GF-52` (Paper proof, Audit 1 validated): $\ge N \exp(-\frac{37}{k} (\log\log N)^3)$ via Chebyshev + Mertens.
   - `GF-64` Theorem G3.1A (Paper proof, Track G accepted): prime-packed $L^2 \log L$ form ($C' = 12 > 2(1 + 1/\ln 2)^2$) across global prefixes, **every** moving window $H \ge N^{1/2}\exp(\frac{12}{k} L_N^2 \log L_N)$ (zero external inputs), **every** moving window $H \ge N^a$ ($a > 1/3$, unconditionally beating GRH $a = 1/2$ via elementary $X^{1/3}$ squarefree split + Shiu 1980), and **almost all** sub-polynomial windows $H \ge \exp(\frac{12}{k} L_X^2 \log L_X)$ (zero external inputs).
   - `GF-65` (Phase 27 Track E, accepted): optimal single-source CRT exponent $\frac{1+\varepsilon}{k}(\log\log N)^2 \log\log\log N$ (zero external inputs) and unconditional positive lower word densities at $k \ge k_0(w)$ (with `001`/`100` already at $E_{\mathrm{odd}}(8), E^*(8), E(16)$).
2. **Double-sided $0 < D^- \le D^+ < 1$ and $E_+(2^k) \notin K_2$ (`GF-42`, `GF-51`, `GF-65`):**
   - Unconditional $D^+(E(2^k); 2) < 1$ ($k \ge 3$), $D^+(E_{\mathrm{odd}}(2^k); 2) < 1$ and $D^+(E^*(2^k); 2) < 1$ ($k \ge 2$).
   - Signed $D^+(E_+(2^k); 2) < 1$ slashed from $k_0 > 3.05 \times 10^{10}$ (`GF-42`) to $k_0 = 25$ (`GF-51`, Audit 2 validated) and further to **$k_0 = 17$** (`GF-65`, accepted, $1 - D^+(E_+(2^{17}); 2) \ge 3.8 \times 10^{-5}$), alongside the sharp asymmetric base-128 limitation across all $\lambda \in [0, \infty]$ for $E_+(8)$.
3. **What remains explicitly OPEN (unchanged from Paper XIV v1.1):**
   - Normality, simple normality, and $D^+ < 1$ of $E(2)$, $E_{\mathrm{odd}}(2)$, $E_+(2)$, $E(4)$, and $E_+(4)$;
   - Simple normality and $D^+ < 1$ of $E_+(8)$ in base $2$;
   - Non-power-of-two construction radices $E(9)_3, E(25)_5, E(100)_{10}$.

---

## 4. Integration Checklist Before Creating Paper XIV v1.2

1. Pin the final Phase 27 commit SHA in `\newcommand{\phaseXXVIIcommit}{...}` and add `\leanY` / `\leanZ` macros pointing to verified declaration line numbers in `NormalityChecker/LambertDisjunctivity.lean` and `NormalityChecker/ExpansionArchitecture.lean`.
2. Re-run the mechanical pin checker verifying `0` line/name mismatches across all `\leanT`, `\leanU`, `\leanW`, `\leanX`, `\leanY`, `\leanZ` macros.
3. Run two clean reproducible `latexmk` builds on `hail` (`~/.TinyTeX`, fixed `SOURCE_DATE_EPOCH`) confirming byte-identical PDFs, `0` warnings, `0` overfull/underfull hboxes, and `0` `??`, then remove `/tmp/paper14-build` (never commit `paper.pdf` without owner authorization).
4. Complete independent human specialist peer review prior to any external release.
