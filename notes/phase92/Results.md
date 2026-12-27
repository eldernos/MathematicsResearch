# Phase 92 · Running Results Ledger

**Final status (27 December 2026):** All seven research packages (**A1-blind + A1**, **A2**, **B**, **C**, **D**, **E**, **F**) completed in isolated worktrees, independently cross-family reviewed (with Wave 2–3 repairs and rechecks on Packages B and D), integrated into the registry (**7** new results `GF-657`–`GF-662`, `LS-85` → **966** total; **3** new barriers `BA-357`–`BA-359` → **359** total; **5** new Lean modules → **466** modules in 7 acyclic units, **6,698** manifest declarations; Figure 12 `champernowne-radix-phase-diagram`), and audited against all portal, site, and Hail verification gates. **Zero benchmark statuses changed** (`BC-01`–`BC-50`, `BF-01`–`BF-27`, `EOP-01`–`EOP-15`, `OB-01`–`OB-28` preserved; review dates refreshed to 27 December 2026).

**Strongest theorems:**
- **Sharp lossless normal-output decoding threshold (`GF-657` + `GF-658`):** Any lossless binary encoder (continuous or discontinuous) producing only simply normal outputs needs worst-case decoding overhead $L(n) - n \to +\infty$ and convergent dyadic sum $\sum_j 2^{-g(2^j)} < \infty$ for every nondecreasing uniform allowance $g$ (finite combinatorial budget kernel-verified in [`Phase92Converse.lean`](../../NormalityChecker/Phase92Converse.lean)), matched up to $O(1)$ at every cutoff $n$ by continuous encoders (and computable encoders with effective tails), alongside $O(\lambda_2(1 + \lambda_4))$ sparse continuing Collatz parity and $O(n(1 + \lambda_3)^2 / \lambda_1)$ polynomial-time logarithmic-lookahead encoders.
- **Dimension-free Lean 4 normal field on ONE computable selector (`LS-85`):** On one single total computable selector `mvFieldLabels : ℕ → ℕ` with dynamic `freshSpare`, Lean 4 unconditionally verifies (698 declarations, standard axioms only) arbitrary-dimension algebraic independence over $\mathbb{Q}$, all-base normality and inline-Dirichlet `IrrationalityExponentTwo` for every nonconstant finite-variable rational function, and the exact base-independent `JointUniform` `iff` criterion.
- **General-radix Champernowne phase diagram & re-entry (`GF-660`):** Proves the scalar reduction $z_b = (b - 1)/b$ for every base $b \ge 3$, strict separation of both global extrema for every $b \ge 3$, re-entry for every $b \ge 8$ with $b \equiv 2 \pmod 3$ (3 crossings in base 8), and unique decimal maxima at $t = 7/3$ ($U_* = 46/81$, $U_{\mathrm{ext}} \in (0.645723467, 0.645723468)$).

**Strongest obstructions / failed attempts:**
- **Coupled parity multi-block character multiplication refuted (`GF-659`, `BA-358`):** Independent adversarial review caught that one-block conditional character contractions do not multiply across blocks (explicit fair 9-bit return $(1 + 3i)/128$ and two-sided $\alpha = 1/4$ Gibbs-tilt counterexample $Q \propto (2 + G) P$ with $|\mathbb{E}_Q[Z_{256}]| \ge 1/6 > \rho^{256}$). Package B honestly proved **unconditional** state-uniform width-1 mixed separation $|\overline{\chi}_{N; 1, 1}| \le 1 - \frac{2}{3}\alpha^2 + \varepsilon$, four-symbol positivity, and width-1 entropy $> 1$, while isolating `Open` joint slope entropy $\mathrm{Hyp}_{\mathrm{ent}}$ ($H_{\nu_\infty}(U_{r,1}, U_{r,2}) \ge 2r - o(r)$) for all-width joint concentration.
- **Continuing unedited prime parity state-fibre cap (`GF-662` F1, `BA-358`):** Each actual incoming state residue admits at most 6 prime words at large widths ($H(w_p \mid S_p) \le \log_2 6$), obstructing high-conditional-entropy proofs; the first missing premise is an $o(1)$ covariance sum between genuine incoming states and fixed-state bad-block indicators.
- **Binary Champernowne cusp barrier & 5 residual tie families (`GF-661`, `BA-359`):** Despite pushing purely preperiodic rational denominators above $2^{133\,177\,343}$ and ruling out 4 competing-piece tie classes, the cusp barrier leaves 5 explicit residual tie families (R1)–(R5) open (`GF-650` caveat retained).

---

## Lossless Decoding Overhead Summary (`GF-657` + `GF-658`)

Write $\lambda_k(n)$ for the $k$-fold iterated binary logarithm.

| Setting / Encoder class | Lower bound (`GF-657`) | Matching upper bound (`GF-658`) | Source recovered & caveats |
| --- | --- | --- | --- |
| **General continuous normal-only** (all-input worst case $R(n) = \max_{i \le n} (L(i) - i)$) | $r(n) \to +\infty$ and $\sum_j 2^{-g(2^j)} < \infty$ for every nondecreasing $g \ge r$ (rules out $\lambda_2 + O(1)$ and any finite unit-coeff sum $\lambda_2 + \dots + \lambda_p$) | $g(n) + O(1)$ at **every** cutoff $n$ whenever $\sum_i 2^{-g(2^i)} < \infty$ | Exact unedited source $X$; non-monotone $r(n)$ itself can have $\sum 2^{-r(2^j)} = \infty$ (`Nonmonotone.md`) |
| **Discontinuous normal-only selector** | Same $r(n) \to +\infty$ and $\sum_j 2^{-g(2^j)} < \infty$ via compact graph closure | Covered by continuous class | Same; empty interior alone without closedness fails (tag map $L(n) = n + 1$) |
| **Total computable normal-only** | Same + computable individual witness with $\limsup (L_X(n) - n) = +\infty$ (and $> g(n)$ for any fixed failing $g$) | $g(n) + O(1)$ when dyadic tail bound is effective (incl. $\lambda_2 + \lambda_3 + 3\lambda_4 + O(1)$) | Exact unedited source $X$; easy paths still attain $L_{0^\infty}(n) = n$ (`GF-657`); comeager $\lim = +\infty$ remains open |
| **Sparse continuing Collatz parity editor** | Same lower bound (every output is binary normal) | $O(\lambda_2(n)(1 + \lambda_4(n)))$ (or $O(\lambda_2(n) \psi(n))$ for any arbitrarily slow computable divergent $\psi$) | Exact unedited source $A$ from continuing parity $E$ and public $(P, c, m)$; super-polynomial search / unbounded lookahead |
| **Polynomial-time log-lookahead sparse parity editor** | Same lower bound | $O(n(1 + \lambda_3(n))^2 / \lambda_1(n))$ with explicit concentration (`Concentration.md`) | Exact unedited source $A$; $O(\log n)$ source lookahead, poly-time bit cost (beats `GF-653` $N + o(N)$ qualitatively with explicit rate) |

---

## Package Registry, Evidence & Independent Cross-Family Review Ledger

| Package | Registry ID | Barrier | Evidence Label | Builder | Independent Reviewer(s) | Final Verdict | Verifier / Replay |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **A1-blind** | *(feeds `GF-657`)* | `BA-357` | `Paper proof` (blind control) | Cursor `grok-4.7` (`fastMode: false`) | Audited against A1 in `A1-review.md` | Complete (`reviews/phase92/A1-blind.md`) | Saw only `GF-653` equal-length control |
| **A1** | **`GF-657`** | `BA-357` | `Lean-supported paper proof` (`Phase92Converse.lean`, 3 thms) | Codex `gpt-6.3-astra` | Claude `sonnet-5-6` (`reviews/phase92/A1-review.md`) | **ACCEPT WITH MINOR NOTES** (`0/0/4`; m1 & m4 polished) | `Converse/verify.py` (`1691509d…`) + Hail Lean |
| **A2** | **`GF-658`** | `BA-357` | `Paper proof` + `Finite certificate` | Codex `gpt-6.3-astra` | Gemini Carbon (`reviews/phase92/A2-review.md`) | **ACCEPT WITH MINOR NOTES** (`0/0/3`) | `Rates/verify.py` (`503ffa93…`, 896 B) |
| **B** | **`GF-659`** | `BA-358` | `Paper proof` (uncond. width-1) / `Conditional` (all-width on `Open` $\mathrm{Hyp}_{\mathrm{ent}}$) | Gemini Carbon | Codex `gpt-6.3-astra` (`B-review.md` `1/3/3` → repair → `B-recheck.md` `0/2/3` → 2 Major + 3 Minor qualifiers polished) | Blocker B1 **RESOLVED**; Theorem 2.8 **PASSED**; prose qualifiers polished | `Partners/verify.py` (`8104e3c7…`, 1,379 B) |
| **C** | **`GF-660`** | `BA-359` | `Paper proof` + `Finite certificate` | Codex `gpt-6.3-astra` | Gemini Neon (`reviews/phase92/C-review.md`, 3rd rational oracle) | **ACCEPT WITH MINOR NOTES** (`0/0/3`) | `Radices/verify.py` (`e711bdd2…`), `independent.py` (`303919ae…`), Figure 12 |
| **D** | **`GF-661`** | `BA-359` | `Paper proof` + `Finite certificate` | Gemini Neon | Codex `gpt-6.3-astra` (`D-review.md` `0/3/3` → repair → `D-recheck.md` `0/0/1`) | **ACCEPT WITH MINOR NOTES** (`0/0/1`) | `Binary/verify.py` (`79ef60df…`, 771 B, 11/11 neg. controls) |
| **E** | **`LS-85`** | — | `Kernel-verified` (`Phase92Field{Bridge,Budget,Spec,Theorem}.lean`, 698 decls) | Gemini Carbon | Codex `gpt-6.3-astra` (`reviews/phase92/E-review.md`, independent Hail audit) | **ACCEPT WITH MINOR NOTES** (`0/0/3`) | Hail `-DwarningAsError=true`, `leanchecker -v`, 698 axiom audits |
| **F** | **`GF-662`** | `BA-358` | `Paper proof` + `Finite certificate` | Codex `gpt-6.3-astra` | Gemini Neon (`reviews/phase92/F-review.md`) | **ACCEPT WITH MINOR NOTES** (`0/0/3`) | `Continuing/verify.py` (`bada8c1c…`, 5,628 B) |

---

## Baseline & Provenance Pins (27 December 2026)

| Item | Pin / Digest |
| --- | --- |
| Phase 92 dispatch | `e2dc66fd92649cf05a25dd6d4fc6e9c7674de93c` (`tree ce544ca641e21b9aefa1ebebe57bffc7cc251352`) |
| Phase 91 receipt | `9277b2668e0ea0101f9d2a98731a38f44b11def0` (`tree 586e15f932ad47e16ac5e14cfe51d636563df8c1`) |
| Remote `origin/main` | `c4cac31130434e490ffc1970884824e136cd8652` (merge-base `75c0243a559623b3b23e68ced9c41fbc029798be`, Phase 88 receipt) |
| Phase 92 counts | **966** results (+7), **359** barriers (+3), **466** Lean modules (+5, 7 acyclic units), **6,698** declarations (+154), **12** figures (+1), 50 BC / 27 BF / 15 EOP / 28 OB (0 status changes) |
| Blurb fingerprint baseline | `notes/phase92/Integration/baseline-blurbs.tsv` (959 rows preserved byte-identically) |
| Public alphaXiv status | **18** public records unchanged (signed-out check 27 Dec 2026; `reviews/phase92/Publication.md`) |

---

## Dated Corrections & Review Log

- **2026-12-27 (Opening):** Verified all Phase 91/92 baseline pins (`9277b266`, `e2dc66fd`, `origin/main = c4cac311`), live signed-out alphaXiv profile (18 records unchanged), and 959-row blurb baseline.
- **2026-12-27 (Wave 1–3 reviews & repairs):**
  - Package A1 (`GF-657`): Claude Sonnet 5.6 accepted (`0/0/4`); added Lean 4.36 `module` header to `Phase92Converse.lean`, polished m1 (`2^(2^s) < j`) and m4 (comeager `lim` open note) in `Converse/README.md`.
  - Package B (`GF-659`): Codex caught Blocker B1 (invalid multi-block multiplication of conditional character bounds via Gibbs tilt $Q \propto (2 + G) P$) + 3 Majors; Gemini Carbon repaired B1, isolated `Open` $\mathrm{Hyp}_{\mathrm{ent}}$, and proved unconditional Theorem 2.8; Codex recheck confirmed B1 resolved and Theorem 2.8 passed (`0/2/3`), and the final two prose qualifiers (admissible cut limits for marginal slope entropy in Prop 2.4(3); past-only probability tail in Thm 3.2(1a, 2a)) plus 3 minors were polished before integration.
  - Package D (`GF-661`): Codex caught 3 Majors (`r = 641` power-of-2 order, $C(1/3, 2/5) = 176/225 > 16/21$, residual family partition); Gemini Neon repaired all 6 items and Codex accepted in `D-recheck.md` (`0/0/1`).
  - Packages A2, C, E, F: All independently accepted (`ACCEPT WITH MINOR NOTES`, `0` Blockers, `0` Majors).
- **Standing disclaimers:** Finite computational certificates certify only their stated finite facts. Cross-model review is not independent human peer review.
