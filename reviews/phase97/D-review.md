# Phase 97 Package D · Independent Cross-Family Adversarial Review

- **Reviewer:** Gemini Neon (independent cross-family reviewer, independent of Codex GPT-6.3 Astra)
- **Scope:** Phase 97 Package D (`notes/phase97/PrefixGame/BerkeleyAudit.md`, `notes/phase97/PrefixGame/README.md`, `notes/phase97/PrefixGame/verify.py`, `notes/phase97/PrefixGame/expected.txt`) against `docs/phase97-dispatch.md` (§ D) and `reviews/phase97/D0-blind.md`
- **Base commit verified:** `bc988954b9d0a6c2aac212d22b743e5d88965ea8` (`git rev-parse HEAD`)
- **Review disclaimer:** This is an independent cross-model adversarial review. **Cross-model review is not independent human peer review.** Finite certificate replays verify only the stated finite computations and do not machine-check the asymptotic proofs or determinacy arguments.

## Summary Verdicts and Finding Counts

| Component | Verdict | Blocker | Major | Minor |
|---|---|---:|---:|---:|
| D1 · Berkeley set-theory audit (`notes/phase97/PrefixGame/BerkeleyAudit.md`) | **ACCEPT** | 0 | 0 | 0 |
| D2 · Prefix-information game and list tradeoff (`notes/phase97/PrefixGame/README.md`) | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 3 |
| Finite certificate (`notes/phase97/PrefixGame/verify.py`, `expected.txt`) | **ACCEPT** | 0 | 0 | 0 |
| **Overall Package D** | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

No Blocker or Major findings were found; accordingly, no blocking resolution test is required. Three non-blocking Minor expository notes are documented below.

---

## 1. Hygiene, Base Pin, and File Integrity

All five files committed in `bc988954b9d0a6c2aac212d22b743e5d88965ea8` under `notes/phase97/PrefixGame/` were inspected in both the working tree and Git object store:

- `.gitattributes`: 19 bytes, `0` CR bytes (working tree and Git blob), zero local/host paths.
- `BerkeleyAudit.md`: 9,088 bytes, `0` CR bytes (working tree and Git blob), zero local/host paths.
- `README.md`: 29,883 bytes, `0` CR bytes (working tree and Git blob), zero local/host paths.
- `expected.txt`: 313 bytes, `0` CR bytes (working tree and Git blob), SHA-256 `a05de6edcaf38b8d2592907ebffa0b453a654ee4b49241ecd1613a632dacf07e`.
- `verify.py`: 6,808 bytes, `0` CR bytes (working tree and Git blob), zero local/host paths.

---

## 2. Audit of D1 (`notes/phase97/PrefixGame/BerkeleyAudit.md`)

**Verdict: ACCEPT** (0 Blocker / 0 Major / 0 Minor).

1. **Primary source verification (lines 7–25):** Live reads of all three public PDFs matched the recorded byte lengths, HTTP `Last-Modified` headers, printed dates, and SHA-256 digests exactly:
   - `https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf`: printed 28 Dec 2026 (p. 1), `Tue, 29 Dec 2026 03:10:09 GMT`, 380,331 bytes, SHA-256 `17fd4321ed9e91a99fad8a692cd6fb0c8f9fd7fa44a46cde23b69def5b3a2a57`.
   - `https://math.berkeley.edu/~goldberg/Papers/DetCon.pdf`: printed 26 Dec 2026 (p. 1), `Sun, 27 Dec 2026 02:28:16 GMT`, 263,842 bytes, SHA-256 `0145efa885d49fa7929600f94114c816322bccab3fa6098cbf39ccd52a58ab81`.
   - `https://math.berkeley.edu/~goldberg/Papers/AI_statement.pdf`: printed 27 Dec 2026 (p. 1), `Sun, 27 Dec 2026 20:52:08 GMT`, 96,910 bytes, SHA-256 `4bc4a54abc4bb5bff18f317357d4eee171c8b9d1c7b3993ea1a5818e3b74d18e`.
   - Unrefereed preprint status, open authorship notices, AI provenance statements (p. 19 of *CanonicalModel*, p. 10 of *DetCon*), and non-attribution of any theorem to the linking post are accurately stated.
2. **HOD conjecture vs. HOD hypothesis and model assumptions (lines 27–33):** Accurately distinguishes the HOD hypothesis (arbitrarily large regular cardinals not $\omega$-strongly measurable in HOD) from the HOD conjecture (derivability of the HOD hypothesis from ZFC + an extendible cardinal). Faithfully summarizes *CanonicalModel* pp. 2–5 and 17–18: ambient background ZFC + proper class of supercompacts; $\mathcal N$ losing AC while satisfying $\mathrm{AD}_{\mathbb R}$ and supercompactness of $\omega_1$; Theorem 3.7 (weak extender model, cover/approximation at extendible $\delta$); Theorem 3.9 and the authors' explicitly informal scope for Theorem 3.10; and Theorem 3.11 (§3.2, p. 18) assuming a **proper class of extendible cardinals**, transferring to $\mathcal N$, collapsing via Woodin's weakly homogeneous class iteration to $W \models \mathrm{ZFC}$, bounding $(\lambda^+)^{\mathrm{HOD}^W} < (\lambda^+)^{\mathcal N}$ via Propositions 3.12–3.13, applying the HOD dichotomy in $W$, and cutting $W$ at a supercompact above its first extendible to obtain a set model. Properly concludes that no unconditional ZFC refutation of the HOD hypothesis in $V$ follows.
3. **Nondeterministic strategies and higher determinacy (lines 35–38):** Faithfully summarizes *DetCon* (ZF + DC; nondeterministic strategies requiring every play and every allowed state resolution to win; TA conflicting with AC; Theorem 3.2 p. 4 with AD, quasi-club ultrafilter, and full elementarity of the generic ultrapower; §4 $\mathrm{TA}(X_I, X_{II})$ and $\mathrm{TA}^+$; Lemma 4.4; Theorem 4.6; Theorems 4.9–4.10; prospective claim on p. 6). Accurately notes that no runtime, effective strategy, or numerical discrepancy bound is supplied.
4. **Arithmetic absoluteness, Borel determinacy, and category vs. measure (lines 40–47):** Correctly explains elementary arithmetic absoluteness between transitive models sharing standard $\omega$ and defining data without inferring provability, independence, or decidability; correctly frames Shoenfield absoluteness as strictly stronger and unneeded here; and gives a valid proof that the set of binary sequences with infinitely many prefixes having $> 3/4$ zeros is comeager yet fair-coin null.
5. **Zero direct dependencies (lines 3–5):** Independently confirmed via case-sensitive `git grep` at `bc988954b9d0a6c2aac212d22b743e5d88965ea8` for `\bHOD\b`, `extendible cardinal`, `CanonicalModel\.pdf`, `DetCon\.pdf`, `AI_statement\.pdf`, and `Berkeley Inner Model`: all matches occur solely in `docs/phase97-dispatch.md`, `notes/phase97/Results.md`, and `notes/phase97/PrefixGame/BerkeleyAudit.md`, with zero citations in standing proofs, registry files, or Lean modules.

---

## 3. Line-by-Line Adversarial Audit of D2 (`notes/phase97/PrefixGame/README.md`)

**Verdict: ACCEPT WITH MINOR NOTES** (0 Blocker / 0 Major / 3 Minor).

### 3.1 Model, definitions, and one-choice / list statements (§1, lines 5–45)
- **Verified.** Terminating-expansion convention, padded binary prefix $\lfloor 2^{m_N} x \rfloor$, strict discrepancy failure ($> \epsilon$, equality passing), complementation converting negative interval excess to positive excess on a half-open circular arc, and Borel measurability via rational endpoint approximation from below (with $0$ fixed for star discrepancy) are all sound.
- **Verified.** Randomization is conditioned independently of the hidden tail given the prefix, so conditioning on both the dyadic cell $C$ and the realized output list $L$ preserves uniform distribution of $x$ on $C$.
- **Verified.** The four strict $\limsup$/$\liminf$ comparisons against $a(\epsilon)$ in the one-choice table, the per-rule full-measure quantifier caveat (refuting an uncountable common-set assertion via §6), and the honest omission of the critical equality case are all rigorous.
- **Verified.** The distinction between truncating at a noncomputably varying cap (which requires cap access on off-subsequence horizons) and hardwiring finitely many initial exceptions for eventual budgets (yielding a computable rule using only the prefix and $N$) is exact.

### 3.2 Entropy contraction and properties of $H_\epsilon(\lambda)$ (§2, lines 47–74)
- **Verified — Key convexity inequality (2):** For $0 < p < p + d < 1$, Taylor's theorem with integral remainder gives $D(p + d \Vert p) = d^2 \int_0^1 \frac{1-t}{(p+td)(1-p-td)}\,dt$ (verified directly via $\frac{d}{dt}[(1-t)G'(t)+G(t)] = (1-t)G''(t)$). Under contraction $C_r(z) = \frac12 + r(z - \frac12)$ for $0 < r \le 1$, the exact identity $C_r(z)(1-C_r(z)) - z(1-z) = (1-r^2)(z-\frac12)^2 \ge 0$ yields $D(C_r(p+d)\Vert C_r(p)) \le r^2 D(p+d\Vert p)$, strict for $r < 1$ because $p + td = 1/2$ at most once. Taking the infimum over $p$ proves $I(d)/d^2$ is strictly increasing on $(0, 1)$, hence $r^2 I(\epsilon/r) \ge I(\epsilon)$ for $\epsilon < r \le 1$.
- **Verified — Compactness, existence, and endpoints of $H_\epsilon(\lambda)$:** On $0 < p < 1$, $p \le u, v \le 1$, $D(q \Vert p)$ is finite and continuous (including at $q = 1$). Convexity gives $T \ge D(ru+(1-r)v\Vert p) \ge I(\epsilon)$ and $T \ge \epsilon \ln(1/p) - \ln 2$, bounding $p$ away from $0$, while $ru+(1-r)v \le 1$ gives $p \le 1 - \epsilon$. As $r \to 0$, $v \ge p + \epsilon - r$ forces $\liminf B \ge I(\epsilon)$, preventing $r \to 0$ when $\lambda < I(\epsilon)$. Thus the minimum exists and is positive for $\lambda < I(\epsilon)$, vanishes at $r = 0$ for $\lambda \ge I(\epsilon)$, and equals $I(\epsilon)$ at $\lambda = 0$ (since $B = 0 \implies r = 1$ or $v = p$, and in the latter case $u \ge p + \epsilon/r$ forces $\epsilon < r < 1$ and $rT \ge r^2 I(\epsilon/r) \ge I(\epsilon)$ by (2)).
- **Verified — Strictly greater saving than $I(\epsilon) - \lambda$:** At $0 < \lambda < I = I(\epsilon)$, perturbing $r(z) = 1 - \lambda/I - z$, $v(z) = p_* + \epsilon - Lz$ with $u(z)$ keeping exact weighted mean $p_* + \epsilon$ gives $B'(0) = I - (1-r_0) L\,\partial_q D(p_*+\epsilon\Vert p_*) < 0$ for large $L$, $T'(0) = 0$ (the $r'(0)$ terms cancel at $u = v$ and the weighted first-order mean change vanishes), and $(rT)'(0) = -I < 0$, strictly beating $I - \lambda$ for small $z > 0$.

### 3.3 Lower bound for every prescribed rule (§3, lines 76–128)
- **Verified — Density transfer (3):** Pushing $\mathrm{Unif}(C)$ (cell length $2^{-m}$) forward by $x \mapsto \{b^s x\}$ wraps an interval of length $w = b^s 2^{-m}$ around $[0,1)$, covering each point $\lfloor w \rfloor$ or $\lceil w \rceil$ times; hence density is at most $\lceil w \rceil / w \le 1 + 2^m/b^s$, giving $\Pr(\{b^s x\} \in E \mid x \in C) \le (1 + 2^m/b^s)|E|$ with zero conditional independence assumed across orbit points or candidate bases. The explicit half-cell example ($2^m = 2, b^s = 3$, densities $4/3$ and $2/3$) is exact.
- **Verified — $o(N^2)$ warm-up (line 88):** Small bases $b \le e^{\gamma M}$ ($\gamma < I(\epsilon)$) are eliminated by GF-663 §3 (1)–(2) with decay in $M$. For $b > e^{\gamma M}$ and $s = \lceil \delta M \rceil$, $b^s \ge 2^{m_N}$ holds uniformly for $M \ge N$ eventually; dropping $s$ samples leaves excess strictly above $d' \in (d, \epsilon - \delta)$ on $M - s$ samples; single-digit blocks ($k_b = 1$ since $b > e^{\gamma M} \ge b_0$), density transfer (3), and union over $\le K_N$ choices give $O(e^{-\eta M})$, summable over $M \ge N$ for persistent failure.
- **Verified — Uniform slack (4) and two-case log-base banding (lines 90–128):**
  - Compactness yields uniform $\xi > 0$ ruling out simultaneous satisfaction of (4) without invoking pointwise limits at moving tolerances.
  - At $M \ge N$, $m_N \ln 2 \le h' M^2$, $t = (\ln b)/M > \gamma > h'$, and $s = \lceil m_N \ln 2 / \ln b \rceil$ give $b^s \ge 2^{m_N}$ and $r = s/M \le h'/\gamma + 1/M < 1$ for large $M$ (including $s = 0$ when $m_N = 0$).
  - Outward grid rounding (mesh $1/g$) plus first-digit cell covering (width $1/b$) works across $0$, keeps $0 < p < 1 - \epsilon + \xi < 1$, and produces i.i.d. $\mathrm{Bernoulli}(p)$ covering indicators unconditionally under Lebesgue measure, bounding each $(k_1, k_2)$ pair probability by $e^{-MT}$.
  - **Case 1 ($B > \lambda + \xi$):** Conditioned on $(C, L)$, ignoring the front and applying (3) to the back event $\{b^s x\} \in E_{b,\text{arc},k_2}$ yields $\le 2 K_N g^2 (M+1) e^{-M(\lambda+\xi)} = O(M e^{-M(\xi-\zeta)})$, uniformly over arbitrarily large $b$ and with no conditional independence assumption.
  - **Case 2 ($B \le \lambda + \xi$):** Forces $r \ge \rho > 0$ (since $r \to 0 \implies v \ge p + \epsilon - \xi - r \implies B \ge (1-r)I(\epsilon-\xi-r) > \lambda + \xi$ for small $\xi, r$), automatically disposing of arbitrarily large bases and $s = 0$. On each remaining integer cut $s \ge \rho M$, the entire band satisfies $(r - 1/M)t \le h'$, so it contains at most $\exp(M h'/(r-1/M))$ integer bases. Taking the **unconditional** union over the entire band (no prefix or list factor enters) gives exponent margin $T - \frac{h'}{r-1/M} > \frac{h+\xi}{r} - \frac{h'}{r-1/M} \ge \xi/2$ uniformly for $r \in [\rho, 1]$ and large $M$. Summing over $M \ge N$ gives persistent $O(e^{-\eta N})$ uniformly in the rule.

### 3.4 Matching computable prefix rule (§4, lines 130–191)
- **Verified — Parameter perturbation and shell choice (lines 132–155):** For $\lambda > 0$, $h > H_\epsilon(\lambda)$, perturbation to rational interior parameters (5) works across all cases ($0 < \lambda < I(\epsilon)$, $\lambda = I(\epsilon)$, $\lambda > I(\epsilon)$, including boundary $u=1$ or $v=1$ by continuity of $D(\cdot \Vert p)$ at $1$, and $u=p$ or $v=p$ via lowering $p$). Note Minor 1 below regarding the $r = 0, B < \lambda$ phrasing. Since $T - A = B < \lambda$ and $rT < h$, the open interval $(T, \min(h/r, A+\lambda))$ contains a rational multiple $\beta$ of $\ln 2$, and $\beta - r D(u-2d\Vert p) \in (0, \lambda)$ admits a positive rational multiple $\lambda_0$ of $\ln 2$.
- **Verified — Wrap-around-zero enclosure control (lines 157–168):** Reading $m' = \lceil h_0 N^2 / \ln 2 \rceil$ bits ($r\beta < h_0 < h$) gives maximum front enclosure width $(2R)^k 2^{-m'} \le \exp((r\beta - h_0)N^2 + O(N)) \to 0$. Requiring $[b^i z, b^i(z + 2^{-m'})] \subset (j, j+p)$ for some integer $j$ (equivalently $j = \lfloor b^i z \rfloor$) strictly prevents wrap-around false positives while certifying every visit to $[w, p-w]$ once width $< w$.
- **Verified — List size and two-block second-moment existence (lines 170–190):** First-digit covering of $[0,p)$ gives $\mathbb E[\#\text{retained}] \le R \exp(-k D(u-2d \Vert p+1/R)) = \exp(N(\beta - rD(u-2d\Vert p)+o(1)))$, so Markov's inequality makes list overflow summable for $\lambda > 0$ (and for $\lambda = 0$, $r = 1$, returning the first retained base requires no overflow bound and guarantees instantaneous star failure via $(N-1)(u-2d) > N(p+\epsilon)$). For joint existence, the Fejér-smoothed trapezoid $f = g * F_J$ has area $p' = p - 5w$ ($0 < w < p/6$), $0 \le f \le 1$, and $f \le \alpha = 1/(2(J+1)w)$ outside $[w, p-w]$ (accounting for circular wrap). Missing either interior block count forces auxiliary binomial tail $W_b(x) \le e^{-2\beta N}$. For $b \ge R \ge 4J+2$, only $h = 0$ has zero frequency, giving $\mathbb E W_b = a_N \ge \exp(-N(T'+o(1)))$. Applying GF-684 §4 (8) with $s = 1$ gives $L = R^0 = 1$, so non-near pairs have exact orthogonality $\int W_b W_c = a_N^2$, while at most $2 C_J R N^2$ near pairs have covariance $\le a_N$, yielding $\Pr(\sum_b W_b < R a_N / 2) \le \frac{8 C_J N^2}{R a_N}$ (summable since $T' < \beta$), and $a_N / 2 > e^{-2\beta N}$ forces a surviving joint star winner.

### 3.5 Arbitrary binary positions and powers of two (§5, lines 193–211)
- **Verified — General transcript bound:** Fixing independent coins yields at most $2^{q_N} K_N$ predetermined candidate bases across all decision-tree leaves; GF-694 §4 (1) then gives summable persistent extreme failure whenever $\limsup (q_N \ln 2 + \ln K_N)/N < I(\epsilon)$.
- **Verified — Sharp powers-of-two lower bound:** Dropping index $0$ (essential so $ij + t = m$ determines $j$ uniquely for each $(i, t)$ with $1 \le i < M, 1 \le t \le L$), covering with $L$-bit binary cells for $j \ge L$ makes the $M-1$ blocks in $S_j$ pairwise disjoint. Each queried bit touches at most $(M-1)L$ indices $j \ge L$. Conditioning on the history immediately before the first touch of $S_j$ preserves fair i.i.d. bits on $S_j$, and summing expected indicators over newly touched sets $T_r$ at each query step $r \le q_N$ plus untouched final outputs $U$ via the tower property yields the multiplier $q_N(M-1)L + K_N$. Finitely many $j < L$ use GF-663 §3, and summation over $M \ge N$ closes persistence.
- **Verified — Powers-of-two upper bound:** Returning the first $\lceil e^{\beta N} \rceil$ powers of two works in the list case by GF-684 A1. In the query case, applying the one-block ($r = 1$) §4 variance argument to the upper half $\mathcal B$ of the first $\lceil e^{\beta N} \rceil$ powers of two works because GF-684 §4 (8) bounds smaller integer partners for any set of distinct integers $\ge 4J+2$ (even powers of two), and $m' = (N-1)\lceil e^{\beta N} \rceil + N$ consecutive prefix bits give enclosure width $\le 2^{-N}$ for every $2^j \in \mathcal B$ and $1 \le i < N$. Properly corrects the numerical-size slip in `D0-blind.md` §12.3 and honestly leaves unrestricted scattered queries open.

### 3.6 Perfect-information game, Borel determinacy, D0 reconciliation, and Lean 4 interface (§§6–7, lines 213–245)
- **Verified — Martin's Borel determinacy (§6):** Move alphabets are countable, noncanonical eventually-1 streams form an $F_\sigma$ set, fixed-base failure sets are Borel, and deterministic Player II strategies recursively reconstruct past outputs from the current prefix $m_N$-bit string. Below the boundary, fair bits defeat every deterministic II strategy a.s., so Martin (1975) in ZFC yields a winning strategy for I (forcing finitely many successes / non-eventual success) against adaptive II, honestly claiming neither computability/rates for I nor an adversarial winner above the boundary. Pointwise tailoring via GF-663 §1 ($\sup_b D_N^* \ge 1 - 1/N$) rigorously distinguishes $\forall \text{rule}\,\forall^{\text{a.e.}} x$ from $\forall^{\text{a.e.}} x\,\forall \text{rule}$.
- **Verified — Reconciliation with `D0-blind.md` (§7):** Every defect identified in D0 is genuine and accurately diagnosed (the $O(\log N)$ winding transition for bounded bases in D0 §5; the false circular-stability claim for star discrepancy in D0 §6, refuted by the exact $0$ vs. $1-\rho$ counterexample; insufficient $O(N^{-5})$ TV error and moving-tolerance substitution in D0 §§8.4–8.5; divergent $\sum_{M \ge N} O(e^{-cN})$ in D0 §8.7; false uncountable common-set claim in D0 §8.8; and $\ell \sim a(\epsilon)N$ error for powers of two in D0 §12.3).
- **Verified — Lean 4 targets for Package I (§7, lines 238–245):**
  1. Target 1 (entropy pair contraction and $r^2 I(\epsilon/r) \ge I(\epsilon)$) is completely elementary, avoids implicit differentiation and parametric inversion, uses only continuous integration on $[0, 1]$, FTC on $(1-t)F'(t)+F(t)$, and `le_csInf`, and is cleanly reusable for Package I.
  2. Target 2 (finite density transfer $Q n \le (P + Q)|S|$ for $[jPG, (j+1)PG)$ modulo $QG$) requires only natural-number division $P = kQ + d$ and period/remainder counting, directly certifying (3) on finite rational grids.

### 3.7 Minor Notes (Non-Blocking)

1. **Minor 1 (`notes/phase97/PrefixGame/README.md`, lines 134–138):** In the perturbation from a minimizer of $H_\epsilon(\lambda)$ to strictly interior rational parameters (5), when $\lambda > I(\epsilon)$ and $h > 0$, the minimizer has $r = 0$ and $B = I(\epsilon) < \lambda$, so it bypasses the `if B = \lambda > 0` branch. Lowering $p$ slightly first creates strict slack in $ru + (1-r)v > p + \epsilon$ so that moving $r = 0$ slightly inward works just like moving $r = 1$ inward, but line 138 mentions only "including moving $r = 1$ slightly inward if needed" (while mentioning $r = 0$ only inside the $B = \lambda > 0$ sentence). Adding "or $r = 0$" (or cross-referencing the empty-prefix rule in §1 for $\lambda > I(\epsilon)$) would remove this small phrasing gap.
2. **Minor 2 (`notes/phase97/PrefixGame/README.md`, line 100):** The text states "Increase both caps to $h' = h + \zeta$, $\lambda' = \lambda + \zeta$ with $0 < \zeta < \xi/4$ small. Choose $h' < \gamma < I(\epsilon)$." The existence of $\gamma$ relies on $h' < I(\epsilon)$, i.e., $\zeta < I(\epsilon) - h$ (valid since $h < H_\epsilon(\lambda) \le I(\epsilon)$). Writing $0 < \zeta < \min(\xi/4, I(\epsilon) - h)$ explicitly would make the upper bound on $\zeta$ self-contained.
3. **Minor 3 (`notes/phase97/PrefixGame/README.md`, line 211):** In the powers-of-two upper bound for the query case, it would aid readability to note explicitly that $r = 1$ is used (returning the first certified base, so no list-overflow bound is needed) and that $m' = (N-1)\lceil e^{\beta N} \rceil + N$ satisfies $N^{-1}\ln m' \to \beta < \liminf N^{-1}\ln q_N$ (hence $m' \le q_N$ eventually).

---

## 4. Independent Isolated Verifier Replay, AST Audit, and Corruption Tests

**Verdict: ACCEPT** (0 Blocker / 0 Major / 0 Minor).

1. **Mathematical check of `verify.py` (lines 1–216):**
   - `series(x)` (lines 21–31): 18 odd terms (`1..35`) of $2\operatorname{artanh}(z)$ with $z = (x-1)/(x+1) \in [0, 1/3]$ on $1 \le x \le 2$; remainder bound $2 z^{37}/(37(1-z^2))$ is exact.
   - `log_bounds(x)` (lines 37–46): exact bit-length reduction to $[1, 2]$ with verified guard `require(1 <= x <= 2, "log reduction")` and sign flip on $(0, 1)$.
   - `entropy(e)` (lines 56–71): 28 certified-sign bisections of $f'_e(p) = \ln\frac{q(1-p)}{p(1-q)} - \frac{e}{p(1-p)}$; after updating `left` or `right` to `p`, $|p_* - p| \le \text{right} - \text{left}$, so the convex tangent discount `lo - (right - left) * max(abs(a - slope), abs(b - slope))` certifies a rigorous lower bound on $I(e)$ (with bracket width $< 10^{-7}$).
   - `check_entropy`, `check_density`, `check_seams`, and `tradeoff`: verify all 63 displacements $i/64$ and 2,016 ordered pairs $e \le d$, 12,192 finite density transfers, 130 minimal seam cuts, exhaustive wrap/tie equivalence for `certified`, and the strict list-tradeoff witness ($\epsilon = 1/4, p = 1/3, r = 1/2, u = 2/3, v = 13/25, h = 2/25, \lambda = 1/25, \beta = 77/500$) with $h + \lambda = 3/25 < I(1/4)$.
2. **AST audit of `verify.py`:**
   - Floating-point literals: `0`
   - Complex literals: `0`
   - True-division operators (`/`): `0`
   - Augmented true-division operators (`/=`): `0`
   - `assert` statements: `0`
3. **Isolated replay (Python 3.13.13):** Only `verify.py` and `expected.txt` were copied into a fresh temporary scratch directory outside the repository. Every invocation below exited `0`, emitted empty stderr (`b""`), and produced exact 313-byte LF stdout matching `expected.txt` with SHA-256 `a05de6edcaf38b8d2592907ebffa0b453a654ee4b49241ecd1613a632dacf07e`:
   - `python -I -B verify.py`
   - `python -I -B verify.py expected.txt`
   - `python -I -B -O verify.py`
   - `python -I -B -O verify.py expected.txt`
4. **Deliberate external corruption tests (both `-I -B` and `-I -B -O`):** All 9 external corruptions failed closed with exit code `1`, empty stdout, and `ValueError` on stderr in both normal and `-O` modes:
   - Modified final transcript byte (`ValueError: transcript mismatch`)
   - Extra CLI argument (`ValueError: expected at most one transcript`)
   - Mutated entropy ratio threshold (`ValueError: entropy contraction`)
   - Mutated density transfer bound to `1` (`ValueError: density`)
   - Mutated minimal seam cut `s -> s + 1` (`ValueError: seam`)
   - Inverted wrap check (`ValueError: wrap`)
   - Mutated tradeoff visible cost (`ValueError: visible cost`)
   - Mutated tradeoff list cap (`ValueError: list cap`)
   - Mutated tradeoff strict-saving check (`ValueError: strict saving`)
