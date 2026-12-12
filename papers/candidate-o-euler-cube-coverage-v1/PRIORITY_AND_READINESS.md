# Priority and readiness — Candidate O

**Provisional, 12 December 2026 (revised after cross-provider review R-E and the publication-pass audit).** Status: **unreleased candidate, pending release license, HELD PENDING HUMAN GATES.** Cross-provider AI review and audit are not independent human peer review. No MathSciNet or zbMATH search has been made.

## Components and their priority status

| Component | Status | Notes |
| --- | --- | --- |
| Jacobi's triple product and cube identity | Prior art | Jacobi, *Fundamenta nova* (1829, Part II, §§64, 66); Andrews, *Proc. AMS* 16 (1965), 333–334; Andrews, *The Theory of Partitions* (1976, Theorem 2.8, Ch. 2); Chan, *An Invitation to $q$-Series* (2011, Theorem 4.3). Exact 1829 equation numbers and book page numbers still flagged for human spot-check. |
| Method of reading digit blocks of a lacunary series | Prior art (method) | Erdős, *J. Indian Math. Soc. (N.S.)* 12 (1948), 63–66: arbitrarily long zero blocks in the binary expansion of $\sum 1/(2^n - 1)$; bibliographic record and method confirmed against scan in R-E. |
| Complexity / bit-count results on algebraic numbers | Context | Bailey–Borwein–Crandall–Pomerance (2004, Theorem 7.1, p. 501), Adamczewski–Bugeaud (2007, Theorem 1), Bugeaud (2012, §§4.3–4.4, Ch. 5): none treats exact word-coverage thresholds of Euler's product at a rational nome. |
| Digit blocks of $X$ (even/odd blocks; signed window formula and interior quotient) | Repository prior | GF-04, Phase 20, Theorem 7(a): blocks $4j$ and $b^{2j+1} - 4j - 3$ for $j \ge 2$, matching $B_n$ at $b = 2$ from $n = 4$; Phase 46, Theorem 11. Re-derived from $n = 2$ in Section 3. |
| Disjunctivity, simple normality, and discrepancy of $X$ and rational scalings | Repository prior | GF-04, GF-16, GF-20; rational scalings in GF-16/GF-20 require reduced $a/d$, $d \ge 2$, $\gcd(d, b) = 1$ (for $X/2$ in base 2, $D_N \to 1$). |
| Effective coverage bounds across radices, strides, and phases; ternary parity limits; binary strides 2 and 4 | Repository prior (**Paper proof**) | GF-443 (Phase 47): order-$b^{2L}$ bounds for every radix/stride/phase, ternary limits $9/32$ and $81/200$, binary strides $r \in \{2, 4\}$. Cited, not reproved. |
| Transcendence of $X$ | External (Nesterenko 1996, Theorem 1) | Recorded in Phase 20 §4; mentioned in a remark only, not re-derived or used. |
| Exact thresholds $N_{\min}(L)$, unique last words $W(L)$, exceptional lengths (parametrization and lower/upper densities $1/8, 1/5$), oscillation limits $\pm 1/2$ and attainment | Apparently new in the sources examined (**provisional**) | Novelty claim is confined strictly to the exact coverage result and to the sources consulted in `LEDGER.md`. **Not a systematic literature review.** |
| Kernel-verified product coverage statement | New to the repository | Phase 48 Lean modules (`EulerCubeCoverage.lean`, `JacobiTripleProduct.lean`), pinned at `3a5340bcc04018353848c9b7a4bef005eb28b91f` (byte-identical to Phase 48 Hail gate `fe205b57...`); triple-product formalization adapts `xiangyazi24/invitation-to-qseries-lean` (Apache-2.0, Xiang Huang / Formally Correct project). |

## Readiness (honest assessment)

- **Maturity.** The core coverage theorem for $X = E_2^3$ is kernel-verified in Lean 4 (standard axioms only) and backed by a 933,320-check zero-float exact Python certificate (`independent_check.py`). The first draft was reviewed across providers (R-E, `notes/phase49/r-e-euler-draft-review-astra.md`: 0 Critical, 4 Major findings, all repaired), and a publication-pass audit (12 December 2026) verified every Lean line pin at `3a5340b`, replayed `independent_check.py`, audited the bibliography, tightened the uniqueness proof, and completed the specialist packet (`LEDGER.md`, `VERIFICATION.md`, `CHANGES.md`, `submission/`). **No human mathematician has read this manuscript.**
- **Specialist profile needed.** One reader in $q$-series / partition identities and one reader in normal numbers, digit expansions, or combinatorics on words.
- **Remaining technical gaps.** (1) Equivalence between the written hand proof (Sections 2–7) and the Lean proof has not been checked mechanically; (2) uniqueness of $W(L)$, the parametrization and densities $1/8, 1/5$ of exceptional lengths, the deduction of disjunctivity and irrationality from coverage, and the oscillation limits $\pm 1/2$ (with attainment of $1/2$) are Paper proofs / Lean-supported paper proofs, not Lean declarations; (3) exact thresholds for radices $b \ge 3$ and restricted phases, sharp constants for nontrivial binary strides $r \ge 2$ other than $2$ and $4$, uniform-in-$r$ remainders, the quaternary limit, Euler's square $E_2^2$, and general coverage of coprime rational multiples remain **Open**.
- **Target venue (only after human gates clear).** *Integers*, *Experimental Mathematics*, or *Acta Arithmetica* (or an arXiv/alphaXiv preprint once owner approves release and license).

## Mandatory human gates (HOLD BEFORE UPLOAD OR ANNOUNCEMENT)

Submission and announcement drafts in `submission/` are **HELD** until all four human gates below are cleared by the repository owner and/or independent human specialists:

1. **MathSciNet and zbMATH literature search.** Systematic search using equivalent phrasings: Euler product / Jacobi cube identity / triangular-number lacunary binary series / binary expansion / word coverage / disjunctive number / factor complexity / exact first-occurrence prefix.
2. **Human specialist reading of the hand proofs.** Independent human line-by-line reading of Sections 2–7, specifically:
   - the hit table and margin checks in Proposition 5.1 (Section 5), especially cut $c = 9$ and the $d = 7$ seam at $L = 8$;
   - the multi-boundary seam classification and early-window exclusion in Proposition 6.1 (Section 6);
   - the exceptional-length parametrization, $r \in \{2, 3\}$ exclusion, and lower/upper counting densities $1/8, 1/5$ in Section 1 and Proposition 6.2;
   - the one-window uniqueness deduction (Section 7) and oscillation attainment/non-attainment proof in Corollary B(iii).
3. **Bibliography spot-checks against original printings.** Verify the items flagged in `references.bib` and `LEDGER.md`:
   - Jacobi (1829): exact article/equation numbers in Part II (§§64, 66) of the original Latin edition;
   - Andrews (1976): confirm p. 21 for Theorem 2.8 in the 1976 Addison-Wesley printing;
   - Chan (2011): confirm exact page numbers and statement wording of Theorem 4.3 in Chapter 4;
   - Bailey–Borwein–Crandall–Pomerance (2004): confirm exact page number of Theorem 7.1;
   - Spot-check Andrews (1965), Erdős (1948), Bugeaud (2012, §§4.3–4.4, Ch. 5), Adamczewski–Bugeaud (2007, Theorem 1 pagination), and Nesterenko (1996, Theorem 1).
4. **Owner release and license decision.** The candidate currently carries `status = "unreleased candidate"` and `license = "pending"` (`Release license pending.` in `byline.tex`). Owner sign-off is required before choosing a release license (e.g., CC BY 4.0) or uploading to alphaXiv/arXiv.

*Note on historical brief references:* an earlier Phase 49 drafting brief named `GF-449` and `notes/phase48/w1-a-euler-exact-coverage-sol.md`; `GF-449` is the Lambert 2-adic ruler law (unrelated), and the actual Phase 48 Euler note is `notes/phase48/w1-a-euler-exact-audit-sonnet.md`. The Euler-relevant registry entries are `GF-442`, `GF-450`, `GF-04`, and (cited prior work) `GF-16`, `GF-20`, `GF-443`.
