# Phase 43 Wave I Cross-Provider Adversarial Review: Website Glossary & Campaign IX Manuscripts (Part 1: Papers A, B, E, VII v2 & §P2)

**Review ID:** `R5-Glossary-PaperABEP3-Gemini`  
**Reviewer:** Gemini 4 Neon (Antigravity / T3 Code)  
**Date:** 3 December 2026  
**Audited branch / base:** worktree branched from `research/phase-43-intrinsic-discovery-release` at `9c992cb`  
**Audited commits:** `5c7ba2c` (`W1-U-Glossary-Sonnet`), `fb6e64e` (`W1-P1-PaperAB-Sonnet`), `975830e` / `8906743` / `03a711d` (`W1-P3-PaperE-P2-Sonnet`), cross-checked against `c8d554b` (`S0-Audit-Banks-CM-Automata-Sol`, verified `Sound` in `d0cc84b`).

> **Cross-provider AI review is not independent human peer review.** This report records an adversarial cross-provider AI audit of definitions, proofs, citations, accessibility, mechanical verification gates, and alphaXiv preparation packets. It does not substitute for independent human specialist refereeing, does not establish historical priority, and changes no registry entry, evidence label, or benchmark status.

---

## 0. Executive Summary & Verdicts

| # | Deliverable | Commit(s) | Critical | Moderate | Minor | Verdict |
|---|---|---|---|---|---|---|
| 1 | **Campaign VIII — Public Website Glossary** (`docs/data/glossary.toml`, `docs/glossary.md`, `scripts/site_glossary.py`, site integration) | `5c7ba2c` | 0 | 3 | 5 | **Sound with repairs** |
| 2 | **Campaign IX P1 — Paper A** (`papers/candidate-i-qseries-automata-v2/`) | `fb6e64e` | 1 | 3 | 5 | **Sound with repairs** |
| 3 | **Campaign IX P1 — Paper B** (`papers/candidate-h-positive-partitions-v2/`) | `fb6e64e` | 2 | 1 | 4 | **Revise before release** |
| 4 | **Campaign IX P3 — Paper E** (`papers/candidate-k-multiplicative-lambert-sequel-v1/`) | `975830e` | 1 | 4 | 3 | **Revise before release** |
| 5 | **Campaign IX P3 — Paper VII v2** (`papers/07-synthetic-expansions-v2/`) | `8906743` | 0 | 2 | 1 | **Sound with repairs** |
| 6 | **Campaign IX P3 — §P2 Assessment** (`notes/phase43/p2-additional-manuscripts-sonnet.md`) | `03a711d` | 0 | 0 | 1 | **Sound** |

### Mechanical & Integrity Gates Executed

Every required mechanical check was executed directly in this worktree (no reviewed file edited):

| Check | Command | Outcome |
|---|---|---|
| Glossary doc sync | `python -B scripts/site.py glossary-doc --check` | **PASS** (`docs/glossary.md is current`) |
| Strict site build + cleanup | `python -B scripts/site.py build --strict --out /tmp/phase43-r5-site` (deleted afterwards; `Test-Path` confirmed `False`) | **PASS** (`Wrote 37 files`) |
| Site & glossary unit tests | `python -B -m unittest discover -s scripts -p "test_site.py"` | **PASS** (`Ran 51 tests in 32.549s — OK`, including WCAG light/dark contrast and anchor tests) |
| Release manifest check | `python -B papers/check_release.py --require-all` | **PASS** (`Verified source companions and SHA-256 for 15 manuscripts.`) |
| Portal integrity check | `python -B scripts/portal.py check` | **PASS** (`461 registered results, 367 Markdown files, links, anchors, identifiers, topics and figures.`) |
| Paper A independent check | `python -I -B papers/candidate-i-qseries-automata-v2/independent_check.py` | **PASS** (`AST audit passed`, `ALL CHECKS PASSED`) |
| Paper B independent check | `python -I -B papers/candidate-h-positive-partitions-v2/independent_check.py` | **PASS** (`AST audit passed`, `ALL CHECKS PASSED`) |
| Paper E independent check | `python -I -B papers/candidate-k-multiplicative-lambert-sequel-v1/independent_check.py` | **PASS** (`ALL CHECKS PASSED`) |
| Paper VII v2 5 finite checks | `phase23_nonlinear_short_orbits.py`, `phase22_short_orbits.py`, `phase22_nonlinear_boundary.py`, `phase19_grids.py`, `phase20_normality.py` | **PASS** (all 5 exited `0`) |
| PDF SHA-256 verification | Direct Python `hashlib.sha256` on all 4 PDFs + Paper II v2 PDF | **PASS** (all 5 match `VERIFICATION.md`, `ALPHAXIV_SETUP.md`, and §P2 byte-for-byte) |
| Pocklington primality check | Independent Python check of $d = 6446\cdot 3^{1000} + 1$ ($F = 3^{1000} > \sqrt{d}$, witness $a=3$, primitive root mod $d$, $v_3(d-1)=1000$) | **PASS** (`481` digits, rigorously prime) |
| Protected files check | `git diff --name-only 428e434..HEAD -- papers/manifest.toml papers/alphaxiv-records.toml papers/RELEASES.md papers/CANDIDATES.md papers/01-stoneham-polynomials-v2 papers/02-localized-normality-v2 papers/06-multiplicative-lambert papers/07-synthetic-expansions papers/10-discrepancy-arithmetic papers/candidate-i-qseries-automata-v1 papers/candidate-h-positive-partitions-v1` | **PASS** (empty diff — **zero edits** to manifests, alphaXiv records, archived manuscripts, or tags) |

---

## 1. Campaign VIII — Public Website Glossary (`W1-U-Glossary-Sonnet`, `5c7ba2c`)

**Verdict: Sound with repairs.**  
The engineering is clean and thorough: 75 entries validated against registry/atlas/benchmark/graph IDs and Markdown anchors, zero broken links or slugs, strict build passing, WCAG light/dark contrast tested in `test_site.py`, and progressive enhancement keeping `/glossary/` fully usable without JavaScript.

### Mathematical Definition Audit (Verified Accurate)
Spot-checked line by line against `docs/research-objectives.md`, `docs/registry/{OP,GF}.toml`, `docs/atlas/barriers.toml`, and the Phase 41–42 proof notes:
- **$K_b$ (`translation-kernel`, `docs/data/glossary.toml:695-707`):** Exact definition $\{z : D_N(z; b) \to 1\}$, sharp translation identity (`OP-05`), strict tower $K_b \subsetneq K_{b^k}$ via $1/(b^k - 1)$ (`GF-23`), and distinction $x \notin K_b \iff D^- < 1$ (not $D^+ < 1$). Accurate.
- **$M_b$ (`zero-orbit-subgroup`, `docs/data/glossary.toml:710-722`):** Exact definition $\{x : N^{-1}\sum_{n<N}\|b^n x\| \to 0\}$, invariance $M_b = M_{b^k}$ with sharp constant $(b^k - 1)/(k(b-1))$, explicit warning about overloading with the multiplier subring $M_b \subseteq D_b$ (`GF-198`, `GF-218`) and completion deadline $M_N$. Accurate (see Moderate M1.3 on $\operatorname{Fix}_b$).
- **$\mathcal{D}_b$ (`rauzy-deterministic-numbers`, `docs/data/glossary.toml:725-737`):** Exact kernel of $d_b(x,y) = \operatorname{Dim}_{\mathrm{FS}}(x-y)$, $K_b \subsetneq D_b$, explicit caveat that the Rauzy identification uses the unrefereed Bergelson–Downarowicz Thm 3.12, completeness open. Accurate (see Moderate M1.1 on class).
- **$M_N$ (`completion-deadline`, `docs/data/glossary.toml:336-349`) & $R_G$ (`reduced-dyadic-depth`, `:410-422`):** Exact definition $\max\{\max G : G \in \mathcal{G}, G \cap [1,N] \neq \emptyset\}$ and explicit warning that $M_N$ is an atom index, **not** a reliable digit count, citing the Lean-checked drops $(M_G, R_G) = (91, 88), (171, 163), (715, 702)$. Accurate.
- **Pre-clearing vs post-clearing orbit (`:205-216`) & Adelic masking (`:219-230`):** Matches `GF-266` and `BA-127` verbatim, including explicit note on the two senses of clearing ($j \ge a$ vs $j \ge P$). Accurate.
- **Packed raw residue (`:503-514`):** Algebra $\kappa - \tfrac12 = ((M-1)/2 - \mathbb{E}R)/M - 1/(2M) + e_w$ verified exact against `notes/phase41/w1-lambert-residues-sol.md:31-32`. Accurate.
- **Boundary-flux transport (`:546-557`) & Dither barrier (`:560-571`):** Match `GF-228`, `GF-229`, `BA-105`, and Lean declaration names accurately.
- **Finite-depth extremal-endpoint principle (`:911-922`):** Matches `GF-279` verbatim, including the cylinder-mass floor $\mu([u]) \ge b^{-(L-1)}$ for $L > L_0$ and the falsified $2$-adic Rudin–Shapiro address $-10/3$ (`notes/phase42/w1-wildcard-gemini.md` §6.3). Accurate.
- **Exact normality order (`:740-751`) & Overlapping vs aligned words (`:754-765`):** Accurate.
- **All 7 evidence labels (`:929-1021`):** Match `docs/research-objectives.md:124-144` rules 1–5 accurately (see Minor m1.2).

### Findings & Drop-In Repairs

- **[Moderate M1.1] Misclassification of `Extreme interval discrepancy` (and contradiction with the audit receipt), plus `Rauzy-deterministic numbers` class.**
  - **Where:** `docs/data/glossary.toml:634-640` (`discrepancy`) and `:725-729` (`rauzy-deterministic-numbers`), contradicting `notes/phase43/w1-glossary-audit-sonnet.md:24` (which explicitly states: *"A term that mathematicians already use (for example normal number, disjunctive sequence, **discrepancy**, finite-state dimension) is classed as **standard terminology**"*).
  - **Issue:** Extreme interval discrepancy $D_N$ is completely standard in uniform distribution theory (Kuipers–Niederreiter 1974), not project-specific notation; only the shorthands $D^+, D^-$ and "discrepancy gap" are project conventions. Likewise, "Rauzy-deterministic numbers" is standard literature terminology (Rauzy 1976; Bergelson–Downarowicz 2025), while only the symbol $D_b$ / $\mathcal{D}_b$ is notation.
  - **Repair:** Change `class = "notation"` to `class = "standard"` on `discrepancy` (`docs/data/glossary.toml:639`), and to `class = "convention"` (or `"standard"`) on `rauzy-deterministic-numbers` (`docs/data/glossary.toml:729`). Regenerate `docs/glossary.md` via `python3 scripts/site.py glossary-doc` and update the class counts in `notes/phase43/w1-glossary-audit-sonnet.md:37-45,78,109`.

- **[Moderate M1.2] Mathematical imprecision in `finite-state-dimension` (`bits per digit` in general base $b$, and omitting `lower` in normality equivalence).**
  - **Where:** `docs/data/glossary.toml:773-774`.
  - **Issue:**
    1. Line 773 says *"asymptotic information rates in bits per digit, normalized to [0, 1]"*. For $b \neq 2$, a rate normalized to $[0, 1]$ is divided by $\log b$ (base-$b$ digits per digit, i.e., normalized entropy rate), **not** bits per digit (e.g., in base $10$, a normal number has $\log_2 10 \approx 3.322$ bits per digit, whereas its normalized finite-state dimension is $1$).
    2. Line 774 says *"A number is normal exactly when its finite-state dimension is 1"*, right after introducing both lower (`dim_FS`) and strong (`Dim_FS`) dimension. Normality is equivalent to **lower** finite-state dimension $\dim_{\mathrm{FS}}(x) = 1$ (Schnorr–Stimm 1972; Bourke–Hitchcock–Vinodchandran 2005); a nonnormal number alternating between normal blocks and zero blocks can have $\operatorname{Dim}_{\mathrm{FS}}(x) = 1$ with $\dim_{\mathrm{FS}}(x) < 1$.
  - **Repair:** Replace line 773 with *"The finite-state compressibility of a base-*b* digit sequence: the lower (dim<sub>FS</sub>) and strong, or upper (Dim<sub>FS</sub>), asymptotic information rates, normalized by log *b* to [0, 1] (bits per digit in base 2)."* Replace line 774's second sentence with *"A number is normal in base *b* exactly when its lower finite-state dimension dim<sub>FS</sub> equals 1 (strong dimension Dim<sub>FS</sub> = 1 alone does not imply normality)."*

- **[Moderate M1.3] Imprecise definition of $\operatorname{Fix}_b$ in `zero-orbit-subgroup`.**
  - **Where:** `docs/data/glossary.toml:716`.
  - **Issue:** *"where Fix<sub>*b*</sub> is the group of fixed points of *x* ↦ *bx* mod 1"* is ambiguous in $\mathbb{R}$ because fixed points in $[0,1)$ are not a subgroup of $\mathbb{R}$, whereas $K_b = \operatorname{Fix}_b + M_b$ is a sum of subgroups of $\mathbb{R}$.
  - **Repair:** Replace that clause with *"where Fix<sub>*b*</sub> = {*x* ∈ ℝ : (*b* − 1)*x* ∈ ℤ} = ℤ/(*b* − 1) is the subgroup of reals fixed modulo 1 by *x* ↦ *bx*."*

- **[Minor m1.1] Inline formatting nits in `docs/data/glossary.toml`.**
  - Line 745 (`exact-normality-order`): `aφ(−2<sup>−*h*</sup>)/*d*` → `*a*φ(−2<sup>−*h*</sup>)/*d*`.
  - Line 776 (`finite-state-dimension`): `T<sub>1</sub> + 2T<sub>2</sub>` → `*T*<sub>1</sub> + 2*T*<sub>2</sub>`.
  - Line 528 (`carry-seam` link label): `Critical squarefree *E*∗(2)` → `Critical squarefree *E*<sup>∗</sup>(2)`.

- **[Minor m1.2] Missing `notation` benchmark-value field on `external-input` and `open-evidence`.**
  - **Where:** `docs/data/glossary.toml:998-1021`.
  - **Issue:** The first four evidence entries specify `notation = "registry status \`...\`"`, while `external-input` and `open-evidence` omit `notation = "benchmark value \`external\`"` and `notation = "benchmark value \`open\`"` (per `docs/research-objectives.md:135-136`).
  - **Repair:** Add `notation = "benchmark value \`external\`"` to `external-input` and `notation = "benchmark value \`open\`"` to `open-evidence`.

- **[Minor m1.3] Hardcoded corpus counts in `docs/data/glossary.toml`.**
  - **Where:** Line 1042 (`"135 records, BA-01 to BA-135"`), line 1084 (`"45 records in 13 families"`), line 1076 (`"27 families"`).
  - **Repair:** Either phrase without mutable totals (e.g., *"indexed `BA-01` onward"*) or add a Wave IV checklist item to refresh these numbers whenever the atlases grow.

- **[Minor m1.4] Progressive-enhancement JS edge cases in `scripts/site_glossary.py:402-422`.**
  - **Where:** `GLOSSARY_JS` lines 402–422.
  - **Issue:** (a) `decodeURIComponent` in `fromQuery()` and `openHash()` is not wrapped in `try/catch`; a malformed `%`-escape in `?q=` or `#` aborts script initialization before event listeners attach. (b) Clicking an A–Z jump link (`#letter-a`) while a filter hides `#letter-a` does not clear filters because `openHash()` only checks `el.closest('.gloss')`.
  - **Repair:** Add a `safeDecode(s)` wrapper with `try/catch` returning `s`, and in `openHash()` also unhide when `el.classList.contains('gloss-letter') && el.hidden` (or hide/dim empty letters in the A–Z bar during active filtering).

- **[Minor m1.5] Wave IV integration sync points (not defects of `5c7ba2c`).**
  - `docs/data/glossary.toml:552` (`boundary-flux-transport`) accurately matches the current registry `GF-273` bound `0.994447110`; once Wave IV updates `GF-273` to `S0-Audit`'s verified `0.994440814`, refresh line 552. Similarly, once Wave IV registers `S0-Audit`'s elementary bank $O((\log p)^7(\log\log p)^2)$, mention it in `subset-sum-bank` (`:357`). Also add `python3 scripts/site.py glossary-doc --check` to `.github/workflows/pages.yml` during Wave IV (already noted in `w1-glossary-audit-sonnet.md:18`).

---

## 2. Campaign IX P1 — Paper A (`papers/candidate-i-qseries-automata-v2/`, `fb6e64e`)

**Verdict: Sound with repairs.**  
Paper A is cleanly written, Hail-compiled to 15 pages with verified SHA-256 `1169269efb81b64677b99706f7d9b24f8249cc77f088dd0c6d5ec2c0d7c6551a`, backed by a zero-float `independent_check.py` that passes all checks, an accurate `20df915` Lean pin map, a clean boundary keeping $5/12 + \sqrt3/72$ in Candidate G1 and excluding the unaudited CM section, and an honest 17-item `submission/ALPHAXIV_SETUP.md` with zero fake peer-review claims.

However, four mathematical repairs (one Critical scope mismatch in Theorem E, plus three Moderate proof/clarification repairs integrating `S0-Audit`) are needed before release.

### Findings & Drop-In Repairs

- **[Critical C2.1] Scope mismatch between Theorem E ("Two quadratic combinations") and Theorem 5.2 (only admissible one-clock pairs with $A_1/A_2 \notin (\mathbb{Q}^\times)^2$ or identical exponent polynomials).**
  - **Where:** `papers/candidate-i-qseries-automata-v2/paper.tex:137-139` (Theorem E) vs `:285-291` (Theorem 5.2, `thm:C2`).
  - **Issue:** Theorem E states: *"Two **quadratic combinations** of the same radix at the same argument have an exact joint digit law, computed by a finite procedure (Theorem~\ref{thm:C2})."* By Definition 1.1 (`:80`), a *quadratic combination* can have multiple square classes, and even two single-class combinations in the same square class can have different exponent polynomials (e.g., $n^2$ vs $4n^2$, or $n^2$ vs $n^2 + n$). Yet Theorem 5.2 only assumes $Y_1, Y_2$ are **admissible** (one square class, common leading coefficient) AND either (a) $A_1/A_2 \notin (\mathbb{Q}^\times)^2$ or (b) they have the exact same exponent polynomials. Thus Theorem 5.2 does **not** prove Theorem E as stated!
  - **Repair (choose one of two clean options):**
    - *Option A (recommended — integrate `S0-Audit` §2.1 joint-law clarification):* Extend Section 5 with a short theorem/proof covering general quadratic combinations $(Y_1, Y_2)$ per `notes/phase43/s0-audit-banks-automata-cm-sol.md:84`: merge and resolve cancellations separately for $Y_1$ and $Y_2$ on the common square-class lattice; refine each square-class circle by the union of both series' boundary points so each output has a unique successor per surviving class on every refined box; decide identically equal hyperplane comparisons across the two outputs as equality (zero affine forms); and compute joint endpoint masses by exact triangulation of the resulting bounded polytopes in normalized coordinates over the ratio field $K$ (noting that rationality of interior word pairs holds for single outputs, while joint endpoint regions live in $K$).
    - *Option B (minimal narrowing):* Narrow Theorem E (`:138`) to *"Two admissible series of the same radix at the same argument whose leading coefficients either have nonsquare ratio or coincide with identical exponent polynomials have an exact joint digit law (Theorem~\ref{thm:C2})."*

- **[Moderate M2.1] Missing preperiod head-residue initialization and negative-exponent handling in Section 2 (`S0-Audit` §2.1 clarification).**
  - **Where:** `papers/candidate-i-qseries-automata-v2/paper.tex:214-220` (Section 2, Steps 2–3).
  - **Issue:** Definition 1.1 (`:79-82`) permits an integer constant $y$, arbitrary rational preperiod coefficients $c_i(n)$ for $n < n_0$, and finitely many negative exponents $Q_i(n) \le 0$. Steps 2–3 drop finitely many roots/preperiod rows and define the closing period $Pd/\gcd(d, C)$, but never specify how the finite head residue from $y$ and all pre-threshold terms initializes the periodic head table. Because shifting the head by a constant $H_0 \bmod d$ shifts which rows hit $H \equiv 0 \pmod d$ whenever $\gcd(d, C) > 1$, omitting the initialization leaves the site measure $\nu$ under-specified!
  - **Repair:** Insert into Step 2–3 (`:218-220`) the exact `S0-Audit` drop-in (`notes/phase43/s0-audit-banks-automata-cm-sol.md:77-79`): *"Any finitely many preperiod terms (including any with $Q_i(n) \le 0$, which yield an integral Laurent numerator at large $t$) contribute a single finite head residue $H_{\mathrm{pre}} \bmod d$ computed once using $\beta = b^{-1} \bmod d$. Initialize the periodic head table at its first periodic row with the actual accumulated head residue $H_{\mathrm{pre}}$ (equivalently, initialize each stream's periodic table at zero and add $H_{\mathrm{pre}} + y \bmod d$ once to the combined head); periodic extension toward smaller $m$ is used only for indexing."*

- **[Moderate M2.2] Misattribution of "Fano's inequality" in Step 7 (proof of Theorem A(d)).**
  - **Where:** `papers/candidate-i-qseries-automata-v2/paper.tex:232`.
  - **Issue:** *"Hence its Shannon entropy $H_L(N)$ satisfies $\limsup_N H_L(N) \le \log(d+1)$ (Fano's inequality)"*. That bound is **not** Fano's inequality (which bounds conditional entropy $H(X|Y)$ by error probability); it is simply **continuity of Shannon entropy** on the finite probability simplex $\Delta_{b^L}$ ($\lim_{N\to\infty} H_L(N) = H(\nu_L)$) combined with the **maximum-entropy / Jensen concavity bound** $H(\nu_L) \le \log|\operatorname{supp}(\nu_L)| \le \log(d+1)$.
  - **Repair:** Replace `satisfies $\limsup_N H_L(N)\le\log(d+1)$ (Fano's inequality)` with `satisfies $\lim_{N\to\infty} H_L(N) = H(\nu_L) \le \log(d+1)$ by continuity of Shannon entropy on the finite simplex $\Delta_{b^L}$ and the maximum-entropy bound on a support of size at most $d+1$`.

- **[Moderate M2.3] Missing prime-peeling order (and Wieferich-prime case) in Section 4 proof of Theorem D for composite denominators.**
  - **Where:** `papers/candidate-i-qseries-automata-v2/paper.tex:274` (Gauss sums paragraph).
  - **Issue:** For composite $d$ supported on primes of even binary order, applying drift reduction at a prime $p \ge 5$ requires $p \nmid m'$, where $m' = P/(o_0 p^j)$ is the extra period factor from the other prime powers dividing $d$; otherwise $p$ could divide the combined drift (e.g., at $d = 5\cdot 11$, $5 \mid \operatorname{ord}_{11}(2) = 10$, so peeling $5$ first fails, whereas peeling the **largest** prime $11$ first succeeds because $11 > 5 \implies 11 \nmid \operatorname{ord}_5(2)$!). Also, for a Wieferich prime $p$ with $v_p(2^{o_0}-1) = e \ge 2$, $\operatorname{ord}_{p^a}(2) = o_0 p^j$ has $j = \max(0, a-e) < a$ rather than $a-1$, which still gives $v_p(C_j) = j < a$ and removes $\min(a, e)$ factors of $p$ at once.
  - **Repair:** Add two sentences to `:274`: *"For composite $d$ supported on even-order primes, peel the largest prime factor $p \ge 5$ first: since every other prime $q \mid d$ satisfies $q < p$, we have $p \nmid \varphi(q^{a_q})$ and hence $p \nmid \operatorname{ord}_{d/p^a}(2)$, so the extra period multiplier $m'$ is coprime to $p$. Writing $\operatorname{ord}_{p^a}(2) = o_0 p^j$ with $0 \le j \le a-1$ (allowing $j < a-1$ at Wieferich primes), binomial lifting gives $C_j \equiv p C_{j-1} \pmod{p^{j+1}}$ for $p \ge 5$ (using $\sum_{k=0}^{p-1} k \equiv \sum_{k=0}^{p-1} k^2 \equiv 0 \pmod p$), hence $v_p(C_j) = j < a$, so drift reduction strictly lowers the $p$-adic valuation until only $1$ or a power of $3$ remains."*

- **[Minor m2.1]** `paper.tex:142` announces *"Statements are of **five** kinds"*, followed by a **four**-item bullet list (`Kernel-verified`, `Paper proof`, `Finite certificate`, `External input`). Change "five" to "four" (or add `Open` as the fifth bullet, matching Section 6).
- **[Minor m2.2]** `paper.tex:159`: typo *"Exact finite order of **simple** normality is not normality"* → *"Exact finite order of normality is not normality"*.
- **[Minor m2.3]** `papers/candidate-i-qseries-automata-v2/metadata.toml:15`: `barrier_ids = ["BA-124"]` omits `"BA-134"` (which records Theorem D and Theorem C(e)'s denominator-7 exclusion). Add `"BA-134"`.
- **[Minor m2.4]** `papers/candidate-i-qseries-automata-v2/submission/abstract.txt:3`: omits the Theorem D (`psi(1/2)/d`, `phi(-1/2)/d`) and Theorem C(c) (dilated Jacobi all-order) sentences that appear in `paper.tex:53-56` and `metadata.toml:33-36`. Align `abstract.txt` with `paper.tex`.
- **[Minor m2.5] Cross-track Wave IV note (not a defect of `fb6e64e`):** Parallel Phase 43 Wave I commit `251e15d` (`W1-EF-AutomataDiscrepancy-Gemini`) proved that $\phi(-1/2)/164365$ has exact binary normality order 2, affirmatively answering the composite-denominator question noted in `paper.tex:311` Remark 6.3(iii). If the owner integrates Wave I results before release, update Remark 6.3(iii) accordingly; also harmonize the TOML `[ai_disclosure.stages]` block in `ALPHAXIV_SETUP.md` with P3's format if desired.

---

## 3. Campaign IX P1 — Paper B (`papers/candidate-h-positive-partitions-v2/`, `fb6e64e`)

**Verdict: Revise before release.**  
Sections 1–6 and 8 (Fermat self-similarity, Fourier test, scalar bank proof for $d=1$, elementary bank proof for $S=A=1$, stage-partition construction & verification, lower bound, factorial impossibility, unfinished aggregate conservation) are mathematically clean and verified, `paper.pdf` (13 pp., SHA-256 `da31d26423d18d02f258652c2f39dd402a754f498d229e4464a6df5124e3c697`) compiles with zero warnings/overfulls, `independent_check.py` passes cleanly, and `ALPHAXIV_SETUP.md` covers all 17 §P5 items honestly.

However, **three substantive issues** require revision before release: (1) integrating the now-completed and `R1-Gemini`-verified `S0-Audit` (`c8d554b`), which both discharges the stale "pending audit" caveat on Breuillard–Varjú/Dobrowolski AND sharpens the elementary bank to a **PNT-free** $O((\log p)^{4S+3}(\log\log p)^2)$ ($O(N(\log N)^7(\log\log N)^2)$ scalar deadline); (2) discharging Gate G3 (headline theorems currently only outlined or deferred to `\cite{repo42}`); and (3) fixing a direct self-contradiction in `paper.tex:274`.

### Findings & Drop-In Repairs

- **[Critical C3.1] Integrate completed `S0-Audit` (`c8d554b`, verified `Sound` in `d0cc84b`): clear stale "pending audit" caveats AND upgrade elementary bank from $O(L^{4S+5}l^2)$ + PNT to PNT-free $O(L^{4S+3}l^2)$ (scalar $O(N(\log N)^7(\log\log N)^2)$).**
  - **Where:** `papers/candidate-h-positive-partitions-v2/paper.tex:48,51,54,62,70,78,80,97,107,161-175,197,224,237,287-288,300`; `LEDGER.md:7,13-16,20-21,54`; `VERIFICATION.md:70`; `PRIORITY_AND_READINESS.md:16-17,27,57`; `references.bib:82,93`; `submission/ALPHAXIV_SETUP.md:7,53,87,106`; `metadata.toml:26,32,42-43`.
  - **Issue:** Because `fb6e64e` branched from `428e434` before `c8d554b` merged, Paper B repeatedly declares `S0-Audit-Banks-CM-Automata-Sol` "pending" and treats its principal bound $N(\log N)^4(\log\log N)^{20}$ as *"effectively Conditional"*. In fact, `notes/phase43/s0-audit-banks-automata-cm-sol.md` §1.1–1.3 (`c8d554b`, audited `Sound` by `R1-Gemini` in `d0cc84b`) has already:
    1. Verified Breuillard–Varjú *Acta Math.* 223 (2019), Prop. 24 (pp. 220–221) and Dobrowolski *Acta Arith.* 34 (1979), Thm. 1 + p. 392 remark (pp. 391–392) against the primary sources — confirming the scalar specialization $M=m_1=D=1$, natural logs, inclusive $n+1$ sum, no GRH, no height restriction on $c$, and exact bibliographic details (which Paper B's `references.bib:73-94` already cites correctly, though its `note` fields still say "Primary text not consulted / pending").
    2. Proved a **strictly stronger, fully PNT-free elementary joint prime-power bank** at width $H = \lceil C_{S,A} L^{4S+3} l^2 \rceil$ (scalar $S = A = 1$: $H = O(L^7 l^2)$, giving elementary partition deadline **$M_N \ll N(\log N)^7(\log\log N)^2$**, tightening Paper B's current $N(\log N)^9(\log\log N)^2$ by two powers of $\log N$, and tightening Theorem E(a)/(c) exponents from $4S+5$ to $4S+3$, i.e. $\operatorname{Li}_3(2/3)$ exponent $17 \to 15$ and $\operatorname{Li}_4(3/4)$ exponent $21 \to 19$!). The replacement uses only elementary central-binomial Chebyshev bounds $\vartheta(x) \in [x/4, 4x]$ for $x \ge 2^{20}$ and a random-sign Hoeffding/$\cosh$ moment argument replacing the pointwise bound $|z_j| < Q/(2(r+1))$ by an energy bound $\mathcal{E} \le 1/[8\,\mathrm{bitlen}(8M_0)]$, eliminating **all** PNT dependence from Theorem C and the elementary half of Theorem A!
  - **Repair:**
    1. Update the `Honest gate` paragraph (`paper.tex:107`), `references.bib:82,93`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, and `ALPHAXIV_SETUP.md` to record that `S0-Audit` (`c8d554b`, cross-checked in `d0cc84b`) verified both primary texts (exact pages pp. 220–221 and pp. 391–392, plus Rosser–Schoenfeld (3.1)–(3.2), (3.8), (3.14) / Selberg 1949 for the fixed-ratio prime count), lifting the "pending AI primary-source audit" caveat while preserving the mandatory notice that AI primary-source verification is not independent human peer review.
    2. Replace Section 4 (`paper.tex:160-178`) with the complete 4-step PNT-free elementary proof from `notes/phase43/s0-audit-banks-automata-cm-sol.md:54-67` for **all** fixed $S, A \ge 1$ at width $\lceil C_{S,A} L^{4S+3} l^2 \rceil$, updating Theorem A ($N(\log N)^7(\log\log N)^2$, zero external analytic inputs), Theorem C ($\lceil C_{S,A} L^{4S+3} l^2 \rceil$), Theorem E(a)/(c) ($4S+3$, exponents $15$ and $19$), `metadata.toml`, `abstract.txt`, and `independent_check.py` (line checking `4s+5` → `4s+3`, or noting both). Rebuild `paper.pdf` on Hail and update SHA-256 everywhere.

- **[Critical C3.2] Gate G3 — Headline theorems (Theorem B residue-class bank, Theorem C general $(S,A)$, Theorem E(a)–(b), and doubled-log floor) are stated without complete proofs in the manuscript.**
  - **Where:** `papers/candidate-h-positive-partitions-v2/paper.tex:66,70,78-79,143,161,226,232,243` (also transparently flagged in `PRIORITY_AND_READINESS.md:59`, Gate G3).
  - **Issue:** A standalone preprint cannot state Theorem B's residue-class bank ($L^5 l^{20}$), Theorem C's general $(S, A)$ bank, and Theorem E(a)–(b) as main theorems while omitting their proofs ("is not reproduced", "Proof outline (the full argument is in \cite{repo42})").
  - **Repair:** Integrating `S0-Audit` §1.3 (from C3.1 above) immediately provides a complete, self-contained proof of Theorem C for **all** $(S, A)$ in ~1 page; integrating `S0-Audit` §1.2 (`notes/phase43/s0-audit-banks-automata-cm-sol.md:40,44`) supplies the complete 10-line proof of Theorem B's fixed-stride $m \equiv a \pmod d$ extension at width $\lceil L^5 l^{20} \rceil$. Expand the proof outlines of Theorems 7.1, 7.2, and the doubled-logarithm floor (`:226,232,243`) into full proofs (or move them to an appendix) so every theorem stated in Section 1 is proved in full inside `paper.tex`.

- **[Moderate M3.1] Direct self-contradiction in `Trade-offs and what is deferred` (`paper.tex:274`).**
  - **Where:** `papers/candidate-h-positive-partitions-v2/paper.tex:274`.
  - **Issue:** Line 274 reads: *"shows that the number of simultaneously open groups and the overlap multiplicity of groups **cannot be made bounded together with polylogarithmic deadline**; with a recursive marker construction **both can be kept at $2$ at deadline $N(\log N)^8(\log\log N)^{40}$** (GF-270, using Theorem~\ref{thm:B})."* These two halves of one sentence directly contradict each other! In `GF-270` / `BA-130` / `BA-131`, what cannot stay bounded at $M_N = N^{1+o(1)}$ is **group size $|G|$** (`BA-131(1)`), whereas keeping $\Omega(N) \le 2$ blocks only $o(N (\log_2 N)^2)$ (`BA-130`: $\limsup M_N / (N(\log_2 N)^2) \ge 1$), which is entirely compatible with the polylogarithmic deadline $N(\log N)^8(\log\log N)^{40}$.
  - **Repair:** Replace the offending clause in `paper.tex:274` with: *"shows that bounded group size $|G| \le r$ is incompatible with subpower deadlines $N^{1+o(1)}$ (`BA-131`), and keeping at most two open groups forces $\limsup M_N / (N(\log_2 N)^2) \ge 1$ (`BA-130`), ruling out $O(N\log N)$; nevertheless, a recursive marker construction keeps both the number of open groups and the reduced-support overlap multiplicity at $2$ with polylogarithmic deadline $N(\log N)^8(\log\log N)^{40}$ (GF-270, using Theorem~\ref{thm:B})."*

- **[Minor m3.1]** `paper.tex:131` (Lemma 2.3, Fourier test): typo `1/(V-1)` → `1/(|V|-1)` (matching `|V|-1` later in the same line and in the proof).
- **[Minor m3.2]** `papers/candidate-h-positive-partitions-v2/metadata.toml:15`: `barrier_ids = ["BA-109", "BA-119", "BA-120", "BA-121"]` omits `"BA-129"` (the doubled-log floor for BC-13/BC-24 stated at `paper.tex:243`). Add `"BA-129"`.
- **[Minor m3.3]** `paper.tex:150`: cite Kronecker's theorem explicitly when excluding bounded-degree measure-1 algebraic integers, matching `S0-Audit` line 32.
- **[Minor m3.4]** `paper.tex:109`: lists six evidence labels (omitting `Open`, which is used in Theorem D and Remark 6.1). Add `\evidence{Open}` to the list.

---

## 4. Campaign IX P3 — Paper E (`papers/candidate-k-multiplicative-lambert-sequel-v1/`, `975830e`)

**Verdict: Revise before release.**  
Paper E cleanly separates Paper VI's published theorem (`paper.tex:54-89`, zero self-plagiarism or duplication). The mathematical proofs of the finite toolkit (§2), sub-threshold width law (§3, Theorem 3.1), real-character exact constants & radix discontinuity (§4, Theorems A & B(i)–(ii)), the $2$-adic run barrier & run packing for even composite radices (§5, Lemmas 5.1–5.2, Theorem 5.3), moving-window gap (§6.1, Theorem 6.1), odd-order character disjunctivity (§7.1, Lemmas 7.1–7.2, Theorem 7.3 — including Steps 1 and 5, which were line-by-line verified and check out to exact constants including $5280 = 8 \cdot 2 \cdot 330$), additivity necessity (Proposition 7.5), single theta value (Proposition 8.1), and Euler's square (§8.3) are all **mathematically solid**. The PDF compiles cleanly (20 pp., SHA-256 `b114876c2945cdecb6ed10f6c8bfd5433b866821fe920ab2f90938a197cb4e65`), 15/15 Lean pins resolve, `independent_check.py` passes all checks, and `ALPHAXIV_SETUP.md` is thorough and honest.

However, one Critical structural gate (Gate G2, already flagged by the author) and four Moderate typesetting/citation/wording defects must be fixed before public release.

### Findings & Drop-In Repairs

- **[Critical C4.1] Gate G2 — Five headline results in Abstract & Main Theorems C–E are route-only (proofs omitted and deferred to repository notes).**
  - **Where:** `papers/candidate-k-multiplicative-lambert-sequel-v1/paper.tex:155-160` (`thm:almostall`, `thm:windowconst`), `:167-168` (`thm:oddwindows`), `:632-637` (`prop:barrier`), `:175-179` & `:654-668` (`thm:forms`).
  - **Issue:** These five theorems appear as headline Main Theorems in the abstract and Section 1.3, yet their body entries are `[Proof route]` sketches stating *"this paper does not reprove it in full"* / *"they were not rechecked line by line in this paper"*. As `PRIORITY_AND_READINESS.md:50,55` itself rightly concludes, a public preprint should not claim route-only theorems as Main Theorems.
  - **Repair:** Either (a) expand those five proofs in full (~10 pages) and verify the quoted numerical class-group factors (`1.362117`, `1.382286`, `1.531999`, `1.588879`) and $C_\eta$ in `independent_check.py`, **or** (b) scope Paper E to the completely proved core (Theorems A, B, C(i), D without windows, Proposition 7.5, Proposition 8.1, and §8.3 Euler's square), moving the route-only window/form/barrier results into a brief "Outlook and companion notes" remark (or a separate manuscript).

- **[Moderate M4.1] Seven unescaped `LL` macros typesetting as literal italic *$LL$* instead of `\LL` ($\log\log N$), plus broken `\widehat{\ }` and undefined `Z_t`.**
  - **Where:** `papers/candidate-k-multiplicative-lambert-sequel-v1/paper.tex:426, 427, 451, 454, 487, 502` (seven occurrences of `LL` missing the leading backslash for `\newcommand{\LL}{\log\log N}` defined on line 13); `:532` (`\widehat{\ } tail` renders an empty accent); `:502` (`\sum_{G_0} Z_t = o(S_c\lambda_N)` uses undefined symbol `Z_t`).
  - **Repair:**
    - Replace all 7 occurrences of bare `LL` in math mode (`:426, 427, 451, 454, 487`, and both on `:502`) with `\LL` (or `\log\log x` on `:451` if referring to $N$, check `:451` where `(LL)^{2\kappa}` is for $N$ so `\LL` is exact).
    - On `:532`, replace `\widehat{\ } tail` with `\widehat{P}_{N,H}` tail.
    - On `:502`, define $Z_n$ explicitly (e.g., *"let $Z_n$ be the number of $\eta$-near internal positions of source $n \in G_0$; then $\sum_{n\in G_0} Z_n = o(S_c \lambda_N)$"*).

- **[Moderate M4.2] Contradictory phrase "published preprint" in Theorem C(iii).**
  - **Where:** `papers/candidate-k-multiplicative-lambert-sequel-v1/paper.tex:158`.
  - **Issue:** Theorem C(iii) writes *"using one **published preprint**"*, contradicting the abstract (`:44`), Theorem 6.4 (`:567`), and Table 2 (`:710`), which accurately describe Matomäki–Radziwiłł II (`arXiv:2007.04290`) as an **unrefereed preprint**.
  - **Repair:** Change `published preprint` to `unrefereed preprint` on `paper.tex:158`.

- **[Moderate M4.3] Placeholder descriptive titles, missing first name, stale Paper X status, and moving-branch `main` URLs in `references.bib`.**
  - **Where:** `papers/candidate-k-multiplicative-lambert-sequel-v1/references.bib:158-203`.
  - **Issue:**
    1. `Hooley94` (`:174-179`), `TZ` (`:191-196`), and `Khale` (`:198-203`) carry admitted placeholder descriptive titles, and `Khale` omits the author's first name (`Tanmay Khale`).
    2. `PaperX` (`:166-172`) describes Paper X as *"unreleased candidate draft"*, whereas `papers/alphaxiv-records.toml:29-32` shows Paper X is already released (`manuscripts-v2.0.0`) and live on alphaXiv (`https://www.alphaxiv.org/abs/2611.arithmetic-of-extreme-discrepancy`).
    3. Both `PaperVI` (`:163`) and `PaperX` (`:171`) point to `/tree/main/papers/...`, directly violating `submission/ALPHAXIV_SETUP.md` item 13 (*"Do not link to `main` or a moving branch"*).
  - **Repair:** Verify actual titles/journal metadata for `Hooley94`, `TZ`, and `Khale` (and add `Khale, Tanmay`) before release (Gate G3); update `PaperX` note to cite its live alphaXiv record `2611.arithmetic-of-extreme-discrepancy` and `manuscripts-v2.0.0`; replace `/tree/main/` URLs in `PaperVI` and `PaperX` with pinned commit or release-tag URLs (`manuscripts-v2.0.0` or commit hash).

- **[Moderate M4.4] Commit-pin nuance in `ALPHAXIV_SETUP.md` item 13 for `independent_check.py`.**
  - **Where:** `papers/candidate-k-multiplicative-lambert-sequel-v1/submission/ALPHAXIV_SETUP.md:31`.
  - **Issue:** Item 13 says *"Pin every link to `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (Lean sources `NormalityChecker/`; `independent_check.py`; pinned notes of Phases 21–26)."* However, `independent_check.py` did not exist at `20df915` — it was added in Phase 43 (`975830e`).
  - **Repair:** Pin `NormalityChecker/` and the Phases 21–26 notes to `20df915…`, and pin `paper.tex`, `LEDGER.md`, `VERIFICATION.md`, and `independent_check.py` to `<MERGE_COMMIT>` (matching the pattern in Paper A/B's `ALPHAXIV_SETUP.md`).

- **[Minor m4.1]** `paper.tex:703` (Table 2, External inputs): `\cref{lem:moment,lem:conc,lem:val}, \cref{thm:windowgap}, \cref{lem:val}` cites `\cref{lem:val}` twice. Remove the duplicate.
- **[Minor m4.2]** Notation drift between `\chi_4` (`paper.tex:38,109,128,130`) and `\chi_{-4}` (`:567,626,629`) for the same nonprincipal character mod 4. Standardize on one notation throughout.
- **[Minor m4.3]** Re-run `pdflatex` on Hail after fixing M4.1–M4.3 and refresh the PDF SHA-256 in `VERIFICATION.md` and `ALPHAXIV_SETUP.md`.

---

## 5. Campaign IX P3 — Paper VII v2 (`papers/07-synthetic-expansions-v2/`, `8906743`)

**Verdict: Sound with repairs.**  
The Phase 43 completion of Paper VII v2 is clean and faithful: 48-page Hail-compiled `paper.pdf` with verified SHA-256 `309dddb605ff766a941a75f7fc5b9061ea4971e3405737467512c21077684f4f`, 0 undefined references/citations, 0 BibTeX warnings, 0 overfull boxes, stale `ProtectedPole` comment removed (`paper.tex:13`), Crossref volume/issue/page metadata added to `DEKKM` and `Ghidelli20`, 31/31 Lean pins resolving, all five finite-check scripts independently re-run and passing (`exit 0`), and `submission/ALPHAXIV_SETUP.md` accurately configured as `new_version_of = "https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy"` (matching `papers/alphaxiv-records.toml:25-27`, strictly preventing a duplicate record).

Two Moderate metadata/stale-status inconsistencies should be cleaned up before release.

### Findings & Drop-In Repairs

- **[Moderate M5.1] Pre-split `registry_ids` (`GF-10`, `GF-15`) leaked into `metadata.toml`, while `VERIFICATION.md` and `LEDGER.md` still claim Phase 23 (`GF-33`) is unregistered.**
  - **Where:** `papers/07-synthetic-expansions-v2/metadata.toml:15` vs `VERIFICATION.md:83-84` and `LEDGER.md:65, 78, 89`.
  - **Issue:** `metadata.toml:15` lists `"GF-10"` and `"GF-15"` (copied from pre-split `CHANGES.md:63`), but both `GF-10` (universal all-prime polynomial normality) and `GF-15` (denser all-prime polynomial schedules) were moved to **Paper XII** in the 27 November split (and correctly dropped from `VERIFICATION.md:83`). Conversely, `metadata.toml:15` properly includes `"GF-33"` (irrationality of $C_s(2)^2$ and multivariate rates), yet `VERIFICATION.md:84` and `LEDGER.md:78, 89` still state that the Phase 23 material has *"no registry entry yet"*.
  - **Repair:** Remove `"GF-10"` and `"GF-15"` from `metadata.toml:15` (noting in the comment that `GF-25` and `GF-33` are shared with Paper XII for the short-orbit/multivariate/irrational-square halves only), and update `VERIFICATION.md:84` and `LEDGER.md:78, 89` to cite `[GF-33](../../docs/results.md#gf-33)` for the Phase 23 material.

- **[Moderate M5.2] Stale contradictory status blocks left intact at the top of `CHANGES.md` and in `VERIFICATION.md` / `LEDGER.md`.**
  - **Where:** `papers/07-synthetic-expansions-v2/CHANGES.md:5, 63`; `VERIFICATION.md:86-91`; `LEDGER.md:116`.
  - **Issue:**
    1. The prominent top callout box of `CHANGES.md:5` still asserts *"The current draft has not been typeset (`pdflatex` is unavailable)"*, and `:63` says *"Not yet produced for this directory: `paper.pdf`, `metadata.toml`, `submission/`"*, directly contradicting the 3 December completion block at `:162-169`.
    2. `VERIFICATION.md:86-91` still asserts *"`scripts/phase23_nonlinear_short_orbits.py` is untracked"* and *"`scripts/phase22_short_orbits.py` has its Audit 2 repair ... as an uncommitted working-tree change"*, contradicting `:150` (and `LEDGER.md:116` vs `:119`).
  - **Repair:** Update the top callout box of `CHANGES.md:5` to reflect the 3 December Hail-typeset 48-page PDF (marking `:63` as historical/superseded), and mark `VERIFICATION.md:86-91` and `LEDGER.md:116` as resolved (both scripts are tracked and committed).

- **[Minor m5.1]** In `VERIFICATION.md:151`, clarify that `portal.py check` and `check_release.py --require-all` already pass on the current candidate state and only need re-running after the owner's manifest/registry registration.

---

## 6. Campaign IX P3 — §P2 Additional Manuscripts Note (`notes/phase43/p2-additional-manuscripts-sonnet.md`, `03a711d`)

**Verdict: Sound.**  
The planning note is well-calibrated, evidence-disciplined, and independently verified across all five manuscript items:
- **Paper II v2.0 (§1):** SHA-256 `e95d55e42b0b463cec0e3508faa19c158fc10bd60b710d97bc18b88f7551f1f3` independently verified against `papers/02-localized-normality-v2/paper.pdf`; recommendation to post in the second batch (without using it to bypass gated primary-batch candidates) is sound.
- **Candidate G1 (§2):** Now that Candidate I v2 (`fb6e64e`) exists, §2.3's conditional boundary table matches Candidate I v2 (`paper.tex:307-309`, Remark 6.2 & `LEDGER.md:29`) **100%**: I v2 owns `GF-272`'s multi-clock algorithm, degree-$2^r$ spectrum, and unary theta exclusions, while G1 keeps the explicit $5/12 + \sqrt3/72$ evaluation and Euler-derivative odd-prime-power head machinery.
- **Kempner–Mahler standalone (§3):** Independently verified the Pocklington primality proof for $d = 6446\cdot 3^{1000} + 1$ ($481$ digits, $d-1 = 2\cdot 11\cdot 293\cdot 3^{1000}$, $F = 3^{1000} > \sqrt{d}$, $3^{d-1} \equiv 1 \pmod d$, $\gcd(3^{(d-1)/3}-1, d) = 1$, $3$ primitive mod $d$, $v_3(d-1) = 1000$). The standalone recommendation, evidence separation, and gates are solid.
- **Paper I v3 (§4):** Accurately states the proven set $\{3,\dots,120\} \cup \{128, 129, 130\}$ plus the 16 $ep^r$ and 4 new infinite families (`GF-241`, `GF-260`, `GF-276`), separates `Kernel-verified` (v2 core) from `Lean-supported paper proof` / `Paper proof` + `Finite certificate` (new certificates), correctly routes mixed-product bounds to Paper VIII, and drafts an honest, non-conceding Manai (`arXiv:2508.09319`) citation.
- **Paper X sequel (§5):** Correctly confirms a distinct paper (not `new_version_of` X), separates $d_b(x,y) = \operatorname{Dim}_{\mathrm{FS}}(x-y)$ (kernel $D_b$) from Paper X's $1 - D_N(x-y)$ (kernel $K_b \subsetneq D_b$), and flags the unrefereed Bergelson–Downarowicz input (`arXiv:2506.12929`, Thm 3.12).

### Finding & Drop-In Repair

- **[Minor m6.1] Outdated parenthetical on `GF-256`'s registry title.**
  - **Where:** `notes/phase43/p2-additional-manuscripts-sonnet.md:47`.
  - **Issue:** Line 47 writes *"(registry title of `GF-256` still says 'even-order family'; outside this task's scope to edit)"*. In `docs/registry/GF.toml`, the title of `GF-256` already reads *"a binary simply normal family that fails order two"*.
  - **Repair:** Remove that outdated parenthetical in `notes/phase43/p2-additional-manuscripts-sonnet.md:47`, and optionally note in §2.3 that Candidate I v2 (`fb6e64e`) has now confirmed the `GF-272` absorption boundary.

---

## 7. Prioritized Repair Order for Wave II/IV Integration

1. **Paper B (`candidate-h-positive-partitions-v2`) — Critical/Moderate:** Integrate `S0-Audit` §1.1–1.3 (lift stale "pending" caveats; upgrade elementary bank to PNT-free $O(L^{4S+3}l^2)$ and scalar deadline to $O(N(\log N)^7(\log\log N)^2)$; add complete fixed-stride and general-$(S,A)$ proofs + expand §7 outlines to close Gate G3), fix the `paper.tex:274` self-contradiction, rebuild on Hail, refresh SHA-256.
2. **Paper E (`candidate-k-multiplicative-lambert-sequel-v1`) — Critical/Moderate:** Resolve Gate G2 (expand or rescope the 5 route-only headline results), fix the 7 bare `LL` tokens + `\widehat{\ }` + undefined `Z_t`, change "published preprint" → "unrefereed preprint" (`:158`), replace placeholder BibTeX titles and `/tree/main/` URLs (`references.bib`), update `PaperX` citation to its live alphaXiv record, fix `ALPHAXIV_SETUP.md` item 13 pin, rebuild on Hail.
3. **Paper A (`candidate-i-qseries-automata-v2`) — Critical/Moderate:** Reconcile Theorem E vs Theorem 5.2 (integrate `S0-Audit` §2.1 joint-law extension or narrow Theorem E), add `S0-Audit` §2.1 preperiod head-residue initialization to Section 2, replace "Fano's inequality" (`:232`) with continuity + maximum-entropy support bound, add largest-prime peeling order & Wieferich note to Section 4 (`:274`), fix minor typos and `metadata.toml`/`abstract.txt`, rebuild on Hail.
4. **Glossary (`docs/data/glossary.toml`) — Moderate:** Fix `discrepancy` (`class = "standard"`), `rauzy-deterministic-numbers` class, `finite-state-dimension` (normalized by $\log b$; lower $\dim_{\mathrm{FS}} = 1$), `zero-orbit-subgroup` ($\operatorname{Fix}_b = \mathbb{Z}/(b-1)$), minor formatting/JS edge cases, regenerate `docs/glossary.md`.
5. **Paper VII v2 (`07-synthetic-expansions-v2`) — Moderate:** Remove `GF-10`/`GF-15` from `metadata.toml:15`, cite `GF-33` in `VERIFICATION.md`/`LEDGER.md`, and remove stale "not typeset" / "untracked scripts" blocks from `CHANGES.md:5,63`, `VERIFICATION.md:86-91`, and `LEDGER.md:116`.
6. **§P2 Note (`p2-additional-manuscripts-sonnet.md`) — Minor:** Remove the outdated `GF-256` title parenthetical (`:47`).

*Cross-provider AI review is not independent human peer review.*
