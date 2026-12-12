# Phase 61 Literature, Novelty, alphaXiv-Policy, and X-Identity Referee Report — Candidate S

- **Referee Role:** `W1-L-LitNoveltyReferee` (`gemini-4-neon`, `xhigh`)
- **Manuscript Audited:** Candidate S (*The gap from maximal discrepancy for the radix orbits of $\pi$ and $\log 2$*)
- **Audit Date:** 2026-12-11
- **Repository Baseline:** Branch `research/phase-61-classical-digit-distribution`, Phase 60 receipt `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`, Phase 60 math commit `dc66de084ebdd7c1cdebc60345387cb59e72e637`
- **Preliminary Literature & Priority Verdict:** **`Revise framing`** (see Section 5)

> **Evidence & Peer-Review Disclaimer.** This document is a cross-provider AI literature, priority, policy, and identity audit. **Cross-provider AI review is not independent human peer review.** Throughout this report, evidence categories are strictly separated (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). No permanent benchmark status (`BC-01`…`BC-50`) is promoted or modified.

---

## Executive Summary

1. **Repository & Preprint Overlap (Section 1):**
   - None of the four distinct December 2026 preprints inspected (including the textually identical Hexagon/arXiv mirrors of Yu's two papers) — Y.-K. Yu (`hexagon:2612.00356v3` / `arXiv:2612.06532v1`, `arXiv:2612.11441v1` / `hexagon:2612.00506v1`), S. Krisman (`hexagon:2612.00426v1`, `hexagon:2612.00577v1`) — contains an exact-text occurrence of `discrepancy`, $D_N(x; b)$, or $1 - D_N(x; b)$ in the versions searched (0 hits across all 240,683 extracted characters).
   - However, two major December 5–7 preprints — **Yu `arXiv:2612.11441` (Theorems 1.1 & 1.6, §§6.1–6.4, pp. 19–22)** and **Yu `github.com/YinkaiYu/math` Paper 05 (Theorem 1.4)** — plus **Krisman `hexagon:2612.00577v1` (Theorem 1.1 & §6)** directly supersede the Dec 3–4 smooth-denominator papers and establish the closest checked external non-normality barriers under two-sided Ridout bounds. Neither `2612.11441` nor `2612.00577v1` is cited yet in `docs/results.md`.
   - **Bibliographic erratum flagged:** `GF-501` (`docs/registry/GF.toml:7416,7424`) cites Bugeaud–Evertse Corollary 5.2 as *(2009), Acta Arith. 136*; the verified journal reference (`arXiv:0709.1560`, `Zbl 1236.11062`) is *Acta Arith.* **133** (2008), no. 3, 221–250. Candidate S must use the corrected 2008 citation.
2. **External Literature & Adversarial Novelty Tests (Section 2):**
   - **(H1) Not subsumed by any checked source:** Within the checked literature, no older packing lemma makes $R_N(x; b) := N(1 - D_N(x; b))/(\log N)^2 \to +\infty$ an immediate corollary of $\mu_b = 1$ / smooth-denominator exponent $1$. We prove explicitly that the displayed scalar estimates from digit-change counts (`Rivoal 2008`, `Bugeaud 2007`, `Bugeaud–Evertse 2008`, `Kaneko 2012`), lag-1 $L^1$ displacement bounds (`GF-495`), and **LeVeque (1965) / Kuipers–Niederreiter Thm 2.4** (`Zbl 0136.33901`) all lose a **full factor of $\log N$** on geometric predecessor tails (stopping at $O(J/N)$), while the standard length-independent **Erdős–Turán (1948)** harmonic bound is identically vacuous near $D_N = 1$. Moreover, while $\mu_b(x) = 1$ across *every* integer base already yields all fixed-support $S$-smooth bounds (`GF-441`), a pure-power bound in a single target base $b \ge 3$ alone can fail to force $R_N \to \infty$ (shown by an explicit base-3 counterexample).
   - **(H2) Not subsumed by any checked source (with mandatory framing contrast):** Within the checked literature, no prior extreme-nonnormality or singular-measure construction implies **all-prefix** $D_N(y; b) \to 1$, $R_N(y; b) \to +\infty$ (for all $b \ge 2$), and $R_N(y; b) = o(G(N))$ alongside $\mu(y) = 2$ and smooth/Ridout bounds (proved in Candidate S's kernel-verified sharpness theorem `Phase61DiscrepancySharpness.lean` for bases $2$ and $16$, and extended as a `Paper proof` in `W1-P1` to full two-sided Ridout bounds and every fixed power-of-two base $b = 2^k$, $k \ge 1$, on the same draw, leaving non-power-of-two upper concentration open for that measure). Because $K_b := \{y : D_N(y; b) \to 1\}$ has **Hausdorff dimension $0$**, every positive-dimension subset or positive-lower-dimension measure framework (KLW 2004, PV 2005, DFSU 2018, Yu Paper 05 Thm 1.4) is barred from landing in $K_b$ on a positive-dimension or positive-measure set. Baire-category constructions (Olsen 2003/2004, Stylianou 2020/2021) intersect the residual Liouville set generically ($\mu = \infty$) and have $D^- = 0$. Yu `2612.11441` Thm 1.6 satisfies two-sided Ridout across all bases simultaneously, but its empirical measures hit the uniform Bernoulli measure (giving $D^- = 0, D^+ = 1$ and $R_N \sim N/(\log N)^2$ along that subsequence, failing all-prefix $D_N \to 1$ and $R_N = o(G(N))$ for slow $G$ such as $\log N$); even a modified fixed-base zero-word version of Yu's deterministic $1/j$ schedule forces almost-sure stage-end blow-up $R_N \gg N(\log\log N)/(\log N)^3$ (or $N^{3/4}/(\log N)^2$ without alignment). Conversely, Candidate S must candidly highlight the trade-off: our kernel-verified sharpness witness covers bases $2$ and $16$ (and the `W1-P1` `Paper proof` covers all power-of-two bases $2^k$, leaving other bases open for the upper rate), whereas Yu's barriers hold across all bases simultaneously. We also add **Becher–Bugeaud–Lew Deveali (`arXiv:2612.09007`, Thms 1–2)** to the scoped comparison table.
   - **Access limits recorded honestly:** MathSciNet (`mathscinet.ams.org`) is paywalled/inaccessible here; `zbmath.org` HTML returned HTTP 403 while zbMATH Open REST API v1 (`api.zbmath.org`) returned full bibliographic records (with DFSU `Zbl 1453.11094` review text withheld by license). Global priority remains open.
3. **alphaXiv Policy Audit (Section 3):** Directly inspected `alphaxiv.org/docs/submission-policy` and `alphaxiv.org/docs/mcp`. Candidate S **must** be submitted to the **AI Track** with full stage-by-stage `ai_disclosure` (`idea`, `literature`, `experiments`, `analysis`, `writing` rated `'ai' | 'mixed' | 'human'` + 1–10 `tools` records). Screening is explicitly *not* peer review. No duplicate of Candidate S was found in the local records or public web checks conducted (Yu's Papers 01–02 are already live on alphaXiv's AI Track).
4. **X (Twitter) Handle Authentication (Section 4):**
   - **Yin-Kai Yu:** **Authenticated as `@yuyinkai`** (`https://x.com/yuyinkai`) via an author-controlled link chain (`ORCID 0009-0006-2589-2772` $\to$ `yykspace.com` $\to$ `github.com/YinkaiYu/math` README $\to$ Yu's alphaXiv paper pages carrying matching ORCID/GitHub/email metadata and author-curated X status link `2129974826253324539` $\to$ public X oEmbed match).
   - **Shawn Krisman:** **unauthenticated — retain plain name only (`Shawn Krisman`)**. No X handle appears on ORCID `0009-0000-8175-5322`, Hexagon contributor profile, preprints `2612.00426v1`/`2612.00577v1`, or GitHub `telaviv` (never conflate GitHub username `telaviv` with an X handle).
5. **Preliminary Novelty Verdict (Section 5):** **`Revise framing`** — both the shrinking-arc $\log N$-gaining packing theorem (kernel-verified in Lean 4.36.0) and the zero-dimensional all-prefix $D_N \to 1$, $R_N = o(G(N))$ sharpness barrier appear new within the sources and search terms checked (global priority remains open), provided five specific framing and citation revisions are applied prior to release.

---

## 1. Repository & Preprint Overlap Check

### 1.1 Internal Prior Art Timeline (`docs/registry/GF.toml`, `CC.toml`, `docs/atlas/barriers.toml`, `docs/results.md`)

All internal timestamps below were verified directly via `git log --diff-filter=A --format="%H %ai %s"` on `research/phase-61-classical-digit-distribution`:

| Internal ID | First-Appearance Commit & Date (Local `-0600`) | Registry / Source Location | Evidence Label & Lean Scope | Exact Mathematical Content & Relation to Candidate S |
| :--- | :--- | :--- | :--- | :--- |
| **`CC-04`** | Pre-Phase-13 baseline | `docs/registry/CC.toml:113` | `Kernel-verified` (3 Lean theorems) | Exact base-2 equivalence $D_\infty(x) < 1 \iff t(x) > 0$ (lower density of binary digit transitions), with sharp bound $D_\infty(x) \le \max(2/3, 1 - t(x))$ attained at $x = 1/3$. |
| **`CC-05`** | Pre-Phase-13 baseline | `docs/registry/CC.toml:141` | `Kernel-verified` (6 Lean theorems) | Unconditional base-2 logarithmic transition count $\lfloor \log_{34} N \rfloor - K$ for $\ln 2$ and finite gap $D_N(\ln 2) \le \max(7/8, 1 - (\lfloor \log_{34} N \rfloor - K)/N)$ (order $(\log N)/N$). |
| **`CC-19`** | `2969e132a04e` **2026-11-24 17:18** | `docs/registry/CC.toml:523`; `notes/phase13/logarithm-transitions.md`; `docs/results.md:384,7061` | `Kernel-verified` (3 Lean theorems in `Phase13`) + `Paper proof` eq. (1) | **Direct binary ancestor of Candidate S:** proves $1 - D_N(\ln 2; 2) \ge k^2/N$ ($k = \lfloor (\log_{68} N)/2 \rfloor$) in Lean by counting $k$ predecessors before transitions in $k$ disjoint shells; paper eq. (1) gives $\liminf N(1 - D_N(x; 2))/(\log N)^2 \ge 1/(\log 2 \log B)$ from window slope $B > 1$, specialized to $e$, $\ln 2$, $\pi$ via $\mu$-bounds (including $1/(\log 2)^2$ under $\mu = 2$). |
| **`GF-402`** | `70862985bbbf` **2026-12-04 11:23** | `docs/registry/GF.toml:5924`; `notes/phase46/s0-hexagon-preprints-audit-sol.md`; `docs/results.md:598,6275,11484` | `Paper proof` / `Conditional` on Krisman `2612.00426v1` | First internal Phase 46 audit of Krisman's Dec 4 preprint: proves two-tail wrap count $U_N / (\ln N)^2 \to \infty$ for $\ln 2$ from $\|2^n \ln 2\| > 2^{-\varepsilon n}$ (unwrapped shift slab count, not extreme interval discrepancy $D_N$). |
| **`GF-441`** | `70862985bbbf` **2026-12-04 11:23** | `docs/registry/GF.toml:6362`; `notes/phase46/s0-hexagon-preprints-audit-sol.md`; `docs/results.md:343,6264,11484` | `Paper proof` / `Conditional` on Yu `2612.00356` & Krisman `2612.00426v1` | Proves equivalence between $\mu_b(x) = 1$ for all $b \ge 2$ and eventual $q^{-1-\varepsilon}$ bounds on every fixed finite prime support $S$; deduces bounded-period run lengths $o(n)$ and superlogarithmic digit changes $C_b(N)/\log N \to \infty$ (not $(\log N)^2/N$ discrepancy). |
| **`GF-495`** | `6feb54b15bc8` **2026-12-07 15:53** | `docs/registry/GF.toml:7290`; `NormalityChecker/Phase55ClassicalRecurrence.lean`; `docs/results.md:641,11111` | `Kernel-verified` displacement lemma + `Paper proof` (with Zeilberger–Zudilin `External input`) | Kernel-verifies sharp $D_N(u) + A_{N,h}(u) \le 1$ (equality at $1/4$ in base 3, $N=3, h=1$) and return-to-$x$ scaling $A_{N,h}(cx) \ge \delta \Rightarrow D_N(x; b) \le 1 - \delta/c$; paper proves $\liminf N(1 - D_N(\pi; 16))/(\log N)^2 \ge 1/(\log 16 \log(711/100))$ via disjoint blocks preceding separated BBP rows. |
| **`GF-501`** | `b7123b76723c` **2026-12-07 22:08** | `docs/registry/GF.toml:7411`; `notes/phase56/w1-allbase-discrepancy-astra.md`; `NormalityChecker/Phase56ClassicalRecurrence.lean`; `docs/results.md:645,11176` | `Kernel-verified` packing engine (3 theorems, 0 external inputs) + `Paper proof` (with classical `External input`) | **Core all-base packing engine:** kernel-verifies `radix_gap_mass_of_wait`, `eventually_radix_gap_of_wait`, and `tendsto_radix_gap_of_all_waits` (if `RadixHitWait b x (1+\varepsilon) C` holds for all $\varepsilon > 0$, then $N(1-D_N(x;b))/(\log N)^2 \to +\infty$). Applies on paper to algebraic irrationals via Ridout (1957) ($\to +\infty$) and Bugeaud–Evertse Cor. 5.2 ($(\log N)^{5/2}/\sqrt{\log\log N}$), plus all-base finite-$\mu$ lower coefficients $1/(\log b \log \mu)$ for $e, \ln 2, \pi$. |
| **`GF-524`** | `dc66de084ebd` **2026-12-11 16:20** | `docs/registry/GF.toml:7950`; `NormalityChecker/Phase60AllRadixDiscrepancy.lean` (722 lines, 34 public theorems); `notes/phase60/w1-a-allradix-logpi-sol.md`; `docs/results.md:664,11471` | `Kernel-verified` parameterized bridge (0 external deps) + pinned `External input` Lean replays (`leanchecker`-verified) | **Positive main theorem of Candidate S:** formalizes nonhit-to-rational recurrence (`exists_radix_approx_of_nonhits`, strict $1/(b+1)$ threshold), fixed-cofactor & signed rational-affine adapters for `SmoothBound` and `LogSmoothBound` (matching upstream types `PiPower.prime_support_bound` and `MuBLog.StatementB` verbatim), giving $N(1-D_N(x;b))/(\log N)^2 \to +\infty$ for every $b \ge 2$ and every $x = u\pi + v$ or $u\log s + v$ ($u \ne 0, s > 0, s \ne 1$), plus superlogarithmic / proportional-window hits and base-4 $4/17$ folded-lag waits. Independently rebuilt & `leanchecker`-verified Krisman `7c531763` (Lean 4.34.1) and Yu `96ae451c` (Lean 4.36.0). |
| **`GF-528` / `BA-278`** | `dc66de084ebd` **2026-12-11 16:20** | `docs/registry/GF.toml:8060`; `docs/atlas/barriers.toml:4470`; `notes/phase60/w1-e-direct-pie-astra.md`; `notes/phase60/w2-ex-pi-ae-astra.md`; `docs/results.md:668,11537` | `Paper proof` + `Finite certificate` (replays) | **Sharpness ancestor of Candidate S:** constructs transcendental sparse control $y_8 = 3 + 8(y - 3)$ with $\mu(y_8) = 2$, satisfying all fixed-finite-support smooth-denominator bounds and all-radix $R_N(y_8; b) \to +\infty$, while simultaneously $D_N(y_8; 2) \to 1$ and $D_N(y_8; 16) \to 1$ with $1 - D_N = O((\log N)^3/N)$, proving that neither $\mu = 2$ nor fixed-support smooth bounds nor $R_N \to \infty$ forces $D^- < 1$ in base $2$ or $16$. |

**Two Repository Audit Findings (Action Items for Candidate S / Post-Phase-61 Housekeeping):**
1. **`docs/results.md` citation gap:** Searching `docs/results.md` confirms that `2612.00356` (lines 11477, 11482, 11543, 11546) and `2612.00426` (lines 11477, 11482, 11499) are cited, whereas **`2612.11441` (Yu Ridout) and `2612.00577` (Krisman denominator-form Ridout) appear 0 times**. Candidate S must cite both follow-ups (and Yu's Paper 05) from the outset.
2. **Bibliographic erratum in `GF-501` (`docs/registry/GF.toml:7416,7424`):** `GF-501` records *"Y. Bugeaud and J.-H. Evertse (2009), Acta Arith. 136, Corollary 5.2"*. Primary verification against `arXiv:0709.1560v1` and zbMATH Open (`Zbl 1236.11062`) confirms that *On two notions of complexity of algebraic numbers* (containing Corollary 5.2 and the $(\log n)^{3/2}(\log\log n)^{-1/2}$ digit-change bound) was published in ***Acta Arith.* 133 (2008), no. 3, 221–250**. (Bugeaud–Evertse 2009 is a distinct paper in *Ann. Sc. Norm. Super. Pisa* on approximation of complex algebraic numbers.) Candidate S must cite the verified 2008 / vol. 133 coordinates.

---

### 1.2 Primary-Text Inspection of December 2026 External Preprints

All four target preprints — plus both Hexagon and arXiv copies of Yu's first paper and Yu's broader 6-paper `github.com/YinkaiYu/math` collection — were fetched directly (HTTP 200), extracted cleanly to UTF-8 text, and inspected line by line.

#### (A) Yin-Kai Yu, *The base-$b$ irrationality exponent of $\pi$ is one*
- **Identifiers & Dates:** `hexagon:2612.00356v3` (Dec 3, 2026, 19 pp); `arXiv:2612.06532v1` (submitted Thu 3 Dec 2026 21:00:14 UTC, 19 pp); `alphaxiv:2612.pi-base-b-irrationality-exponent`; Lean 4.36.0 at `https://github.com/YinkaiYu/pi-base-b-irrationality-exponent` (pinned in Phase 60 at `96ae451c6e9d88c68289832334c981ebd6b1bf74`).
- **Textual Parity Check:** Full character-level diff between `hexagon:2612.00356v3` (45,873 chars) and `arXiv:2612.06532v1` (45,894 chars) confirms they are **textually identical** apart from the vertical margin stamp (`hexagon:2612.00356v3` vs. `arXiv:2612.06532v1 [math.NT] 3 Dec 2026`).
- **Results Verified:**
  - **Theorem 1.1:** $\mu_b(\pi) = 1$ for every $b \ge 2$ (all $p \in \mathbb{Z}$, unreduced permitted).
  - **Theorem 1.2:** For every finite set of primes $S$ and $\varepsilon > 0$, $|\pi - p/q| > q^{-1-\varepsilon}$ for all sufficiently large $S$-smooth $q$ and all $p \in \mathbb{Z}$.
  - **Corollary 1.3:** Greatest prime factor $P(q_k) \to \infty$ along continued-fraction convergents $p_k/q_k$ (and any sequence with $|\pi - p_k/q_k| \le q_k^{-1-\delta}$).
  - **Corollary 1.4:** (a) No constant block $d_{n+1} = \dots = d_{\lfloor (1+\varepsilon)n \rfloor}$ for large $n$; (b) digit changes $C_b(N)/\log N \to \infty$, hence $\#\{k \le N : d_k \ne d\}/\log N \to \infty$.
- **Discrepancy Overlap:** **Zero** mentions of `discrepancy`, `D_N`, `1 - D_N`, or circular-arc packing anywhere in the 19 pages. Corollary 1.4(b) gives only $C_b(N)/\log N \to \infty$, which falls a full factor of $\log N$ short of Candidate S's $N(1 - D_N(\pi; b))/(\log N)^2 \to +\infty$ (see §2.2).
- **Status:** Unrefereed AI-assisted preprint (`External input`; builds on OpenAI's Sep 24, 2026 separated-weight interpolation preprint `3344da5`, Lean 4.36.0 kernel-replayed in Phase 60).

#### (B) Shawn Krisman, *The base-$b$ irrationality exponent of the logarithm of a rational number is one*
- **Identifiers & Dates:** `hexagon:2612.00426v1` (Dec 4, 2026, 20 pp); Lean 4.34.1 at `https://github.com/telaviv/log-base-b-irrationality-exponent` (pinned in Phase 60 at `7c531763a45e8d40ad13b902afd3579614e035c6`).
- **Results Verified:**
  - **Theorem 1.1:** $\mu_b(\log r) = 1$ for every $r \in \mathbb{Q}_{>0} \setminus \{1\}$ and $b \ge 2$.
  - **Theorem 1.2:** For $x = u\log s + v$ ($s \in \mathbb{Q}_{>0} \setminus \{1\}, u \in \mathbb{Q} \setminus \{0\}, v \in \mathbb{Q}$, covering every nonzero rational linear combination of logs of positive rationals plus a rational shift), $|x - p/q| > q^{-1-\varepsilon}$ for all sufficiently large $S$-smooth $q$ and all $p \in \mathbb{Z}$.
  - **Corollaries 1.3–1.4:** Same continued-fraction $P(q_k) \to \infty$, no constant block of length $\varepsilon n$, and $C_b(N)/\log N \to \infty$ as Yu's Corollaries 1.3–1.4.
- **Discrepancy Overlap:** **Zero** mentions of `discrepancy`, `D_N`, or `1 - D_N` anywhere in the 20 pages.
- **Status:** Unrefereed AI-assisted preprint (explicitly declares Claude assistance and quotes moving-centre interpolation from Liu–Jiang–Zhang `arXiv:2610.10192v3`, formalized in Lean 4.34.1 via the AI-generated repo `r52367950-max/rational-log-irrationality` and independently rebuilt + `leanchecker`-verified at commit `7c531763` in Phase 60).

#### (C) Yin-Kai Yu, *Ridout's theorem for $\pi$* — **CRITICAL OVERLAP AUDIT**
- **Identifiers & Dates:** `hexagon:2612.00506v1` (Dec 5, 2026); `arXiv:2612.11441v1` (submitted Mon 7 Dec 2026 16:38:53 UTC, 24 pp); `alphaxiv:2612.ridout-theorem-for-pi`; Lean 4.36.0 at `https://github.com/YinkaiYu/pi-ridout-theorem` (64 modules, 37 exported declarations in `lean/Main.lean`, standard axioms only).
- **Results Verified (full primary-text read):**
  - **Theorem 1.1 (Two-sided Ridout for $\pi$):** For all finite prime sets $P, D$ (possibly overlapping) and $\varepsilon > 0$, there exists $Q = Q(P, D, \varepsilon)$ such that for all $q \ge Q$ and all $p \in \mathbb{Z} \setminus \{0\}$ (unreduced permitted),
    $$\left|\pi - \frac{p}{q}\right| > \frac{s_P(|p|)\, s_D(q)}{q^{2+\varepsilon}}, \qquad s_S(n) := \prod_{\ell \in S} \ell^{v_\ell(n)}.$$
    *(Strictly supersedes Yu `2612.06532` Thm 1.2, which is the special case $P = \emptyset, s_D(q) = q$, and OpenAI's $\mu(\pi) = 2$, which is $P = D = \emptyset$.)*
  - **Corollary 1.2:** $\lim_{j \to \infty} \log(s_P(|p_j|)s_D(q_j))/\log q_j = 0$ along simple continued-fraction convergents $p_j/q_j$ of $\pi$.
  - **Theorem 1.3:** For every $b \ge 2$, $\limsup_{k\to\infty} p_b(k)/k \ge \limsup_{k\to\infty} r_b(k)/k \ge 2$ (strictly exceeding what $\mu(\pi) = 2$ alone can force, since the Kmošek–Shallit number $\sum 2^{-2^m}$ has $\mu = 2$ yet $\limsup r_2(k)/k = 3/2$, $\limsup p_2(k)/k = 5/3$).
  - **Theorem 1.4 & Corollary 1.5:** Fifteen consecutive aligned length-$t$ digit blocks of $\pi$ starting at $i \le Ct$ take $\ge 3$ distinct values for large $t$; uniform superlogarithmic Hamming distance $\inf_v H_v(N)/\log N \to \infty$ from all two-template / binary $k$-uniform substitution sequences.
  - **Theorem 1.6 (Arithmetic bounds admit extreme non-normality, §§6.1–6.4):** For every countable $E \subset \mathbb{R}$, there exists a transcendental $x \in (0, 1) \setminus E$ satisfying:
    1. All two-sided Ridout inequalities $|x - p/q| > s_P(|p|) s_D(q) q^{-2-\varepsilon}$ for all finite prime sets $P, D$, $\varepsilon > 0$, $q \ge Q(x, P, D, \varepsilon)$, $p \ne 0$; AND
    2. For **every** integer base $b \ge 2$ simultaneously, the set of **subsequential** weak limit points of the empirical digit measures $\eta_{b,N}(x) = \frac{1}{N}\sum_{j=0}^{N-1} \delta_{T^j d_b(x)}$ equals the set of **all** $T$-invariant Borel probability measures on $\{0,\dots,b-1\}^{\mathbb{N}}$ (hence $\liminf = 0$ and $\limsup = 1$ for every digit frequency in every base).
  - **Exact Mechanism in §§6.1–6.4:**
    - *§6.1 (Changing-base Cantor measure $\lambda$):* Cycles infinitely over all pairs $(b_j, v_j)$ ($2 \le b_j \le j + 2$, $v_j$ a finite word over $\{0,\dots,b_j-1\}$). At stage $j$, given parent cell width $L$, aligns to a single $b$-adic cell of width $b^{-k} > L/(2b)$ ($k = \lceil \log_b(2/L) \rceil$) and executes $m = j^3(k + |v_j| + 1)$ subdivisions, branching freely into all $b$ digits whenever $j \mid t$ (density $1/j$ of free digits) and forcing $v_j$ cyclically otherwise.
    - *§6.2 (Lemma 6.1):* Along stage-$j$ prefixes $N = k + m$, the error from periodic measure $\nu_{v_j}$ is $\le (k + hm/j + h + |v_j|)/(k+m) \to 0$; periodic measures are weak-dense among all $T$-invariant laws.
    - *§6.3 (Lemma 6.2 — Two-scale measure decay):* For $Q = 2^u$, $r \in [1/(4Q^2), 2]$, $\delta = 4rQ^{-\varepsilon}$, and any $r$-separated set $Z$, $\lambda(\bigcup_{z\in Z} [z-\delta, z+\delta]) \le \exp(-c_\varepsilon u^{3/4})$ (because $J = O_\varepsilon(u^{1/4})$ stages precede level $f$, giving branching gain $\log(M_f/M_c) \ge \frac{1}{J}\log(w_c/w_f) - O(J\log J) \gg_\varepsilon u^{3/4}$).
    - *§6.4 (Prime-part center grouping):* Partitions violating fractions $p/q$ ($Q \le q < 2Q, |p| < 4Q$) into at most $(u+3)^{|P|+|D|}$ groups by $(g_P, g_D) = (s_P(|p|), s_D(q))$. Within one group, $g_P g_D \mid (pq' - p'q) \ne 0$ (even if $P \cap D \ne \emptyset$ or fractions are unreduced!), forcing separation $r = g_P g_D / (4Q^2)$ while the bad radius is $\le g_P g_D Q^{-2-\varepsilon} = 4rQ^{-\varepsilon}$. First Borel–Cantelli over $u \ge 1$ closes Theorem 1.6.
- **AI Declaration (§1.4, p. 7):** Explicitly discloses GPT-6.2 Astra (initial derivations + Lean 4.36.0) and Google Gemini (restructuring, paper proofs, bibliography, primary drafting), with author problem formulation and partial technical review.
- **Discrepancy Overlap:** **Zero** mentions of `discrepancy`, `D_N`, or `1 - D_N` anywhere in the 24 pages. However, **Theorem 1.6 is the single closest external competitor to Candidate S's sharpness / barrier theorem** and **must** be cited and rigorously differentiated (see §2.3).

#### (D) Shawn Krisman, *Ridout's theorem for logarithms of rational numbers: the denominator form*
- **Identifiers & Dates:** `hexagon:2612.00577v1` (Dec 6, 2026, 18 pp); Lean 4.34.1 at `https://github.com/telaviv/log-ridout-theorem` (commit `72f4253`, Mathlib `d13f23b`; §8 explicitly notes *"The formal proof has not been replayed in an independent kernel"*).
- **Results Verified (full primary-text read):**
  - **Theorem 1.1 (Denominator-form Ridout for logarithms):** For $x = u\log s + v$ ($s \in \mathbb{Q}_{>0}\setminus\{1\}, u \in \mathbb{Q}\setminus\{0\}, v \in \mathbb{Q}$), any finite prime set $D$, and $\varepsilon > 0$, there exists $Q(x, D, \varepsilon)$ such that $|x - p/q| > s_D(q)\, q^{-2-\varepsilon}$ for all $q \ge Q$ and all $p \in \mathbb{Z}$ (unreduced permitted). *(Strictly supersedes Krisman `2612.00426v1` Thm 1.2 and Liu–Jiang–Zhang `arXiv:2610.10192v3`.)*
  - **Corollaries 1.2 & 1.3(a)–(e):** $\log s_D(q_k)/\log q_k \to 0$ along convergents; $b^k \mid q \Rightarrow |x - p/q| > b^k q^{-2-\eta}$; $\limsup p_b(k)/k \ge \limsup r_b(k)/k \ge 2$; 15-block $\ge 3$-value obstruction and uniform superlogarithmic Hamming distance from two-template sequences; and (via Yu's Paper 03, not formalized in Krisman's Lean repo) $\liminf p_b(k)/k \ge 3$.
  - **§6 Numerator Obstruction (Propositions 6.1–6.2 & Remark 6.3, pp. 13–14):** Proves that Yu's numerator half **cannot** transfer by row decomposition to $\log r$: whereas $e^{2\pi i j} = 1$ makes Yu's $\pi$-matrix at $p = 0$ collapse to rank $\le M/K$, for $\log r$ the moving multiplicative centers $r^j$ keep the cleared matrix $E(0)$ at **full row rank** (Prop. 6.1), forcing $\kappa = 0$ in any polynomial-in-$p$ row decomposition of Yu's type (Prop. 6.2, "Wall F"; Remark 6.3 records heuristic "Wall S" and "Wall P"). The full two-sided (numerator) Ridout inequality for $\log r$ — equivalent to denominator Ridout for $1/\log r$ — is explicitly left **Open**.
- **Discrepancy Overlap:** **Zero** mentions of `discrepancy`, `D_N`, or `1 - D_N` anywhere in the 18 pages.
- **Relevance to Candidate S:** (i) Candidate S's positive theorem (`GF-524`) only needs fixed-support $S$-smooth denominators (already in `2612.00426v1` and subsumed by `2612.00577v1` Thm 1.1); (ii) Candidate S **must** note the asymmetry between $\pi$ (full two-sided Ridout claimed in Yu `2612.11441`) and $\log 2$ (denominator-form Ridout only in Krisman `2612.00577v1`; numerator form open!).

#### (E) Bonus Discovery: Yu's Full 6-Paper `github.com/YinkaiYu/math` Release (Dec 5–8, 2026)

During author authentication we discovered Yin-Kai Yu's consolidated six-paper Lean 4.36.0 repository `https://github.com/YinkaiYu/math` (announced on X on Dec 7, 2026). All four additional papers (03–06) were inspected for potential overlap:

| Yu Repo Paper | Title | Overlap Assessment for Candidate S |
| :--- | :--- | :--- |
| **Paper 03** (`03-complexity-repetition-dichotomy`) | *Separated words have complexity at least $3k$* | **Disjoint.** Combinatorics on words ($\liminf p_b(k)/k \ge 3$ from $b^k \mid q$ separation); no discrepancy bounds. |
| **Paper 04** (`04-uniform-vinogradov-multibase`) | *Polynomial Weyl sums up to degree $o(\sqrt{\log B})$* | **Orthogonal regime.** Mentions "square-root discrepancy", but averages over *varying* integer bases $b \in \{2,\dots,B\}$ in the short-orbit regime $N^2 \log(2N) = o(\log B)$. Completely disjoint from fixed-base $b$, $N \to \infty$ discrepancy $D_N(x; b)$ for $\pi$ or $\log 2$. |
| **Paper 05** (`05-bbp-interpolation-normality-barriers`) | *Can BBP equidistribution force normality?* (37 pp, Lean 4.36.0) | **DIRECT BARRIER COMPETITOR — MUST CITE & CONTRAST!** Theorem 1.4 constructs via a $(c,\beta)$-potential game a **Hausdorff-dimension-$1$** set $\mathcal{B}_{\mathrm{all}}^*$ of transcendental Mahler $S$-numbers (type $\le 3$) in $\operatorname{Bad}$ (hence $\mu = 2$) satisfying **all two-sided Ridout bounds** while simultaneously lying in $\mathrm{ND}_b$ (omitting explicit finite word $0^{M_b(m)-1}1$) in **every** base $b \ge 2$. However, omitting a length-$M_b$ word forces only $D^-(x; b) \ge b^{-M_b} > 0$, **NOT** $D_N(x; b) \to 1$ (which has $\dim_H = 0$, impossible for any potential-game / $\dim_H = 1$ set!). See §2.3. |
| **Paper 06** (`06-ergodic-optimization-cantor-gauss`) | *Ergodic optimization and radian Gauss sums on missing-digit Cantor sets* | **Disjoint.** Minimum trigonometric degree $b-1$ detecting a missing digit and radian Gauss sums on missing-digit Cantor sets. |

---

## 2. External Literature Search, Adversarial Novelty Tests, & Dated Comparison Table

### 2.1 Databases Queried and Explicit Access Limits

| Database / Source | Access Method & Status | Scope Covered | Explicit Limitations |
| :--- | :--- | :--- | :--- |
| **arXiv API** (`export.arxiv.org/api/query`) | HTTP 200 (full abstract/metadata search + direct PDF downloads) | Queries on `discrepancy` + `{b^n x}` / `1 - D_N` / `maximal discrepancy` / `Ridout` / `extremely non-normal` / `irrationality exponent`; direct PDFs for Yu (`2612.06532`, `2612.11441`), Bugeaud–Evertse (`0709.1560`), Bugeaud–Kim (`1510.00279`), Bugeaud–Kaneko–Kim (`2510.17177`), Stylianou (`2006.02202v2`), Pollington–Velani (`math/0401149`), DFSU Part I (`1504.04778`), Becher–Reimann–Slaman (`1601.00153`). | Does not index pre-1991 journal articles or non-arXiv monographs/papers. |
| **zbMATH Open REST API v1** (`api.zbmath.org/v1/document/_search`) | HTTP 200 JSON (open metadata + open review texts) | Verified exact Zbl IDs, publication venues, and review contents for Weyl (1916), Erdős–Turán (1948), Ridout (1957), LeVeque (1965), Kuipers–Niederreiter (1974), Pollington (1981), Levin (1999), Olsen (2003, 2004a, 2004b), BBCP (2004), KLW (2004), Pollington–Velani (2005), Adamczewski–Bugeaud (2007), Bugeaud (2007, 2008, 2012), Bugeaud–Evertse (2008), Rivoal (2008), Amou–Bugeaud (2010), Baek–Olsen (2010), Hyde et al. (2010), Färm (2011), Kaneko (2012), Becher–Reimann–Slaman (2018), DFSU (2018), Bugeaud–Kim (2019), Broderick–Fishman–Kleinbock (2019). Query `discrepancy Ridout` returned 0 hits (HTTP 404). | Web HTML interface (`zbmath.org`) returned HTTP 403; select publisher-restricted review texts (notably DFSU `Zbl 1453.11094`) are withheld in Open API due to conflicting licenses (handled by reading arXiv PDF `1504.04778` directly). |
| **OpenAlex API** (`api.openalex.org/works`) | HTTP 200 JSON (citation-graph search) | Forward-citation sweeps filtered by `"discrepancy"` across 10 seed works: Bugeaud–Evertse 2008 (0 hits), Rivoal 2008 (2 unrelated), BBCP 2004 (2), Bugeaud–Kim 2017/2019 (1 / 3), Pollington–Velani 2005 (2), Bugeaud–Durand 2016 (2), Olsen 2004 (3), Adamczewski–Bugeaud 2007 (7), Bugeaud 2008 Cantor (3), Bugeaud 2012 monograph (10). None bounds $1 - D_N$ from below via $\mu$ or $\mu_b$, and none constructs all-prefix $D_N \to 1$ with $R_N = o(G(N))$. | Keyword-filtered forward-citation coverage can miss papers that use non-standard terminology (e.g., "concentration in shrinking arcs" without the word "discrepancy") or non-English papers poorly indexed in OpenAlex. |
| **Primary Monographs & Preprint Servers** | Direct HTTP 200 full-text inspection | Bugeaud (2012) *Distribution Modulo One and Diophantine Approximation* (CUP, 318 pp — scanned every page mentioning `discrepancy` or `Olsen`, read §§1.3, 5.1–5.2, 7.1–7.2, 7.7–7.8, 8.4–8.5, Ch. 10); BBCP (2004) PDF; Hexagon (`2612.00356v3`, `2612.00426v1`, `2612.00577v1`); GitHub (`YinkaiYu/math`, `telaviv/*`). | Kuipers–Niederreiter (1974) and Drmota–Tichy (1997) full texts were checked via zbMATH reviews and Bugeaud (2012) cross-references rather than full book scans. |
| **MathSciNet** (`mathscinet.ams.org`) | **PAYWALLED / INACCESSIBLE** (SPA shell only; no institutional AMS subscription in this environment) | None (no paid AMS reviews or MathSciNet MR-citation-graph searches could be executed). | **Explicit gap for owner:** Full MathSciNet MR-review and citation sweep (especially Russian/Japanese/French journals and *Unif. Distrib. Theory* / *RIMS Kôkyûroku*) remains an unperformed human specialist check (see §2.5). |

---

### 2.2 Adversarial Novelty Test (H1): Does Any Older Packing Lemma Make $R_N(x; b) \to +\infty$ an Immediate Corollary?

**Hypothesis (H1):** *Does any older published discrepancy or packing lemma (Weyl, Erdős–Turán, LeVeque, Korobov, Kuipers–Niederreiter, Rivoal, Bugeaud–Evertse, Bugeaud 2012, etc.) make Candidate S's positive theorem*
$$\lim_{N \to \infty} R_N(x; b) = \lim_{N \to \infty} \frac{N\bigl(1 - D_N(x; b)\bigr)}{(\log N)^2} = +\infty \qquad (\forall b \ge 2)$$
*from smooth-denominator exponent $1$ an immediate corollary?*

**Verdict on (H1): NOT SUBSUMED BY ANY CHECKED SOURCE** — with exact structural proof of the $\log N$ gap for the displayed scalar discrepancy/digit-change estimates and an explicit accounting of internal prior art (`CC-19`, `GF-501`) and external-input status.

#### Proof that the Checked Classical Scalar Discrepancy & Digit-Change Estimates Stop at least a Full $\log N$ Factor Short

Consider a sequence $u_n = \{b^n x\}$ ($0 \le n < N$) clustered near a fixed point (say $0 \bmod 1$) except for $J$ well-separated "hit" indices $j_1 < \dots < j_J < N$ where $\|b^{j_i}(b-1)x\| \ge s_b = 1/(b+1)$. Smooth-denominator exponent $1$ (`SmoothBound` / `LogSmoothBound`) guarantees every-start waiting times $p \le j \le (1 + \varepsilon)p + C_\varepsilon$ for every $\varepsilon > 0$, yielding $J = \omega(\log N)$ separated hits (and nothing stronger without effective/quantitative Ridout, since $1 + \varepsilon$ can approach $1$ arbitrarily slowly). Prior to each hit $j_i$, the contracting map $\|b u\| \le b \|u\|$ produces $K$ predecessors $j_i - k$ ($0 \le k < K$) whose displacements decay geometrically as $\|b^{j_i - k}(b-1)x\| \ge s_b b^{-k}$. Note that the waiting condition alone gives lower bounds on lag displacements and hit counts, not upper bounds on predecessors' distances to a common center; the comparisons below evaluate what the displayed scalar estimates themselves deliver on such clustered-plus-geometric-tail orbits, and do not claim to exclude every conceivable Fourier or displacement argument.

1. **Digit-Change Counts (`Rivoal 2008`, `Bugeaud 2007`, `Bugeaud–Evertse 2008`, `Kaneko 2012`, `Bugeaud 2012 §8.4`, `Yu 2612.06532 Cor. 1.4(b)`, `Krisman 2612.00426v1 Cor. 1.4(b)`) and Lag-1 $L^1$ Displacement Bounds (`GF-495`):**
   - Counting digit changes alone yields $C_b(N) = \omega(\log N)$ (or $C_b(N) \gg (\log N)^{3/2}/\sqrt{\log\log N}$ for algebraic numbers via `Bugeaud–Evertse 2008` Thm 3.1 / Cor. 5.2).
   - Converting hits into discrepancy via the sharp $L^1$ lag-1 displacement inequality $N(1 - D_N) \ge \sum_{n=0}^{N-2} \|u_{n+1} - u_n\|$ (`GF-495`, sharp with constant $1$) evaluates a geometric predecessor tail as a **convergent geometric series** $\sum_{k=0}^{K-1} b^{-k} \le \frac{b}{b-1} = O(1)$, yielding at best $1 - D_N(x; b) \gg J/N = \omega((\log N)/N)$ — **missing an entire factor of $\log N$** relative to Candidate S's $\omega((\log N)^2/N)$.

2. **LeVeque's Inequality (1965, `Zbl 0136.33901`) & Kuipers–Niederreiter Theorem 2.4 — Exact Algebraic Obstruction for the Displayed $L^2$ Estimate:**
   - Kuipers–Niederreiter Theorem 2.4 (pp. 111, 116, refining LeVeque's 1965 star-discrepancy inequality to extreme discrepancy) gives the sharp Fourier-$L^2$ bound
     $$D_N \le \left(\frac{6}{\pi^2} \sum_{m=1}^{\infty} \frac{|A_N(m)|^2}{m^2}\right)^{1/3}, \qquad A_N(m) := \frac{1}{N}\sum_{n=0}^{N-1} e^{2\pi i m u_n}.$$
   - Applying the exact second Bernoulli polynomial Fourier identity $B_2(\{t\}) = \{t\}^2 - \{t\} + \frac{1}{6} = \frac{1}{\pi^2}\sum_{m=1}^\infty \frac{\cos(2\pi m t)}{m^2}$ and noting $\{t\}(1 - \{t\}) = \|t\|(1 - \|t\|)$ gives the **exact identity** (summing over ordered pairs $(r, s)$)
     $$\frac{6}{\pi^2} \sum_{m=1}^{\infty} \frac{|A_N(m)|^2}{m^2} = 1 - \frac{6}{N^2} \sum_{r, s = 0}^{N-1} \|u_r - u_s\|\bigl(1 - \|u_r - u_s\|\bigr).$$
   - Writing $\Delta_N := \frac{6}{N^2}\sum_{r,s} \|u_r - u_s\|(1 - \|u_r - u_s\|)$, for any cluster center $\alpha \in [0, 1)$ the triangle inequality $\|u_r - u_s\| \le \|u_r - \alpha\| + \|u_s - \alpha\|$ forces
     $$\Delta_N \le \frac{12}{N}\sum_{n=0}^{N-1} \|u_n - \alpha\|.$$
   - Whenever $\sum_{n=0}^{N-1} \|u_n - \alpha\| = O(J)$ (e.g., $J$ separated hits with geometric tails) and $J = o(N)$, the right-hand side is $1 - O(J/N)$ and supplies at best $1 - D_N \ge 1 - (1 - \Delta_N)^{1/3} = \frac{1}{3}\Delta_N + O(\Delta_N^2) = O(J/N)$, missing the $K \asymp \log N$ predecessor multiplier.

3. **Erdős–Turán Inequality (1948, `Zbl 0031.25402`, `Zbl 0032.01601`) — Vacuous Near $D_N = 1$ in Standard Length-Independent Harmonic Form:**
   - Erdős–Turán (1948, Part I Thm III / Part II) gives $D_N \le C\bigl(\frac{1}{M+1} + \sum_{m=1}^M \frac{|A_N(m)|}{m}\bigr)$ for an unspecified $C$; Kuipers–Niederreiter Theorem 2.5 (pp. 112–114) gives admissible constants $(6, 4/\pi)$ (and Montgomery's *Ten Lectures* gives $(1, 3)$), while Rivat–Tenenbaum establish the necessary lower bounds $c_1 \ge 1, c_2 \ge 2/\pi$ for any universal pair $D_N \le \frac{c_1}{M+1} + c_2 \sum_{m=1}^M \frac{|A_N(m)|}{m}$. Whenever $|A_N(m)| = 1 - o(1)$ for fixed $m$ (which holds whenever $D_N \to 1$), even $M = 1$ gives at least $\frac{1}{2} + \frac{2}{\pi} - o(1) \approx 1.1366 - o(1) > 1$, $M = 2$ exceeds $1$, and the first three harmonic terms alone exceed $1$ uniformly for all $M \ge 3$. Thus the standard length-independent harmonic Erdős–Turán estimate cannot prove $D_N < 1$ near $D_N = 1$ (without excluding length- or phase-sensitive refinements).

4. **Weyl (1916), Korobov / Levin (1979, 1999), Kuipers–Niederreiter (1974), Schmidt (1972), Bugeaud (2012):**
   - Weyl's criterion (`Zbl 46.0278.06`) is purely qualitative ($D_N \to 0$).
   - Kuipers–Niederreiter (`Zbl 0281.10001`), Korobov / Kano (`Zbl 0803.11041`), Levin (`Zbl 0947.11023`, constructing normal numbers with $D_N(\{b^n \xi\}) = O(N^{-1}(\log N)^2)$), and Bugeaud (2012, §1.3, §§5.1–5.2, Ch. 10) treat *small* discrepancy ($D_N \to 0$) or Schmidt's universal *lower* bound on $D_N$ ($D_N \ge \frac{\log N}{25 N}$ infinitely often), never lower bounds on the complementary gap $1 - D_N$ from Diophantine approximation exponents.

5. **Why Candidate S's Mechanism Genuinely Gains $\log N$ (and Why Single-Base $\mu_b(x) = 1$ Alone Does Not Suffice for $b \ge 3$):**
   - Candidate S's kernel-verified engine (`Phase56ClassicalRecurrence` + `Phase60AllRadixDiscrepancy`) exploits three non-classical ingredients simultaneously:
     1. **Exact circular-arc duality:** $N(1 - D_N) = \inf_I (N|I| + M(I))$ (converting $D_N$ into an $L^\infty$ shrinking-arc competition between arc length $|I|$ and exterior count $M(I)$).
     2. **Exponentially shrinking arc threshold $L_K = s_b b^{-(K+1)}$ ($K \sim \log_b N$):** Any arc $I$ of length $\le L_K$ containing a consecutive orbit pair forces $\|b^j(b-1)x\| \le b L_K$ for every $y_j \in I$, ejecting **all $K$ predecessors** $j_i - (K-1), \dots, j_i$ outside $I$ at **unit cost $1$ each** (not geometric weight $b^{-k}$!). Greedy $K$-step restarts yield $J \sim (\log N)/\log(1+\varepsilon)$ disjoint blocks of size $K \sim (\log N)/\log b$, producing $KJ \sim (\log N)^2 / (\log b \log(1+\varepsilon)) = \omega((\log N)^2)$.
     3. **The $b - 1$ cofactor for $b \ge 3$:** Unlike binary ($b = 2$, where $b - 1 = 1$), for every $b \ge 3$ the lag-1 orbit difference $y_{j+1} - y_j \equiv b^j(b-1)x \pmod 1$ asks for the radix bound on $(b-1)x$ (and rational-affine $u x + v$ introduces $|A|$). While $\mu_b(x) = 1$ across *every* integer base already implies all fixed-support $S$-smooth bounds (`GF-441`), a pure-power bound $\mu_b(x) = 1$ in the **target base $b \ge 3$ alone** does **not** suffice: for example, in base $3$, taking all digits $1$ except digit $2$ at $n_{i+1} = 2^{n_i}$ ($n_1 \ge 4$) keeps every tail in $[1/3, 8/9]$ (giving $\mu_3(x) = 1$), yet at $N = \lfloor n_{i+1}/2 \rfloor$ all tails $n_i, \dots, N-1$ lie within $O(3^{-N})$ of $1/2$, forcing $N(1 - D_N) \le n_i + O(N 3^{-N})$ and $R_N \to 0$ on these prefixes. Fixed-support $S$-smooth denominators ($S = \operatorname{primes}(b(b-1)|A|)$) cleanly supply the needed bound on $(b-1)x$.

**Important Scope Caveat on (H1):** While **external** literature does not preempt Candidate S's theorem, internally the packing mechanism evolved incrementally inside this repository (`CC-19` on 2026-11-24 for base $2$, `GF-501` on 2026-12-07 for all bases $b \ge 2$ from `RadixHitWait`, and `GF-524` on 2026-12-11 for the `SmoothBound`/`LogSmoothBound` bridge). Moreover, the specializations to $\pi$ and $\log 2$ are **strictly conditional** on unrefereed AI-assisted December 2026 external preprints (`Yu 2612.00356v3`/`2612.11441`, `Krisman 2612.00426v1`/`2612.00577v1`), whereas the unconditional published-input floor remains `GF-501`'s $\liminf R_N \ge 1/(\log b \log \mu)$ (and Ridout 1957 / Bugeaud–Evertse 2008 for algebraic irrationals).

---

### 2.3 Adversarial Novelty Test (H2): Does Any Existing Extreme-Nonnormality or Singular-Measure Construction Already Imply Our Sharpness Theorem?

**Hypothesis (H2):** *Does any existing extreme-nonnormality, Cantor-set, potential-game, or singular-measure construction (Olsen 2003/2004, Baek–Olsen 2010, Färm 2011, Stylianou 2020/2021, Kleinbock–Lindenstrauss–Weiss 2004, Pollington–Velani 2005, Das–Fishman–Simmons–Urbański 2018, Amou–Bugeaud 2010, Bugeaud 2008/2012, Pollington 1981, Becher–Reimann–Slaman 2018, Yu `2612.11441` Thm 1.6, or Yu Paper 05 Thm 1.4) already imply the existence of a transcendental number $y$ satisfying*
1. *$\mu(y) = 2$ and all fixed-support smooth-denominator (or full two-sided Ridout) bounds, AND*
2. ***all-prefix*** *$D_N(y; b) \to 1$ as $N \to \infty$ (i.e., $y \in K_b$, blocking even $D^-(y; b) < 1$), AND*
3. *$R_N(y; b) \to +\infty$ with **arbitrarily slow growth** $R_N(y; b) = o(G(N))$ for any prescribed $G(N) \to +\infty$?*

**Verdict on (H2): NOT SUBSUMED BY ANY CHECKED SOURCE** — by four independent mathematical obstructions, with **Yu `2612.11441` Thm 1.6**, **Yu Paper 05 Thm 1.4**, and **Becher–Bugeaud–Lew Deveali (`arXiv:2612.09007`, Thms 1–2)** identified as the closest checked comparisons requiring explicit side-by-side discussion in Candidate S.

#### Obstruction 1: The Zero-Hausdorff-Dimension Wall Blocks Positive-Dimension Subsets and Positive-Lower-Dimension Measures Inside $K_b$

Let $K_b := \{y \in \mathbb{R} : \lim_{N\to\infty} D_N(y; b) = 1\}$. If $y \in K_b$, then along every prefix $N$ there is an arc $I_N$ of length $o(1)$ containing $(1 - o(1))N$ orbit points $\{b^n y\}$, which forces the base-$b$ digit-transition density to vanish (so length-$n$ prefixes with $\le \epsilon n$ changes have cylinder-cover dimension tending to $0$ with $\epsilon$). Hence
$$\dim_H(K_b) = 0.$$
Consequently, no positive-dimensional subset can lie inside $K_b$, and no measure of positive lower Hausdorff dimension can assign positive mass to $K_b$ (without ruling out isolated exceptional points of a support):
- **Kleinbock–Lindenstrauss–Weiss (2004, `Zbl 1130.11039`):** Friendly measures satisfy doubling + decay conditions forcing positive lower Hausdorff dimension.
- **Pollington–Velani (2005, `Zbl 1084.11039`, `arXiv:math/0401149`):** Absolutely $\alpha$-friendly measures require $\alpha > 0$ (hence $\dim_H \ge \alpha > 0$) to prove $\mu(W_K(\psi)) = 0$.
- **Das–Fishman–Simmons–Urbański (2018, `Zbl 1453.11094`, `arXiv:1504.04778`):** Quasi-decaying measures have positive lower pointwise dimension on a full-measure set; cannot assign positive mass to $K_b$.
- **Potential games (`Broderick–Fishman–Kleinbock 2019`, `Zbl 1443.11144`; `Fishman–Simmons–Urbański 2018`; and Yu `YinkaiYu/math` Paper 05, Theorem 1.4):** Yu Paper 05 Thm 1.4 constructs via a $(c,\beta)$-potential game a **full Hausdorff dimension $1$** set $\mathcal{B}_{\mathrm{all}}^*$ of transcendental $\operatorname{Bad}$, two-sided Ridout numbers with simultaneous orbit non-density across all bases $b \ge 2$ (part 2 supplies uniform omitted words $0^{M_b(m)-1}1$ on subsets of dimension $\ge 1 - 1/m$, and part 3 supplies the full-dimensional Mahler $S$-type refinement with orbit non-density). Because $\dim_H(K_b) = 0$, a generic point of a positive-dimensional subset does **not** lie in $K_b$: omitting a length-$M_b$ cylinder guarantees only $D_N(x; b) \ge b^{-M_b}$ for all $N$ (hence $D^-(x; b) \ge b^{-M_b} > 0$), nowhere near all-prefix $D_N(x; b) \to 1$ or $R_N(x; b) = o(G(N))$.

#### Obstruction 2: Baire Category Constructions Fail Both Diophantine and All-Prefix Conditions

- **Olsen (2003 `Zbl 1040.28014`; 2004a `Zbl 1045.28002`; 2004b `Zbl 1128.11038`)**, **Baek–Olsen (2010 `Zbl 1234.11097`)**, **Hyde–Laschos–Olsen–Petrykiewicz–Shaw (2010 `Zbl 1226.11077`)**, **Stylianou (2020/2021 `arXiv:2006.02202v2`)**, and **Färm (2011 `Zbl 1217.37039`)** establish that extremely non-normal numbers (whose empirical digit-frequency vectors accumulate at the entire probability simplex $\Delta_b$, or all $T$-invariant measures across all block lengths) form a residual (comeager) set (with $\dim_H = 0, \dim_P = 1$ in Olsen/Stylianou; $\dim_H = 1$ for non-existent digit frequencies in Färm).
- These constructions fail Candidate S's sharpness requirements on **two independent counts**:
  1. **Diophantine failure:** Residuality yields *generic* Liouville membership via intersection with the residual Liouville set ($\mu(y) = \infty$), rather than furnishing a witness with $\mu(y) = 2$ and smooth/Ridout bounds.
  2. **All-prefix failure:** Because the uniform Bernoulli empirical limit (or uniform frequencies at every block length) lies in the accumulation set of Olsen's all-block empirical measures, every extremely non-normal number in Olsen's sense satisfies $D^-(y; b) = \liminf_{N\to\infty} D_N(y; b) = 0$ (along a subsequence it looks arbitrarily uniform!), directly failing $D_N(y; b) \to 1$. (Note: uniform *one-digit* frequencies alone do not force $D^- = 0$; all-block uniformity does.)

#### Obstruction 3: Classical Prescribed-Exponent, Effective-Dimension & Sparse-Support Constructions Miss Either $\mu_b = 1$/Ridout or $D_N \to 1$

- **Amou–Bugeaud (2010, `Zbl 1188.11037`; Bugeaud 2012, Thm 7.5):** Prescribes all base-$b$ exponents $v_b(\xi) = \mu_b(\xi) - 1$ simultaneously, but the triangle-inequality method requires $v_b \ge (1 + \sqrt{5})/2$ (hence $\mu_b \ge (3 + \sqrt{5})/2 \approx 2.618 > 1$ and $\mu \ge (3 + \sqrt{5})/2 > 2$), completely missing $\mu = 2$ and $\mu_b = 1$.
- **Pollington (1981, `Zbl 0479.10031`; Bugeaud 2012, Thm 7.27):** Shows absolutely non-normal numbers with irrationality exponent $\mu > 2$ have $\dim_H = 2/\mu$; strictly requires $\mu > 2$, gives no smooth/Ridout bounds, and does not achieve $D_N \to 1$ (since $\dim_H = 2/\mu > 0$).
- **Bugeaud (2008, `Zbl 1163.11056`; Bugeaud 2012, §7.6 Thm 7.22):** Elements of the middle-third Cantor set with prescribed $\mu$ achieve $\mu \in [(3+\sqrt{5})/2, \infty)$ (or $\mu = 2$ via KLW/PV on Cantor sets, which have $\dim_H = \log 2 / \log 3 > 0$, hence fail $D_N \to 1$ and give only $D^- \ge 1/3$).
- **Becher–Reimann–Slaman (2018, `Zbl 1448.11142`, `arXiv:1601.00153`):** Theorem 1 (prescribing $\mu$ and Hausdorff dimension $b \in [0, 2/\mu]$) at $b = 0$ is a single-point set without smooth/Ridout or digital-discrepancy control; Theorem 2 constructs $x$ with $\mu(x) = 2$ and effective Hausdorff dimension $\liminf_{m\to\infty} K(x \upharpoonright m)/m = 0$ (a **subsequential** Kolmogorov-complexity drop, giving neither all-prefix $D_N(x; b) \to 1$ nor smooth/Ridout bounds nor $R_N = o(G(N))$).
- **Becher–Bugeaud–Lew Deveali (`arXiv:2612.09007`, Theorems 1–2):** Constructs an adjacent zero-dimensional set with zeros off a fixed density-zero digit set, which gives all-prefix concentration at zero in the designated base while targeting normality in multiplicatively independent bases; it does not furnish Candidate S's combined Ridout/smooth-denominator inequalities and arbitrarily slow $R_N = o(G(N))$ sharpness statement.

#### Obstruction 4: Direct Head-to-Head Separation Against Yu `arXiv:2612.11441` Theorem 1.6 (§§6.1–6.4, pp. 19–22)

Yu's Theorem 1.6 (`arXiv:2612.11441`, Dec 5/7, 2026) is **the closest checked prior result**, combining **full two-sided Ridout bounds** (hence $\mu = 2$ and all $S$-smooth bounds) with a **zero-dimensional Cantor probability measure $\lambda$** supporting extreme digital pathology. Crucially, however, Yu's Theorem 1.6 does **NOT** imply Candidate S's sharpness theorem, for **two sharp mathematical reasons** (accompanied by one honest trade-off in Yu's favor):

1. **Strict Quantifier & Rate Gap Directly on Yu's Published Theorem 1.6:**
   - Yu's Lemma 6.1 forces the subsequential weak limit set of $\eta_{b,N}(x)$ to equal *all* $T$-invariant probability measures on $\{0,\dots,b-1\}^{\mathbb{N}}$, which includes the uniform Bernoulli measure $\mu_{\mathrm{unif}}$ and the point mass $\delta_0$.
   - Continuous radix evaluation sends $\mu_{\mathrm{unif}}$ to Lebesgue measure (where a finite grid plus endpoint error yields $D_N \to 0$) and $\delta_0$ to concentration near $0$ (giving $D_N \to 1$). Therefore every $x$ produced by Yu Theorem 1.6 satisfies
     $$D^-(x; b) = \liminf_{N\to\infty} D_N(x; b) = 0, \qquad D^+(x; b) = \limsup_{N\to\infty} D_N(x; b) = 1.$$
   - Such points show that two-sided Ridout bounds do not force $D^+(x; b) < 1$ (or normality), **but they do NOT block proving $D^-(x; b) < 1$** (indeed, Yu's points *satisfy* $D^-(x; b) = 0 < 1$!). Moreover, along the uniform subsequence $R_N(x; b) \sim N/(\log N)^2$, which directly excludes $R_N = o(G(N))$ for slow gauges such as $G(N) = \log N$. By contrast, an all-prefix witness $y \in K_b$ ($D_N(y; b) \to 1$, i.e., $D^-(y; b) = D^+(y; b) = 1$) proves the strictly stronger barrier that $\mu = 2$, Ridout bounds, and $R_N(y; b) \to \infty$ cannot even rule out maximal limiting discrepancy $D^-(y; b) = 1$.

2. **Rate Comparison on a Modified Fixed-Base Zero-Word Version of Yu's $1/j$ Schedule (Not Yu's Published Theorem):**
   - A skeptical referee might ask: *"What if one modifies Yu §6.1 by fixing a single base $b_j \equiv b$ and constant word $v_j \equiv 0$, keeping Yu's deterministic $1/j$ free-digit schedule?"*
   - At stage ends $N = n_J = k_J + m_J$ of that **modified fixed-base, zero-word construction**, the strong law puts digit $1$ in a positive fraction of the free slots (followed by forced zeros, separating cylinder `10` from a small arc around $0$):
     - **With alignment ($k_j = n_{j-1} + 1$, $m_j = j^3(k_j + 2)$):** $\log n_J \asymp J \log J$ with $\Theta(n_J/J)$ free slots, giving almost surely $R_N(y; b) \gg N \log\log N / (\log N)^3$ at stage ends.
     - **Without alignment (concatenated blocks of length $j^3$):** $\Theta(N^{3/4})$ free slots, giving almost surely $R_N(y; b) \gg N^{3/4}/(\log N)^2$ at stage ends.
     *(Neither modified schedule is Yu's published changing-base theorem; both are almost-sure stage-end calculations.)*
   - **Verified mechanism of Candidate S's sparse-spike construction (`Phase61DiscrepancySharpness.lean` & `W1-P1`):** Instead of deterministic free-digit slots, the Phase 60/61 product measure chooses one position independently from the middle half of each of $k_j \le \min(j, \lfloor \sqrt{G(2^{\lfloor j/2\rfloor})} \rfloor)$ cells in hexadecimal shell $[2^j, 2^{j+1})$. At denominator height $Q = 16^h$, conditioning outside the upper-half window $W_{h,m}$ leaves at least $t(h) \to \infty$ whole cells with at least $\sqrt{h}$ choices each, bounding the bad mass of each separated-center group by $h^{-t(h)/2}$, which is summable against the polynomial group count $(4h+8)^{|P|+|D|}$ while keeping the spike count small enough to yield all-prefix $1 - D_N(y; b) = O_k((\log N)^3/N)$ and $R_N(y; b) = O_k(1 + \sqrt{G(N)}) = o(G(N))$. `W1-P1` explicitly credits **Yu `2612.11441` §6.4** for prime-part center grouping $(s_P(|p|), s_D(q))$.

3. **Honest Trade-Off to Acknowledge Explicitly in Candidate S (Base Range):**
   - Yu's Theorem 1.6 (`2612.11441`) and Paper 05 Theorem 1.4 (`YinkaiYu/math`) achieve their non-normality conclusions in **all integer bases $b \ge 2$ simultaneously** (at the cost of giving only $D^- = 0, D^+ = 1$ or $D^- \ge b^{-M_b}$).
   - Candidate S's **Kernel-verified** sharpness witness (`Phase61DiscrepancySharpness.lean`) proves `SmoothBound` + transcendence + $\mu \le 2$ + all-radix lower divergence $R_N(y; b) \to +\infty$ ($\forall b \ge 2$), with all-prefix $D_N(y; b) \to 1$ and $R_N(y; b) = o(G(N))$ in **bases $2$ and $16$**. The Phase 61 **`Paper proof`** upgrade (`W1-P1`) proves full two-sided Ridout bounds and all-radix lower divergence on the same draw, with all-prefix $D_N(y; b) \to 1$ and $R_N(y; b) = o(G(N))$ in **every fixed power-of-two base $b = 2^k$ ($k \ge 1$)**, explicitly leaving non-power-of-two upper concentration open for this measure.
   - **Synergy note:** `W1-P1` explicitly adopts and credits **Yu `2612.11441` §6.4** for prime-part center grouping $(s_P(|p|), s_D(q))$ while proving the required uniform two-scale estimate directly for the Phase 60 spike measure.

---

### 2.4 Dated Literature Comparison Table (1916–2026)

| Date | Attribution & Verified Identifier | Theorem / Section | Hypotheses | Quantifiers & Bases | Exact Inequality / Conclusion | Gap vs. Candidate S |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1916** | H. Weyl, *Math. Ann.* 77, 313–352 (`Zbl 46.0278.06`) | Weyl's criterion | Arbitrary sequence $(x_n)$ | Qualitative ($N \to \infty$) | $D_N \to 0 \iff A_N(m) \to 0\ \forall m \ne 0$ | Qualitative only; no quantitative lower bound on $1 - D_N$. |
| **1948** | P. Erdős & P. Turán, *Indag. Math.* 10 (`Zbl 0031.25402`, `0032.01601`) | Main theorem | Arbitrary sequence $(x_n)$, any $M \ge 1$ | All $N \ge 1$ | $D_N \le C\bigl(\frac{1}{M+1} + \sum_{m=1}^M \frac{|A_N(m)|}{m}\bigr)$ | **Vacuous near $D_N = 1$** (RHS $> 1$ whenever $|A_N(m)| \to 1$, even for $M = 1$). |
| **1957–58** | D. Ridout, *Mathematika* 4 (1957), 125–131 (`Zbl 0079.27401`); 5 (1958), 40–48 | Main theorem | $\alpha$ real algebraic irrational; finite prime sets $P, D$ | Ineffective $q \ge Q(\alpha, P, D, \varepsilon)$ | $|\alpha - p/q| > s_P(|p|)s_D(q) q^{-2-\varepsilon}$ | Pure Diophantine bound; no discrepancy bound (serves as `External input` for algebraic specialization in `GF-501`). |
| **1965** | W. J. LeVeque, *Proc. Symp. Pure Math.* VIII, 22–30 (`Zbl 0136.33901`) | Theorem 1 | Arbitrary sequence $(x_n)$ | All $N \ge 1$ | $D_N \le \bigl(\frac{6}{\pi^2}\sum_{m=1}^\infty \frac{|A_N(m)|^2}{m^2}\bigr)^{1/3}$ | Exact Bernoulli identity shows $1 - \text{RHS} = O(N^{-1}\sum \|u_n - \alpha\|) = O(J/N)$; **provably loses a full $\log N$ factor** on geometric tails. |
| **1974** | L. Kuipers & H. Niederreiter, *Uniform Distribution of Sequences* (`Zbl 0281.10001`) | Ch. 2 (Erdős–Turán, LeVeque, Schmidt) | General / u.d. sequences | All $N$ / i.o. $N$ | Small-discrepancy upper bounds & Schmidt $D_N \ge c(\log N)/N$ i.o. | Studies $D_N \to 0$ and lower bounds on $D_N$, not lower bounds on $1 - D_N$ from $\mu$ or $\mu_b$. |
| **1981** | A. D. Pollington, *Pac. J. Math.* 95, 193–204 (`Zbl 0479.10031`; Bugeaud 2012 Thm 7.27) | Theorem 1 | Given $\mu > 2$ | All bases $b \ge 2$ | $\dim_H(\{\mu(x) \ge \mu\} \cap \text{abs. non-normal}) = 2/\mu$ | Requires $\mu > 2$, no smooth/Ridout bounds, $\dim_H > 0$ (cannot lie in $K_b$). |
| **1999** | M. B. Levin, *Acta Arith.* 88, 99–111 (`Zbl 0947.11023`; cf. Korobov/Kano `Zbl 0803.11041`) | Theorems 1–2 | Explicit normal-number constructions | Fixed $b \ge 2$ (and all $b$ in 1979) | $D_N(\{b^n \xi\}) = O(N^{-1}(\log N)^2)$ | Constructs low-discrepancy *normal* numbers ($D_N \to 0$), not gaps for classical constants or $D_N \to 1$ barriers. |
| **2003–04** | L. Olsen, *JLMS* 67 (2003) (`Zbl 1040.28014`); *Math. Proc. CPS* 136–137 (2004) (`Zbl 1045.28002`, `1128.11038`) | Main theorems (Baire category) | Generic $x \in [0, 1]$ | All bases $b \ge 2$, subsequential | Residual set has empirical limit set = all invariant measures ($\dim_H = 0, \dim_P = 1$) | Residual $\subset$ Liouville ($\mu = \infty$, fails $\mu = 2$ & Ridout) AND uniform measure is a limit point ($D^- = 0$, fails $D_N \to 1$). |
| **2004** | D. H. Bailey, J. M. Borwein, R. E. Crandall & C. Pomerance, *J. Théor. Nombres Bordeaux* 16 (`Zbl 1076.11045`) | Theorems 2.1, 7.1 | Algebraic irrational $\alpha$ of degree $d$ | Base $b = 2$ (all $N \ge N_0$) | $\#\{k \le N : d_k = 1\} \ge c N^{1/d}$ | Bit-count bound from algebraic norm/height (0 discrepancy mentions); fails for transcendental $\pi, \log 2$. |
| **2004** | D. Kleinbock, E. Lindenstrauss & B. Weiss, *Selecta Math.* 10 (`Zbl 1130.11039`) | Main theorem | Friendly measures $\mu$ | $\mu$-a.e. $x$ | $\mu$ is strongly extremal (a.e. $x$ not very well approximable) | Requires friendly measure ($\dim_H > 0$); structurally barred from $K_b$ ($\dim_H = 0$). |
| **2005** | A. D. Pollington & S. L. Velani, *Selecta Math.* 11 (`Zbl 1084.11039`, `arXiv:math/0401149`) | Theorem 1 | Absolutely $\alpha$-friendly measure $\mu$ ($\alpha > 0$) | $\mu$-a.e. $x$ | $\sum r^{\alpha(d+1)/d-1}\psi(r)^\alpha < \infty \Rightarrow \mu(W_K(\psi)) = 0$ | Requires $\alpha > 0$ ($\dim_H \ge \alpha > 0$); cannot support $K_b$ ($\dim_H = 0$). |
| **2007** | B. Adamczewski & Y. Bugeaud, *Ann. of Math.* 165 (`Zbl 1195.11094`) | Theorem 1.1 | Algebraic irrational $\alpha$ | Every $b \ge 2$ | $\lim_{n\to\infty} p(n, \alpha, b)/n = +\infty$ (not $b$-automatic) | Subword complexity of algebraic numbers via Subspace Theorem; no discrepancy or transcendental constants. |
| **2007–08** | Y. Bugeaud (*Rend. Sem. Mat. Padova* 118, `Zbl 1174.11007`); Y. Bugeaud & J.-H. Evertse, *Acta Arith.* **133** (2008), 221–250 (`arXiv:0709.1560`, `Zbl 1236.11062`) | Thm 3.1, Cor. 5.2 (note: misprinted as 2009 / vol. 136 in `GF-501`) | Algebraic irrational $\xi$ of degree $d$ | Every $b \ge 2$, all $n \ge n_0$ | $DC(n, \xi, b) \ge c(d)(\log n)^{3/2}(\log\log n)^{-1/2}$ | Counts digit changes only (0 discrepancy hits). Combined with `GF-501` packing yields $(\log N)^{5/2}/\sqrt{\log\log N}$ for algebraic $\xi$, not for $\pi, \log 2$. |
| **2008** | T. Rivoal, *J. Aust. Math. Soc.* 85, 95–111 (`Zbl 1234.11099`) | §§1, 7 | Irrational $x$ with $\mu_2(x)$ | Base $b = 2$ | Introduces $\mu_2(x)$; shows $\mu_2(x) = 1 \Rightarrow DC(N)/\log N \to \infty$ | Digit changes only (loses full $\log N$ factor for $1 - D_N$); $\mu_2(\pi)$ remained open. |
| **2010** | M. Amou & Y. Bugeaud, *J. Lond. Math. Soc.* 81, 297–316 (`Zbl 1188.11037`; Bugeaud 2012 Thm 7.5) | Theorem 1 / Thm 7.5 | Prescribed $v_b \ge (1+\sqrt{5})/2$ | All non-power bases $b$ simultaneously | Uncountably many $\xi$ with $v_b(\xi) = v_b$ | Requires $v_b \ge (1+\sqrt{5})/2$ ($\mu_b \ge (3+\sqrt{5})/2 > 1$); misses $\mu_b = 1$ and $\mu = 2$. |
| **2011–12** | D. Färm (`Zbl 1217.37039`); H. Kaneko (*Unif. Distrib. Theory* 7, `Zbl 1324.11050`); Y. Bugeaud (*CUP* 193, `Zbl 1260.11001`) | Färm Thm 1; Kaneko; Bugeaud §§1.3, 7–8 | Missing/oscillating frequencies; algebraic $DC(n)$ | All $b$ (Färm); fixed $b$ (Kaneko/Bugeaud) | Färm: $\dim_H(\text{no digit freq.}) = 1$; Kaneko: effective $DC(n)$ improvements | Färm has $\dim_H = 1$ (not $K_b$, no $\mu = 2$/Ridout); Kaneko/Bugeaud do not lower-bound $1 - D_N$. |
| **2018** | T. Das, L. Fishman, D. Simmons & M. Urbański, *Selecta Math.* 24 (`arXiv:1504.04778`, `Zbl 1453.11094`) | Main theorems (Part I) | Quasi-decaying measures | $\mu$-a.e. $x$ | Extremality & Khintchine convergence on quasi-decaying measures | Positive pointwise dimension; cannot support $K_b$ ($\dim_H = 0$). |
| **2018** | V. Becher, J. Reimann & T. A. Slaman, *Monatsh. Math.* 185 (`arXiv:1601.00153`, `Zbl 1448.11142`) | Theorems 1–2 | Given $\mu \ge 2$, $b \in [0, 2/\mu]$ | Binary / effective dimension | Thm 1: $\dim_H$-prescribed set; Thm 2: $\mu(x) = 2$ with $\liminf K(x\upharpoonright m)/m = 0$ | $b = 0$ is trivial singleton; Thm 2 gives subsequential effective dim $0$, NOT all-prefix $D_N \to 1$, smooth/Ridout, or $R_N = o(G(N))$. |
| **2017–25** | Y. Bugeaud & D. H. Kim (*Ann. SNS Pisa* 17, 2017; *Trans. AMS* 371, 2019, `Zbl 1409.68224`); Bugeaud–Kaneko–Kim (`arXiv:2510.17177`, 2025) | Complexity & repetition bounds | $\mu(x) = 2$ or $e, \log(1+1/a)$ | Every $b \ge 2$ | $\mu(x) = 2 \Rightarrow \limsup p_b(k)/k \ge 4/3$; Sturmian $r(n, x)$ bounds | Subword complexity & first repetition only (0 discrepancy hits); no $1 - D_N$ lower bound. |
| **2020–21** | A. Stylianou (`arXiv:2006.02202v2`) | Theorem 1.4, Cor. 1.6 | Any regular matrix $T$ | Fixed $b$ (countable intersection residual) | Residual set ($T$-averaged frequencies hit all $\Delta_b$, $\dim_H = 0, \dim_P = 1$) | Liouville ($\mu = \infty$) and $D^- = 0$; fails both $\mu = 2$/Ridout and all-prefix $D_N \to 1$. |
| **2026-12-03** | Y.-K. Yu, `hexagon:2612.00356v3` / `arXiv:2612.06532v1` (unrefereed AI-assisted, Lean 4.36.0) | Thms 1.1–1.2, Cors 1.3–1.4 | $\pi$ (uses OpenAI Sep 2026 interpolation) | Every $b \ge 2$, finite prime set $S$ | $\mu_b(\pi) = 1$; $S$-smooth $|\pi - p/q| > q^{-1-\varepsilon}$; $C_b(N)/\log N \to \infty$ | **0 discrepancy hits.** `External input` for Candidate S; digit changes alone stop at $\omega((\log N)/N)$. |
| **2026-12-04** | S. Krisman, `hexagon:2612.00426v1` (unrefereed AI-assisted, Lean 4.34.1) | Thms 1.1–1.2, Cors 1.3–1.4 | $u\log s + v$ (uses Liu–Jiang–Zhang Oct 2026) | Every $b \ge 2$, finite prime set $S$ | $\mu_b(\log r) = 1$; $S$-smooth $|x - p/q| > q^{-1-\varepsilon}$; $C_b(N)/\log N \to \infty$ | **0 discrepancy hits.** `External input` for Candidate S; digit changes alone stop at $\omega((\log N)/N)$. |
| **2026-12-05/07** | Y.-K. Yu, `hexagon:2612.00506v1` / `arXiv:2612.11441v1` (unrefereed AI-assisted, Lean 4.36.0) | **Thm 1.1, Thm 1.3–1.4, Thm 1.6 (§§6.1–6.4, pp. 19–22)** | $\pi$ (Thm 1.1); Cantor measure $\lambda$ (Thm 1.6) | All finite $P, D$; Thm 1.6 all bases $b \ge 2$ simultaneously | Two-sided Ridout for $\pi$; Thm 1.6: transcendental $x$ with full two-sided Ridout & subsequential limit set = all $T$-invariant laws | **0 discrepancy hits.** Closest checked barrier comparison, but Thm 1.6 gives $D^- = 0, D^+ = 1$ and $R_N \sim N/(\log N)^2$ along its uniform subsequence (failing all-prefix $D_N \to 1$ and $R_N = o(G(N))$ for slow $G$); a modified fixed-base zero-word version still gives a.s. stage-end $R_N \gg N\log\log N/(\log N)^3$ or $N^{3/4}/(\log N)^2$. |
| **2026-12-05/07** | Y.-K. Yu, `github.com/YinkaiYu/math` Paper 05 (unrefereed AI-assisted, Lean 4.36.0) | **Theorem 1.4 (parts 2 & 3)** | $(c, \beta)$-potential game | All bases $b \ge 2$ simultaneously | $\dim_H(\mathcal{B}_{\mathrm{all}}^*) = 1$: transcendental, $\operatorname{Bad}$, full two-sided Ridout, Mahler $S$-type $\le 3$, non-dense in every $b \ge 2$ (part 2 uniform omitted word $0^{M_b-1}1$) | Full $\dim_H = 1$ set cannot live in $K_b$ ($\dim_H = 0$); omitting a length-$M_b$ word gives only $D_N \ge b^{-M_b}$, not $D_N \to 1$. |
| **2026-12-06** | S. Krisman, `hexagon:2612.00577v1` (unrefereed AI-assisted, Lean 4.34.1) | Thm 1.1, Cor 1.3, **§6 Props 6.1–6.2** | $u\log s + v$, finite $D$ | All $b \ge 2$, denominator $D$-part only | $|x - p/q| > s_D(q) q^{-2-\varepsilon}$; proves Yu's numerator method hits rank wall $E(0)$ full rank | **0 discrepancy hits.** Supersedes `2612.00426v1`; confirms numerator Ridout for $\log r$ remains **Open**. |
| **2026-12** | V. Becher, Y. Bugeaud & J. Lew Deveali, `arXiv:2612.09007` | **Theorems 1–2** | Zero-dimensional fixed density-zero digit support | Designated base (concentration) vs. multiplicatively independent bases (normality) | All-prefix concentration at zero in the designated base alongside normality in multiplicatively independent bases | Targets multi-base normality; does not supply Candidate S's combined smooth/Ridout bounds and arbitrarily slow $R_N = o(G(N))$ sharpness statement. |
| **2026-11-24 to 12-11** | **This repository / Candidate S** (`CC-19`, `GF-501`, `GF-524`, `BA-278`, `Phase61DiscrepancySharpness`, `W1-P1`) | `Phase56ClassicalRecurrence`, `Phase60AllRadixDiscrepancy`, `Phase61DiscrepancySharpness`, `W1-P1` | `SmoothBound`/`LogSmoothBound` (pos.); sparse random spikes (sharp.) | Pos.: all $b \ge 2$, all $N \to \infty$; Sharp.: bases $2, 16$ (`Kernel-verified`) and all $b = 2^k$ (`W1-P1` `Paper proof`), all $N \to \infty$ | **Pos.:** $R_N(x; b) = N(1 - D_N(x; b))/(\log N)^2 \to +\infty$ (`Kernel-verified` bridge + Dec 2026 `External input`). **Sharp.:** transcendental $y$ with $\mu \le 2$ / $\mu = 2$, smooth/two-sided Ridout bounds, all-radix $R_N(y; b) \to +\infty$, **all-prefix** $D_N(y; b) \to 1$ and $R_N(y; b) = o(G(N))$ in bases $2, 16$ (and all $2^k$ in `W1-P1`). | **Apparently new within the sources and search terms checked** on both the $\log N$-gaining shrinking-arc packing bridge and the zero-dimensional all-prefix $D_N \to 1$, $R_N = o(G(N))$ barrier (global priority open). |

---

### 2.5 Remaining Human Specialist / MathSciNet Questions for the Owner

Because MathSciNet is paywalled here and AI audits cannot replace human domain experts, the owner should check the following six targeted items before final journal/external dissemination:

1. **MathSciNet citation sweep (paywalled gap):** Run MathSciNet citation searches on **Rivoal (2008, `MR2440587` / `Zbl 1234.11099`)**, **Bugeaud–Evertse (2008, `Zbl 1236.11062`)**, **Kaneko (2012, `Zbl 1324.11050`)**, **LeVeque (1965, `Zbl 0136.33901`)**, and **Olsen (2004, `Zbl 1128.11038`)**, plus subject-code searches in `11K38` (irregularities of distribution, discrepancy) $\cap$ `11J82` / `11K16`, to verify that no short note in *Unif. Distrib. Theory*, *Acta Arith.*, *Mat. Zametki*, or *RIMS Kôkyûroku* already contains the shrinking-arc $K$-step packing bound $N(1 - D_N) \gg (\log N)^2 / (\log b \log \mu)$.
2. **Independent human specialist audit of the December 2026 external leaves:** Although Yu (`96ae451c`, Lean 4.36.0) and Krisman (`7c531763`, Lean 4.34.1) were independently rebuilt and `leanchecker`-verified in Phase 60, both rest on unrefereed 2026 AI-assisted separated-weight interpolation libraries (OpenAI Sep 24, 2026; `r52367950-max/rational-log-irrationality`). Confirm that Candidate S's title, abstract, and Theorem statements visibly demarcate the **unconditional kernel-verified bridge** from the **unrefereed external inputs**.
3. **Choice of pinned external leaves for Candidate S:** Decide whether Candidate S pins only the `leanchecker`-replayed Dec 3–4 smooth-denominator papers (`2612.00356v3`/`2612.06532v1` and `2612.00426v1`) — citing `2612.11441` and `2612.00577v1` as stronger follow-ups — or also replays `2612.11441` and `2612.00577v1` (noting Krisman §8 explicitly states `72f4253` has not yet been replayed in an independent kernel).
4. **All-base simultaneous $D_N(y; b) \to 1$ under $\mu(y) = 2$ (open specialist question):** Ask a Diophantine/ergodic specialist whether there even *exists* an irrational $y$ with $\mu(y) < \infty$ (or two-sided Ridout) satisfying **all-prefix** $D_N(y; b) \to 1$ simultaneously in two multiplicatively independent bases $b_1, b_2$ (e.g. $2$ and $3$), in light of Furstenberg's $\times 2, \times 3$ philosophy and Hochman (2026) cited in Yu Paper 05 §1.1. Recording this as an explicit open question in Candidate S would strongly elevate the paper's framing.
5. **Exact attribution of prime-part grouping in the Phase 61 two-sided sharpness upgrade:** If `W1-P1` adopts the $(g_P, g_D)$ center-grouping reduction for two-sided Ridout bounds in the sparse-spike sharpness theorem, explicitly cite **Yu `arXiv:2612.11441` §6.4** (Dec 5/7, 2026) as the prior appearance of that grouping argument alongside our original sparse random-position middle-half cell spike mechanism (`BA-278`).
6. **Algebraic specialization cross-check:** Confirm whether Candidate S should include `GF-501`'s classical algebraic corollaries (Ridout 1957 $\Rightarrow R_N(\alpha; b) \to \infty$ and Bugeaud–Evertse 2008 Cor. 5.2 $\Rightarrow N(1 - D_N(\alpha; b))\sqrt{\log\log N}/(\log N)^{5/2} \ge c(d)/\log b$) as an unconditional published-input benchmark alongside $\pi$ and $\log 2$, ensuring the corrected **2008, *Acta Arith.* 133** reference is used.

---

## 3. AlphaXiv Submission Policy & Duplicate Check Audit

Direct primary-text inspection of **`https://www.alphaxiv.org/docs/submission-policy`** and **`https://www.alphaxiv.org/docs/mcp`** (fetched 2026-12-11, HTTP 200; cross-checked against `scripts/alphaxiv_publish.py` and `papers/alphaxiv-records.toml`) establishes the following exact rules:

### 3.1 Tracks and Mandatory AI Track Routing
- alphaXiv operates **two tracks** for directly published papers:
  1. **Human-written track:** AI assistance is allowed (editing, code, figures, proofs, literature search, experiments, substantial assistance), **NOT allowed** for *"Papers that are mostly AI generated. Submit these to the AI Track instead. This applies regardless of the quality of the underlying research. Even with sound experiments, the writing should be mostly your own."* Automated checks reject and redirect mostly-AI submissions from the Human-written track.
  2. **AI Track:** *"Fully AI-written papers are welcome as well as papers where the AI ran the experiments itself. We encourage authors to still review the results of their AI, though it is not strictly required and has no feasible enforcement mechanism."* Explicitly allows using AI to write up research efforts and autonomously upload research and revisions; prohibits non-academic papers and spam.
- **Compliance requirement for Candidate S:** Candidate S **MUST** be submitted to the **AI Track**.

### 3.2 Stage-by-Stage AI Disclosure (`publish_paper` MCP Schema)
From `https://www.alphaxiv.org/docs/mcp` (endpoint `https://api.alphaxiv.org/mcp/v1`, Streamable HTTP stateless JSON-RPC, MCP revision `2025-11-25`, auth via OAuth 2.1 or `Authorization: Bearer <key>`):
- Tool `get_upload_instructions` returns a PDF upload command (**50 MB max**) yielding `{"pdfId": "<UUID>"}`.
- Tool `publish_paper` publishes on **alphaXiv's AI Track** (waiting up to ~80 s for screening) with required parameter `ai_disclosure`:
  ```json
  {
    "stages": {
      "idea": "ai | mixed | human",
      "literature": "ai | mixed | human",
      "experiments": "ai | mixed | human",
      "analysis": "ai | mixed | human",
      "writing": "ai | mixed | human"
    },
    "tools": [
      {
        "model": "<model name>",
        "harness": "<agent harness or null for plain chat/API>",
        "contribution": "<concise contribution description>"
      }
    ]
  }
  ```
  - All 5 stage keys (`idea`, `literature`, `experiments`, `analysis`, `writing`) are **required**, each rated `'ai'`, `'mixed'`, or `'human'`.
  - `tools` accepts **1–10 entries** (may be empty *only* if all 5 stages are `'human'`).
  - Optional fields: `title` (1–500 chars), `abstract` (1–10,000 chars), `authors` (up to 100 strings; **`[]` explicitly permitted** for a paper with no human authors), `url_slug` (max 120 chars; ignored on revisions), `new_version_of` (URL or ID of submitter's own prior alphaXiv paper, keeping the same URL).
  - Return statuses: `"published"` (with URL), `"rejected"` (reason + message), `"in_review"`, `"editing"`, `"errored"`, or `"cancelled"`.
  - **Repository pipeline note (`scripts/alphaxiv_publish.py`):** Requires owner confirmation on `refs/remotes/origin/main` in `submission/alphaxiv.toml`, clean HEAD matching an approved release tag, matching `papers/SHA256SUMS`, and no existing record in `papers/alphaxiv-records.toml`.

### 3.3 Screening vs. Peer Review Wording (Verbatim Policy)
> *"Every submission is screened before it is published. Screening is not peer review. Screening only checks that a submission belongs on alphaXiv, not that its results are correct."*

Grounds for rejection during screening: (1) duplicating a paper already on alphaXiv (e.g. reuploading an arXiv paper), (2) submitting a mostly-AI-generated paper to the Human-written track, (3) non-academic/non-technical submissions, (4) spam, gibberish, promotional content, impersonation, or abuse.

### 3.4 Permitted Licenses, Versioning, Preservation & Withdrawal
- **Copyright & Mandatory Hosting License:** *"Authors keep the copyright to their papers. By publishing, you grant alphaXiv a non-exclusive, perpetual and irrevocable license to host, distribute and preserve the paper."*
- **Optional Creative Commons Licenses (per-version, irrevocable once set):**
  - `CC BY 4.0`, `CC BY-SA 4.0`, `CC BY-NC-SA 4.0`, `CC BY-NC-ND 4.0`, or `CC0 1.0`.
  - A new version may choose a different license.
  - **Operational detail (`scripts/alphaxiv_publish.py`):** Neither license nor subject category is an MCP `publish_paper` parameter; both are set in the alphaXiv web form.
- **Versions & Withdrawal:** Earlier versions remain permanently accessible so versioned citations remain stable; metadata corrections (title, authors, categories) update without creating a new version; withdrawal preserves the URL with title, authors, date, and withdrawal reason; long-term third-party archive transfer is committed if alphaXiv shuts down.

### 3.5 Existence / Duplicate Check on alphaXiv
- Checked `papers/alphaxiv-records.toml`: only four prior repository manuscripts are published on alphaXiv (all submitted manually via web form on **2026-11-26**):
  - Paper I: `https://www.alphaxiv.org/abs/2611.polynomial-images-of-stoneham-numbers`
  - Paper VI: `https://www.alphaxiv.org/abs/2611.disjunctive-nonnormal-multiplicative-lambert-series`
  - Paper VII: `https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy`
  - Paper X: `https://www.alphaxiv.org/abs/2611.arithmetic-of-extreme-discrepancy`
- Searched alphaXiv web index (`site:alphaxiv.org`) for Candidate S's title, `"gap from maximal discrepancy"`, and `"radix orbits of pi"`: **0 matches**.
- **Result:** **No duplicate of Candidate S was found in the local records or public web checks conducted.** For situational awareness, both of Yin-Kai Yu's papers (`2612.pi-base-b-irrationality-exponent` and `2612.ridout-theorem-for-pi`) are already live on alphaXiv.

---

## 4. X (Twitter) Handle Authentication for Yin-Kai Yu and Shawn Krisman

**Strict Authentication Standard:** Handles are authenticated *exclusively* through author-controlled home pages, ORCID records, institutional pages, or author-linked research profiles. GitHub usernames are **never** assumed to match X handles.

### 4.1 Yin-Kai Yu — **AUTHENTICATED: `@yuyinkai` (`https://x.com/yuyinkai`)**

Author-controlled public link chain (all URLs inspected directly on 2026-12-11; matches across self-listed public ORCID/homepage/GitHub/alphaXiv fields):

1. **ORCID Record (`https://orcid.org/0009-0006-2589-2772`):** Lists verified researcher URLs:
   - Personal homepage: `http://www.yykspace.com`
   - arXiv author page: `https://arxiv.org/a/yu_y_11.html`
   - Google Scholar: `https://scholar.google.com/citations?user=aXLBF_MAAAAJ&hl=en&oi=ao`
   - Bilibili / Zhihu profiles (no X link listed on ORCID itself).
2. **Author Homepage (`https://www.yykspace.com/en/index.html`) $\to$ Author GitHub Repository (`https://github.com/YinkaiYu/math`):**
   - `github.com/YinkaiYu` profile (`name: "Yin-Kai Yu (余荫铠)"`, `blog: "www.yykspace.com"`, `bio: "...PhD student in theoretical physics at IOP, CAS..."`; `twitter_username: null`).
   - `https://github.com/YinkaiYu/math/blob/main/README.md` (lines 38–39) explicitly links both alphaXiv editions:
     - `https://www.alphaxiv.org/abs/2612.pi-base-b-irrationality-exponent`
     - `https://www.alphaxiv.org/abs/2612.ridout-theorem-for-pi`
3. **Author-Submitted alphaXiv Paper Pages (both pages verified):**
   - Both pages are authored by alphaXiv researcher profile `https://www.alphaxiv.org/@yin-kai-yu-yu-yin-kai`, whose embedded metadata matches every canonical identifier verbatim:
     - `institution: "Institute of Physics CAS"`
     - `orcidId: "0009-0006-2589-2772"`
     - `githubUsername: "YinkaiYu"`
     - `publicEmail: "yuyinkai@iphy.ac.cn"`
     *(Note: the profile field `xUsername` is `""` — empty — so authentication does NOT come from an unverified profile bio field.)*
   - Both pages carry the author-curated paper resource entry alongside the author's own Zenodo/arXiv/GitHub links:
     - `label: "X"`, `url: "https://x.com/yuyinkai/status/2129974826253324539?a=uN4L8QYLf-QcHWPSkDw&s=46"`
4. **Public X oEmbed Verification (`https://publish.twitter.com/oembed?url=https://x.com/yuyinkai/status/2129974826253324539`, HTTP 200):**
   - `author_name`: `"Yin-Kai Yu (余荫铠)"`
   - `author_url`: `"https://x.com/yuyinkai"`
   - Date & content: December 7, 2026 — *"Are the digits of $\pi$ truly random? For centuries, almost nothing could be proved about them in any base. Building on OpenAI's recent breakthrough on $\pi$, I am releasing six papers on $\pi$'s digits—developed with GPT-6.2 Astra & Gemini 4 Neon, and verified in Lean 4."*

**Verdict for Yin-Kai Yu:** **Authenticated — `@yuyinkai` (`https://x.com/yuyinkai`).**

### 4.2 Shawn Krisman — **Unauthenticated — Retain Plain Name Only**

Complete negative-evidence audit log (inspected directly on 2026-12-11):

1. **ORCID Record (`https://orcid.org/0009-0000-8175-5322`):** `researcher-urls: []` (no website, social, or X links).
2. **Hexagon Contributor Profile (`https://hexagonmath.org/contributors/0009-0000-8175-5322`, HTTP 200):** Only external identity link is `https://orcid.org/0009-0000-8175-5322`; zero X/Twitter links.
3. **Preprint Full Texts (`hexagon:2612.00426v1`, `hexagon:2612.00577v1`):** List GitHub repositories `https://github.com/telaviv/log-base-b-irrationality-exponent` and `https://github.com/telaviv/log-ridout-theorem`; no homepage, email, or X handle.
4. **GitHub Profile (`https://github.com/telaviv`, API inspected):** `login: "telaviv"`, `name: "Shawn Krisman"`, `blog: ""`, `twitter_username: null`, `bio: null`, `social_accounts: []`.
5. **alphaXiv & Web Search:** No alphaXiv researcher profile found; web search for `"Shawn Krisman" x.com OR twitter` yields no author-controlled X account.

**Verdict for Shawn Krisman:** **unauthenticated — retain plain name only (`Shawn Krisman`).** Do **not** assume GitHub username `telaviv` is an X handle.

---

## 5. Preliminary Novelty Verdict

### Verdict: **`Revise framing`**

*(Based strictly on literature overlap, priority, and external-preprint positioning. Cross-provider AI literature audit — **not** independent human specialist peer review.)*

#### Why NOT `Hold`
Candidate S contains **two mathematically nontrivial contributions that appear new within the sources and search terms checked** (global priority remains open given the documented MathSciNet and coverage limits):
1. **The $\log N$-gaining shrinking-arc packing bridge (`GF-501` + `GF-524`):** Kernel-verified in Lean 4.36.0 (`NormalityChecker.Phase56ClassicalRecurrence` + `NormalityChecker.Phase60AllRadixDiscrepancy`, zero external dependencies in the bridge itself), gaining a full factor of $\log N$ over the displayed scalar estimates from digit-change counts, lag-1 $L^1$ displacements, and LeVeque / Kuipers–Niederreiter Thm 2.4, and resolving the $b \ge 3$ cofactor obstruction via fixed-support $S$-smooth denominators.
2. **The zero-dimensional all-prefix $D_N(y; b) \to 1$, $R_N(y; b) = o(G(N))$ sharpness barrier (`Phase61DiscrepancySharpness.lean` `Kernel-verified` in bases $2, 16$, and `W1-P1` `Paper proof` two-sided Ridout upgrade in every power-of-two base $b = 2^k$):** Strictly stronger in both quantifier (**all-prefix** $D_N \to 1$, blocking even $D^-(y; b) < 1$) and quantitative growth rate (**arbitrarily slow** $R_N = o(G(N))$) than Yu `2612.11441` Theorem 1.6 ($D^- = 0, D^+ = 1$ with $R_N \sim N/(\log N)^2$ along its uniform subsequence) and Yu Paper 05 Theorem 1.4 ($\dim_H = 1$, giving only $D_N \ge b^{-M_b}$).

#### Why `Revise framing` (Five Mandatory Revisions Before Release)
Releasing Candidate S framed solely against Yu `2612.00356v3` and Krisman `2612.00426v1` would invite immediate, justified referee pushback on priority and completeness. The following five framing revisions are required before release:

1. **Cite and contrast all December 5–7 follow-ups and adjacent zero-dimensional work explicitly:**
   - **Yu `arXiv:2612.11441v1` / `hexagon:2612.00506v1`:** Cite Theorem 1.1 (two-sided Ridout for $\pi$) and explicitly contrast Candidate S's sharpness theorem against **Theorem 1.6 (§§6.1–6.4, pp. 19–22)** on both the quantifier gap ($D^- = 0$ vs. all-prefix $D_N \to 1$) and the rate gap ($R_N \sim N/(\log N)^2$ along Yu's uniform subsequence vs. all-prefix $R_N = o(G(N))$). Credit §6.4 explicitly for prime-part center grouping $(s_P(|p|), s_D(q))$ in the `W1-P1` two-sided sharpness upgrade.
   - **Yu `github.com/YinkaiYu/math` Paper 05 (Theorem 1.4):** Cite and explain the $\dim_H(K_b) = 0$ obstruction distinguishing full-dimension non-density ($D_N \ge b^{-M_b}$) from zero-dimensional maximal limiting discrepancy ($D_N \to 1$).
   - **Krisman `hexagon:2612.00577v1`:** Cite Theorem 1.1 (denominator-form Ridout for $u\log s + v$) and **§6 (Propositions 6.1–6.2)** to state transparently that full two-sided (numerator) Ridout remains **Open** for $\log 2$, even though Candidate S's positive theorem uses only fixed-support $S$-smooth denominators (already present in `2612.00426v1`).
   - **Becher–Bugeaud–Lew Deveali (`arXiv:2612.09007`, Thms 1–2):** Include in the scoped literature comparison as an adjacent zero-dimensional all-prefix-concentration construction targeting multi-base normality rather than Ridout/smooth-bound sharpness.
2. **State the base-range trade-off candidly:** Explicitly note that Yu's barriers (Thm 1.6 and Paper 05 Thm 1.4) act across **all integer bases $b \ge 2$ simultaneously**, whereas Candidate S's kernel-verified all-prefix $D_N \to 1$ + $R_N = o(G(N))$ witness covers **bases $2$ and $16$** (and the `W1-P1` `Paper proof` covers **all power-of-two bases $2^k$**, with all-radix lower divergence $R_N \to +\infty$ for every $b \ge 2$ and non-power-of-two upper concentration explicitly open for this measure), posing simultaneous all-base $D_N(y; b) \to 1$ under $\mu(y) = 2$ as an explicit open problem.
3. **Make the unconditional-vs.-conditional boundary unmistakable in Title/Abstract/Introduction:** Clearly separate (i) the **unconditional `Kernel-verified`** Lean 4.36.0 bridge and its classical published-input specializations (Ridout 1957 / Bugeaud–Evertse 2008 for algebraic irrationals; Euler 1744 / Marcovecchio 2009 / Zeilberger–Zudilin 2020 for finite-$\mu$ lower coefficients $1/(\log b \log \mu)$) from (ii) the **unrefereed, AI-assisted December 2026 `External input` leaves** powering the $R_N \to +\infty$ divergence for $\pi$ and $\log 2$ (noting exact pinned commit replays and that `leanchecker` verification confirms formal soundness of the Lean statements, not independent human peer review).
4. **Correct the Bugeaud–Evertse bibliographic reference:** Cite **Y. Bugeaud and J.-H. Evertse, *On two notions of complexity of algebraic numbers*, *Acta Arith.* 133 (2008), no. 3, 221–250** (`arXiv:0709.1560`, `Zbl 1236.11062`), NOT *(2009), Acta Arith. 136* (and flag `GF-501` in `docs/registry/GF.toml` for post-Wave-I cleanup outside this referee's write scope).
5. **Follow alphaXiv AI Track & attribution hygiene:** Submit exclusively to the **alphaXiv AI Track** with complete stage-by-stage `ai_disclosure` (`idea`, `literature`, `experiments`, `analysis`, `writing` + `tools`), preserve alphaXiv's screening-is-not-peer-review caveat, and in any announcement/X outreach tag Yin-Kai Yu as **`@yuyinkai`** while referring to **Shawn Krisman by plain name only** (unauthenticated).
