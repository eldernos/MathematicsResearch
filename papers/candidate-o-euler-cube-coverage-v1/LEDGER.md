# Claim-to-source novelty ledger: Exact Binary Word Coverage of the Cube of Euler's Product (v1.0)

Search and audit date: 12 December 2026 (updating the 5 December 2026 draft after cross-provider review R-E, `notes/phase49/r-e-euler-draft-review-astra.md`, and the publication-pass mathematical and bibliographic audit). No search result proves novelty. "Apparently new in the sources examined" means only that we did not locate the statement in the sources listed under the search records. **No MathSciNet or zbMATH search has been performed (remaining human gate). Independent human specialist review is outstanding; cross-provider AI review is not independent human peer review.**

Development sources in this repository: `notes/phase20/euler-product.md` (GF-04, Theorem 7(a) digit blocks), `notes/phase46/w1-a-digit-recurrence-sol.md` (Theorem 11 signed coefficient and interior quotient), `notes/phase47/w1-c-euler-cube-coverage-sonnet.md` and `notes/phase47/w2-c-euler-general-audit-sol.md` (GF-442 coverage bounds, seam repair, type-A densities; GF-443 all-radix/phase bounds), `notes/phase48/w1-a-euler-exact-audit-sonnet.md` (exact closure of type-A upper bound), `notes/phase48/r-a-review-euler-opus.md`, `notes/phase48/r-jacobi-review-opus.md`, `notes/phase48/verification.md` (GF-442, GF-450). Lean modules pinned at `3a5340bcc04018353848c9b7a4bef005eb28b91f` (byte-identical to the Phase 48 Hail full-gate commit `fe205b578969a0dc7b1fb1749f0754317263a1cc`).

---

### Theorem A (coverage equivalence and missing word): Exact least prefix for binary word coverage of $E_2^3$

- **Statement and hypotheses:** Let $X = \bigl(\prod_{n\ge 1}(1-2^{-n})\bigr)^3$ and $T_n = n(n+1)/2$. For every integer $L \ge 5$ and $N \ge 1$, every binary word of length $L$ occurs among the first $N$ fractional binary digits of $X$ if and only if $N \ge N_{\min}(L)$, where $N_{\min}(L) = T_{2^L - 18} - 2$ when $L \ge 6$ is exceptional (there exists odd $n \ge L-1$ with $\lfloor 2n/2^{n-(L-1)}\rfloor = 4$) and $N_{\min}(L) = T_{2^L - 10} - 2$ otherwise. Moreover, the word $W(L) = 2^{L-1} - 9$ (exceptional) or $2^{L-1} - 5$ (otherwise) is absent from the first $N_{\min}(L) - 1$ digits.
- **Evidence:** **Kernel-verified** for the coverage equivalence of $X = E_2^3$ (`JacobiTripleProduct.eulerCube2_product_coverage_exact` L2544; series form `EulerCubeCoverage.eulerCube2_coverage_exact` L1369 and `_iff_wordAt` L1388). Absence of $W(L)$ is **Kernel-verified** for the series (`EulerCubeCoverage.eulerCube2_exact_missing_word` L1338) and transfers to $X$ via **Kernel-verified** `JacobiTripleProduct.eulerProduct_cube_eq_eulerCubeSum` L2521 (**Lean-supported paper proof** as stated for the product, since the product-form missing-word corollary is not separately declared in Lean). Independent **Paper proof** in Sections 3–7; **Finite certificate** for $L \le 12$ in `independent_check.py`.
- **Earliest relevant literature:** C. G. J. Jacobi, *Fundamenta nova theoriae functionum ellipticarum* (Königsberg, 1829) for the cube identity; P. Erdős, *On arithmetical properties of Lambert series*, J. Indian Math. Soc. (N.S.) 12 (1948), 63–66 for reading explicit digit blocks off a lacunary binary series.
- **Closest published results:** Y. Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge Tracts in Math. 193 (2012), DOI `10.1017/CBO9781139017732` (§§4.3–4.4 survey normality, uniform distribution, block complexity and richness; Ch. 5 treats explicit constructions); B. Adamczewski and Y. Bugeaud, *On the complexity of algebraic numbers I*, Ann. of Math. (2) 165 (2007), no. 2, 547–565, DOI `10.4007/annals.2007.165.547`, Theorem 1 ($\liminf p(n)/n = +\infty$ for irrational algebraic numbers); D. H. Bailey, J. M. Borwein, R. E. Crandall, and C. Pomerance, *On the binary expansions of algebraic numbers*, J. Théor. Nombres Bordeaux 16 (2004), no. 3, 487–518, DOI `10.5802/jtnb.457`, Theorem 7.1 ($\#(|y|, N) > C N^{1/D}$ for algebraic degree $D > 1$); Yu. V. Nesterenko, *Modular functions and transcendence questions*, Sb. Math. 187 (1996), no. 9, 1319–1348, DOI `10.1070/SM1996v187n09ABEH000158`, Theorem 1 (implies transcendence of $E_2$ and $E_2^3$). None of these addresses exact word-coverage prefixes $N_{\min}(L)$ for $E_2^3$.
- **Closest unpublished or public-repository results:** Repository prior art: GF-04 (`notes/phase20/euler-product.md`, Theorem 7(a)–(c), which already gives the binary digit blocks from index $n \ge 4$ and proves disjunctivity of $E_b^3$ qualitatively); Phase 46 (`notes/phase46/w1-a-digit-recurrence-sol.md`, Theorem 11, signed window formula and interior quotient); GF-443 (`notes/phase47/w2-c-euler-general-audit-sol.md`, effective $O(b^{2L})$ coverage bounds for all radices, strides and phases). For the Lean formalization of Jacobi's triple product and cube identity, `NormalityChecker/JacobiTripleProduct.lean` adapts Chapters 2–4 of Xiang Huang's `xiangyazi24/invitation-to-qseries-lean` at commit `e8c905a0f6b3e7ddcb32fefeea79f7bf51ef3b10` (Apache-2.0; README also credits the Formally Correct project), following H.-C. Chan (2011). No overlap with Mira Cult or Captain Sude repositories was identified for Euler's cube coverage.
- **Relation:** **Apparently new in the sources examined** (confined strictly to the exact coverage thresholds $N_{\min}(L)$, the two-branch exceptional classification, the explicit missing words $W(L)$, and the kernel-verified product coverage theorem). The digit-block structure itself is repository prior (GF-04, Phase 46) re-derived from $n = 2$, and Jacobi's cube identity is classical prior art.
- **Search record:** Targeted web searches for binary expansion / disjunctivity / word coverage of Euler's product $\prod(1-2^{-n})$, $(\prod(1-2^{-n}))^3$, and Jacobi's triangular series $\sum (-1)^n(2n+1)2^{-T_n}$; primary bibliographic verification of all 12 cited works (see Audit Record below). **Not consulted:** MathSciNet, zbMATH (human gate).
- **Dependencies and outstanding review:** Human reading of the hand proofs in Sections 3–7 (especially the hit table in Proposition 5.1, the seam classification in Proposition 6.1, and the exceptionality characterization in Proposition 6.2); mechanical equivalence of the hand proof with the Lean proof is unchecked; MathSciNet/zbMATH priority clearance.

---

### Theorem A (uniqueness clause): Unique last-appearing word $W(L)$ for every $L \ge 5$

- **Statement and hypotheses:** For every $L \ge 5$, $W(L)$ is the *unique* binary word of length $L$ absent from the first $N_{\min}(L) - 1$ digits of $X$; it first ends at digit $N_{\min}(L)$.
- **Evidence:** **Lean-supported paper proof** (Section 7): extending a prefix from $N_{\min}(L) - 1$ to $N_{\min}(L)$ adds exactly one length-$L$ window (ending at $N_{\min}(L)$), so combining `eulerCube2_coverage_exact` (L1369) and `eulerCube2_exact_missing_word` (L1338) forces that unique new window to be $W(L)$ and every other word to occur earlier. Independently corroborated for $L \ge 8$ by the strict inequality $J < D_c$ for $v \ne H - c$ in Proposition 5.1 (**Paper proof**) and for $L \le 12$ by brute-force scan in `independent_check.py` (**Finite certificate**). Not itself a Lean declaration.
- **Earliest relevant literature / Closest published results:** None located for $E_2^3$ (same search scope as Theorem A).
- **Closest unpublished or public-repository results:** Recorded in `notes/phase48/w1-a-euler-exact-audit-sonnet.md` (§6, finite checks) and `notes/phase49/r-e-euler-draft-review-astra.md` (one-window deduction).
- **Relation:** **Apparently new in the sources examined**, as an immediate structural corollary of Theorem A's exact threshold and missing-word theorem.
- **Search record:** Same as Theorem A.
- **Dependencies and outstanding review:** Specialist verification of the one-window deduction (two lines) and the strictness check in Proposition 5.1.

---

### Proposition 6.2 & Section 1: Explicit parametrization and counting densities of exceptional lengths

- **Statement and hypotheses:** An integer $L \ge 6$ is exceptional iff $L = n - j + 2$ for some $j \ge 3$ and odd $n$ with $2^j < n < 5 \cdot 2^{j-2}$; every exceptional $L$ satisfies $L \ge 8$ with witness $n \le 2L - 2$; no $L \ge 6$ has both $(L,2)$ and $(L,3)$ seamed; and the exceptional lengths have lower asymptotic density $1/8$ and upper asymptotic density $1/5$ in $\mathbb{N}$ (hence no asymptotic density).
- **Evidence:** **Paper proof** for the parametrization $L = n - j + 2$ (Proposition 6.2(a)) and counting densities $1/8, 1/5$ (Section 1; recorded in GF-442, `notes/phase47/w2-c-euler-general-audit-sol.md`). **Kernel-verified** in Lean for the predicate `typeA` (L924), absence on $5 \le L \le 7$ (`no_typeA_five_to_seven` L1243), witness bound (`typeA_two_witness_bound` L1020, private), and exclusion of simultaneous $r \in \{2,3\}$ (`eulerCube2_typeA_exclusion` L1057).
- **Earliest relevant literature / Closest published results:** None located in the sources consulted.
- **Closest unpublished or public-repository results:** Phase 47 (`notes/phase47/w2-c-euler-general-audit-sol.md`, density correction to $1/8$ and $1/5$) and Phase 48 (`notes/phase48/w1-a-euler-exact-audit-sonnet.md`).
- **Relation:** **Apparently new in the sources examined.**
- **Search record:** Same as Theorem A.
- **Dependencies and outstanding review:** Specialist check of Proposition 6.2(a) and the endpoint density count (blocks of $2^{j-3}$ step-2 integers in $[2^j+3-j, 5\cdot 2^{j-2}+1-j]$).

---

### Corollary B: Coverage growth, oscillation limits $\pm 1/2$, disjunctivity and irrationality

- **Statement and hypotheses:** Let $U(N)$ be the largest $L$ such that every length-$L$ binary word occurs in the first $N$ digits of $X$.
  - (i) For $L \ge 5$, $N_{\min}(L) < 2^{2L-1}$ and $N_{\min}(L) = 2^{2L-1}(1 - O(2^{-L}))$, hence $U(N) = \frac{1}{2}\log_2 N + O(1)$.
  - (ii) For $N \ge 251$, $\frac{1}{2}\log_2 N - \frac{1}{2} < U(N) \le \frac{1}{2}\log_2 N + \frac{1}{2} + 18/\sqrt{N}$, hence $U(N)/\log_2 N \to \frac{1}{2}$.
  - (iii) $\limsup_N(U(N) - \frac{1}{2}\log_2 N) = \frac{1}{2}$ (attained infinitely often, at $N = 2^{2L-1}$ for every $L \ge 5$) and $\liminf_N(U(N) - \frac{1}{2}\log_2 N) = -\frac{1}{2}$ (never attained for $N \ge 251$).
  - (iv) Every finite binary word occurs in $X$; hence every word occurs infinitely often, $X$ is disjunctive, and $X$ is irrational.
- **Evidence:** (i) **Paper proof** (from Theorem A). (ii) **Kernel-verified** for `eulerCubeSum 2` (`eulerCube2_coverage_sharp_bounds` L1476, `eulerCube2_coverage_rate` L1582; transfers to $X$ by `eulerProduct_cube_eq_eulerCubeSum` L2521). (iii) **Paper proof** for the limits and attainment of $\frac{1}{2}$; **Lean-supported paper proof** for non-attainment of $-\frac{1}{2}$ for $N \ge 251$ via (ii). (iv) Every-word occurrence is **Kernel-verified** for the series (`eulerCube2_coverage_exact_small` L1250, `eulerCube2_coverage_exact` L1369; transfers via L2521); infinite occurrence, disjunctivity, and irrationality are **Paper proof** deductions (Section 7).
- **Earliest relevant literature / Closest published results:** Qualitative disjunctivity of $E_2^3$ was already proved in repository note GF-04 (Phase 20, Theorem 7(c)); transcendence (stronger than irrationality) is a standard consequence of Nesterenko (1996, Theorem 1).
- **Relation:** Disjunctivity and irrationality are **inherited** (GF-04; transcendence from Nesterenko 1996), now recovered quantitatively from exact coverage. The sharp bounds (ii) and exact oscillation limits/attainment (iii) are **apparently new in the sources examined**.
- **Search record:** Same as Theorem A.
- **Dependencies and outstanding review:** Specialist check of the attainment of $1/2$ at $N = 2^{2L-1}$ and the non-attainment of $-1/2$ for $N \ge 251$ (and note $N = 2$ attains $-1/2$ under $U(2) = 0$).

---

### Theorems 2.1–2.2 & Corollary 2.3: Jacobi's triple product and cube identity (Classical prior art)

- **Statement and hypotheses:** Classical Jacobi triple product (Theorem 2.1) and cube identity $\bigl(\prod_{n\ge 1}(1-q^n)\bigr)^3 = \sum_{m\ge 0}(-1)^m(2m+1)q^{T_m}$ (Theorem 2.2), specialized to $q = 1/2$ (Corollary 2.3).
- **Evidence:** In Lean: **Kernel-verified** (`jacobi_triple_product` L2441, `jacobi_cube_identity` L2452, `eulerProduct_cube_eq_eulerCubeSum` L2521). In the hand exposition (Section 2): Theorem 2.1 is an **External input**; Theorem 2.2 is a self-contained **Paper proof** by differentiation at $z = -Q$.
- **Relation:** **Inherited (classical prior art, 1829).** No mathematical novelty is claimed. The Lean formalization adapts `xiangyazi24/invitation-to-qseries-lean` (commit `e8c905a`, Apache-2.0, Xiang Huang / Formally Correct project, following Chan 2011) with real-variable and radix-$b$ specializations contributed by MathematicsResearch.

---

### Theorem 3.1: Binary block structure of $X$ (Repository prior, re-derived)

- **Statement and hypotheses:** $X \in (0, 1/8)$, and after $d_1 = 0$ the binary expansion of $X$ is the concatenation $B_2 B_3 B_4 \cdots$, where $B_n$ is the $n$-bit two's complement of $A_n = 2n$ ($n$ even) or $-(2n+1)$ ($n$ odd).
- **Evidence:** **Paper proof** (Section 3); formally encoded via `eulerCube2_mem_Ico` (L277), `eulerCube2_digit_one` (L288), `eulerCube2_digit` (L301), and `eulerCube2_window_code` (L218) (**Kernel-verified** for `eulerCubeSum 2`, transferring to $X$ via L2521); **Finite certificate** through $8{,}822{,}099$ bracket-derived digits (`independent_check.py`, Section 3).
- **Relation:** **Repository prior (re-derived from $n = 2$).** GF-04 (Phase 20, Theorem 7(a)) already gives the blocks $4j$ and $b^{2j+1} - 4j - 3$ for $j \ge 2$ (agreeing with $B_n$ at $b = 2$ for $n \ge 4$), and Phase 46 (Theorem 11) writes the signed coefficient and interior quotient. No novelty is claimed for the block formula itself.

---

## Audit record (primary-source bibliography check)

Every entry in `references.bib` was audited on 12 December 2026 against primary listings, DOIs, and cross-provider checks in R-E. Items still requiring a human spot-check against original printings are flagged explicitly.

| BibTeX key | Primary bibliographic details verified | Human check still required |
| --- | --- | --- |
| `jacobi1829` | C. G. J. Jacobi, *Fundamenta nova theoriae functionum ellipticarum*, Fratres Borntræger, Königsberg, 1829; triple product and theta product-to-sum expansions appear in Part II (§§64, 66). | Exact equation/article numbers for the triple product and cube identity in the 1829 Latin edition. |
| `andrews1965` | G. E. Andrews, *Proc. Amer. Math. Soc.* 16 (1965), no. 2, 333–334, DOI `10.1090/S0002-9939-1965-0171725-X`; proof combines two identities of Euler. | Full two-page text spot-check. |
| `andrews1976` | G. E. Andrews, *The Theory of Partitions*, Encyclopedia of Math. and its Appl. Vol. 2, Addison-Wesley, Reading, MA, 1976 (reissued CUP 1998); triple product is Theorem 2.8 (Ch. 2, §2.2, p. 21). | Confirm exact page 21 in the 1976 Addison-Wesley printing (versus 1998 CUP reissue). |
| `chan2011` | H.-C. Chan, *An Invitation to $q$-Series: From Jacobi's Triple Product Identity to Ramanujan's "Most Beautiful Identity"*, World Scientific, Singapore, 2011, ISBN `978-981-4343-84-8`, DOI `10.1142/8129`; Jacobi's cube identity is Theorem 4.3 (matching `Ch04.Theorem43` in the upstream Lean port). | Confirm exact page numbers and theorem wording in Chapters 2–4. |
| `huang2026` | X. Huang, `xiangyazi24/invitation-to-qseries-lean` at pinned commit `e8c905a0f6b3e7ddcb32fefeea79f7bf51ef3b10` (Apache-2.0); pinned README credits Formally Correct project. Verified in R-E. | None (pinned commit and license verified). |
| `erdos1948` | P. Erdős, *J. Indian Math. Soc. (N.S.)* 12 (1948), 63–66, scan at `combinatorica.hu/~p_erdos/1948-04.pdf`; arbitrarily long zero blocks in binary expansion of $\sum 1/(2^n-1)$. Confirmed against scan in R-E. | Human spot-check of pages 63–66. |
| `bugeaud2012` | Y. Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge Tracts in Math. 193, CUP, 2012, DOI `10.1017/CBO9781139017732`; §§4.3–4.4 cover normality, uniform distribution, block complexity and richness, and Ch. 5 (§5.2) treats explicit constructions. | Specific page numbers in §§4.3–4.4 and Ch. 5. |
| `ab2007` | B. Adamczewski and Y. Bugeaud, *Ann. of Math. (2)* 165 (2007), no. 2, 547–565, DOI `10.4007/annals.2007.165.547`, arXiv `math/0511674`; Theorem 1 gives $\liminf p(n)/n = +\infty$ (confirmed against authors' PDF in R-E). | Confirm exact page number of Theorem 1 in the printed Annals issue. |
| `bbcp2004` | D. H. Bailey, J. M. Borwein, R. E. Crandall, and C. Pomerance, *J. Théor. Nombres Bordeaux* 16 (2004), no. 3, 487–518, DOI `10.5802/jtnb.457`; Theorem 7.1 gives $\#(|y|, N) > C N^{1/D}$ for real algebraic $y$ of degree $D > 1$ and sufficiently large $N$. | Confirm exact page number of Theorem 7.1 in the Numdam scan. |
| `nesterenko1996` | Yu. V. Nesterenko, *Sbornik: Mathematics* 187 (1996), no. 9, 1319–1348 (transl. of *Mat. Sb.* 187:9 (1996), 65–96), DOI `10.1070/SM1996v187n09ABEH000158`; Theorem 1 gives algebraic independence of at least three of $q, P(q), Q(q), R(q)$ for $0 < |q| < 1$. | Human spot-check (cited in a remark only, not used in proofs). |
| `mathlib2020` | The mathlib Community, CPP 2020, pp. 367–381, DOI `10.1145/3372885.3373824`. Confirmed in R-E. | None. |
| `demoura2021` | L. de Moura and S. Ullrich, CADE-28, LNCS 12699, Springer, 2021, pp. 625–635, DOI `10.1007/978-3-030-79876-5_37`. Confirmed in R-E. | None. |
