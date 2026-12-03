# Phase 42 Campaign VIII — Cross-Provider Manuscript & Audit Review (`R4-Manuscripts-Gemini`)

- **Reviewer:** Gemini 4 Neon (antigravity review sub-agent, `R4-Manuscripts-Gemini`).
- **Audited commit:** `d1e0f42c95a77b9e8dc052abaaceb44b77b9e5d8` on `research/phase-42-arithmetic-optimization` (manuscripts pinned to verified Phase 41 baseline `b4c8865f9730b58d84492848d8964e804d87f74b`, receipt `343979cae3cd25d5fc50e4895a34ef37505b59a2`).
- **Scope:** Rigorous adversarial mathematical, citation, epistemic, and completeness audit of all five Phase 42 Campaign VIII Sonnet deliverables:
  1. Manuscript 1 — Candidate I ([`papers/candidate-i-qseries-automata-v1/`](../../papers/candidate-i-qseries-automata-v1/paper.tex))
  2. Manuscript 2 — Candidate H ([`papers/candidate-h-positive-partitions-v1/`](../../papers/candidate-h-positive-partitions-v1/paper.tex))
  3. Manuscript 3 — Candidate A ([`papers/candidate-a-signed-lambert-v1/`](../../papers/candidate-a-signed-lambert-v1/paper.tex))
  4. Candidate G Outline ([`notes/phase42/p2-candidate-g-outline-sonnet.md`](p2-candidate-g-outline-sonnet.md))
  5. First-Four-Published-Papers Audit ([`notes/phase42/p3-published-papers-audit-sonnet.md`](p3-published-papers-audit-sonnet.md))
- **Scope of edits:** Read-only audit; only this review file (`notes/phase42/r4-review-manuscripts-gemini.md`) is created. No manuscript, note, registry, benchmark, manifest, archive, or tag was modified.

> **Epistemic Disclaimer.** **Cross-provider AI review is not independent human peer review.** Nothing in this report upgrades an evidence label, alters any benchmark status in `BC-01`…`BC-50` or `BF-01`…`BF-27`, establishes novelty/priority, or authorizes external submission to alphaXiv, arXiv, or any journal. Independent human specialist refereeing remains outstanding for all five deliverables.

---

## 0. Executive Summary, Verdicts, and Gate Checks

### 0.1 Overall Verdicts (All Five Deliverables)

| # | Deliverable | Findings (`C / M / m`) | Mathematical Soundness | Overall Verdict |
|---|---|---:|---|---|
| **1** | **Candidate I** (`papers/candidate-i-qseries-automata-v1/`) | `0 / 2 / 8` | Core proofs (Definition 1.1 multi-jump extension, Lemmas 2.1–2.3, Theorems A–C, Table 1, examples) are **sound** | **REVISE (Moderate packaging & hypothesis repairs)** — add missing §P5 `submission/` drafts + `README.md`, add "infinitely many nonzero terms" to Theorem C and $0 \le u < O$ to Lemma 4.1 |
| **2** | **Candidate H** (`papers/candidate-h-positive-partitions-v1/`) | `0 / 3 / 8` | Core bank lemma (Theorem B, unified $e^{CL/l} \le H < p/2$), Theorems A, C, D, E(c), F are **sound**; §7 native radix-6 omits sentinel-prime handling | **REVISE BEFORE SPECIALIST RELEASE** — fix truncated sentence on `paper.pdf` p. 2, repair §7 sentinel/ternary-dissection gaps, update stale `S0-Audit-Bank-Log-Gemini` pending status & note Track C baseline boundary |
| **3** | **Candidate A** (`papers/candidate-a-signed-lambert-v1/`) | `0 / 3 / 6` | Core Theorems A–E and all 23+7 Lean anchors are **sound**; §4.2 has two localized typos and §7.3/§9 misattribute Lean & `GS1999` scopes | **REVISE BEFORE SPECIALIST RELEASE** — restore dropped $\{2,3\}\subseteq S$ hypothesis & fix external-input attribution on `200/(411k)`, fix `discrete_boundary_flux`/`source_boundary_flux` and `GS1999` boundary in §7.3/Table 1, fix §4.2 direction & $1/k$ typos, fix Halász journal name in `LEDGER.md` |
| **4** | **Candidate G Outline** (`p2-candidate-g-outline-sonnet.md`) | `0 / 2 / 2` | G/I boundary, G1/G2 split, `{Y}` vs `|Y|`, and `"even-order"` repairs are **sound**; one parameter error (`e = 3·7^a`) and missed `GF-256` zero-drift restriction | **REVISE (Moderate mathematical repairs)** — fix `e = 7^a, 23^a` (for denominator `3e`) and incorporate `s0-audit-automata-ray-lambert-sol.md` §4's restriction of local zero-drift to $E, E^3$ at odd prime powers |
| **5** | **Published-Papers Audit** (`p3-published-papers-audit-sonnet.md`) | `0 / 1 / 3` | Four-paper identification, SHA-256 digests, `lem:freeze` non-applicability, Manai gap, and revision verdicts are **sound**; misreads `07-synthetic-expansions-v2/CHANGES.md` after 27 Nov split | **REVISE (Moderate factual repair on Paper VII v2)** — correct lines 67, 69, 71 to reflect the 27 Nov split that moved `Manai25` and `ProtectedPole` to Paper XII |

**Critical findings across all five deliverables:** **0**. All mathematical cores and kernel-verified anchors hold up under adversarial checking. However, **11 Moderate findings** (including a broken sentence in Candidate H's compiled `paper.pdf`, an omitted sentinel-prime step in Candidate H §7, a dropped hypothesis $\{2,3\}\subseteq S$ and misattributed Lean/`GS1999` boundaries in Candidate A, two localized typos in Candidate A §4.2, a missing `submission/` directory in Candidate I, a wrong example parameter $e = 3\cdot 7^a$ and omitted zero-drift scope repair in Candidate G's outline, and a misread post-split `CHANGES.md` in the Published-Papers Audit) should be repaired before any specialist packet is sent.

### 0.2 Verification Gates & Protected-Artifact Audit

All required scripts and repository integrity checks were executed directly on the audited commit `d1e0f42`:

| Check / Command | Result | Observed Details |
|---|---|---|
| `python papers/candidate-i-qseries-automata-v1/independent_check.py` | **PASS (exit 0)** | Reproduces `(DE/3, V/3)` grid `/72` & `5/9`, `(Psi/3, U/3)` pair masses `(1/4, 3/8, 1/8, 1/4)` & `9/16`, `phi(-2^-4)/15 -> 7/30`, `phi(-2^-4)/5 -> 2/5`, sharp series `1/2, 1/4, 2/9`, and brute-force word checks |
| `python papers/candidate-a-signed-lambert-v1/checks/replay_certificates.py` | **PASS (exit 0)** | `all replay assertions passed`: signed coefficients $m \le 3000$, NAF block floors $\kappa(2)\dots\kappa(15)$, weighted floors, hex free-end costs `[0,2,1,3,2,4,3,2,1,3,2,4,3,2,1,0]` mean `33/16`, TV constant `> 0.009026563`, cubic integral `3526006879/6936000000 > 1/2`, `200/(411k) < 1/2` ($k=1\dots399$) |
| `python scripts/portal.py check` | **PASS (exit 0)** | `Portal verified: 443 registered results, 320 Markdown files, links, anchors, identifiers, topics and figures.` |
| `python papers/check_release.py --require-all` and `--verify-history` | **PASS (exit 0)** | `Verified source companions and SHA-256 for 15 manuscripts.` |
| Protected files (`papers/manifest.toml`, `papers/RELEASES.md`, `papers/alphaxiv-records.toml`, `papers/CANDIDATES.md`, all 15 archived manuscript directories, `NormalityChecker/`) | **UNTOUCHED** | `git diff b4c8865..d1e0f42 -- papers/` shows **only** added files under `papers/candidate-{a,h,i}-*`; `NormalityChecker/` has zero diffs |
| Release tags | **UNTOUCHED** | `manuscripts-v1.0.0` = `a29515ba`, `manuscripts-v1.1.0` = `944e0c46`, `manuscripts-v2.0.0` = `83b19741` (exact match to `papers/manifest.toml` and `papers/RELEASES.md`) |
| PDF integrity (`pypdf` scan + SHA-256) | **PASS** | Cand I: 12 pp, 0 `??`, 0 literal TeX commands, SHA-256 `9bded7f7...a748` (matches `VERIFICATION.md`); Cand H: 12 pp, 0 `??`, SHA-256 `41f23d64...ebfb` (matches `VERIFICATION.md`, contains truncated sentence on p. 2); Cand A: 14 pp, 0 `??`, SHA-256 `4aa966ff...97f5` (matches `VERIFICATION.md`) |
| Lean line-anchor sweep (all 3 manuscripts) | **55/55 EXACT** | 17/17 anchors in Candidate I, 15/15 in Candidate H, 23/23 (+ 7 additional named declarations) in Candidate A match their exact line numbers in `NormalityChecker/*.lean` at `b4c8865` |

### 0.3 Cross-Cutting Finding: Incompatible Release-Readiness Vocabularies

- **Cross-Cutting Minor/Moderate Note (`X-1`):** All three manuscripts are epistemically honest — none claims human peer review, none claims external submission, and all mark themselves `Unreleased candidate`. However, the three `PRIORITY_AND_READINESS.md` files use **two incompatible classification scales**:
  - Candidate I (`PRIORITY_AND_READINESS.md` §6) uses [`papers/CANDIDATES.md`](../../papers/CANDIDATES.md)'s Categories 2–4 scale: **Category 3 — strong candidate for a future public preprint, gated (Category 2 targeted specialist review now)**.
  - Candidate H (`PRIORITY_AND_READINESS.md` §5) uses **Provisional Category 3** (compiled unreleased candidate, ready for specialist review only; noting §P5/§P6 definitions were unavailable).
  - Candidate A (`PRIORITY_AND_READINESS.md` §P6, line 9) invents a fresh **A / B / C / D** scale (**Classification: B — ready for independent human specialist review; not ready for journal submission**) while inaccurately claiming *"the repository contains no earlier definition"* (contradicting `papers/CANDIDATES.md` lines 13–15, 47, 71, 84–85).
  - **Recommended harmonization:** Keep `papers/CANDIDATES.md`'s Categories 2–4 vocabulary as the single project standard across all three packages (with Candidate A's "B" mapped explicitly to **Category 2 / gated Category 3**, matching Candidates I and H).

---

## 1. Manuscript 1 — Candidate I (`papers/candidate-i-qseries-automata-v1/`)

**Files audited:** `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `independent_check.py`, `metadata.toml`, `byline.tex`, `paper.pdf`. Cross-checked against [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](s0-audit-automata-ray-lambert-sol.md) (§3: `GF-254`, `GF-255`, `GF-257`) and [`NormalityChecker/ArithmeticSynthesis.lean`](../../NormalityChecker/ArithmeticSynthesis.lean) (lines 267–496).

### 1.1 Mathematical Audit Summary

- **Multi-jump generalization (Definition 1.1, Lemmas 2.1–2.3, ledger `U1`):** **Sound.**
  - *Lemma 2.1 (Periodicity):* The binomial expansion identity $g(m + d\,r!) \equiv g(m) \pmod d$ for an integer-valued polynomial $g$ of degree $r$ holds because $(d\,r!)^j / i! \in d\Z$ for all $1 \le j \le i \le r$. Even though $f_{h, r_0}(r_0 + p m)$ is assumed integer-valued only for $m \ge m_0$, finite differences on $r+1$ consecutive integers make its binomial coefficients integral everywhere. For $n \ge n_1$, the sum over one full period $(n, h) < (m, g) \le (n+P, h)$ visits every class $(m \bmod P, g)$ once, so $\Delta = H_{n+P,h} - H_{n,h} \pmod d$ is strictly independent of $(n, h)$ and $T = P d$ closes the head cycle.
  - *Lemma 2.2 (Dominance):* Consecutive nonzero exponents satisfy $e_{i+1} - e_i \ge (\min_h \lambda_h) n_i + O(1) \ge \kappa n_i$, giving $\Delta_l = e_{j+1+l} - e_{j+1} \ge \kappa n l$ and geometric dominance of $\gamma_{j+1}$. (One minor omission noted in `I-m1`: the proof should explicitly invoke Lemma 2.1's periodic vanishing to justify $n_{j+1} = O(j)$ when writing $|\gamma_{j+1}| \le C'(j+2)^{D'}$.)
  - *Lemma 2.3 (Reading a word):* Because $\gcd(b, d) = 1$, every nonzero $z/d$ stays at distance $\ge 1/(d b^L)$ from every $b^{-L}\Z$ boundary; with $|R_j| < 1/(d b^L)$, $|\varepsilon| = |R_j|/d < 1/(d b^L)$ cannot cross a cylinder boundary, and at $z = 0$ the sign $\sigma = \pm 1$ places $x_t$ strictly inside $(0, b^{-L})$ or $(1 - b^{-L}, 1)$. Also verified that periodic zero branches $c_h(n) = 0$ preserve the $O(\log(n+2))$ exceptional-shift bound per segment.
- **Theorem A(a)–(c):** **Sound.** Irrationality, $O(\log(2N)/\sqrt{N})$ frequency convergence, Fano-type aligned block-entropy bound $H_L(N) \le \log 2 + \eta L \log b + \log(d+1)$ with $\eta = O(L \log N / \sqrt{N})$, and the extreme interval discrepancy formula all hold. In particular, we stress-tested Theorem A(c) when both $\nu\{0\} > 0$ and $\nu\{1\} > 0$ and an optimal circular arc wraps around $0 \equiv 1$: complementation converts any wrapping circular-arc excess into an interior interval deficit in $(0, 1)$, so the circular-arc maximum equals the $[0, 1)$ extreme interval discrepancy identically.
- **Theorem B(a)–(c) and Example 1.3:** **Sound**, including the boundary cases $(b, k) = (2, 1)$ ($d = 1$, $c(n) = (-1)^{n+1}$, $w_0 = 1$, exact order $1$, $D = 1 = 2 \cdot 2^{-1}$) and $k = 1$ in Theorem B(c) (empty-word single-vertex Euler graph with $b$ self-loops giving $01\cdots(b-1)$). Independent exact computation confirms all example discrepancies: $\varphi(-2^{-4})/5 \to 2/5$, $\varphi(-2^{-4})/15 \to 7/30$, $23\varphi(-2^{-8})/255 \to 46/255$ (16 distinct sites mod 255, attained at $i = 23, h = 210$), and sharp series $2 b^{-k}$.
- **Theorem C(a)–(b), rectangle discrepancy, Table 1, and Example 1.4:** **Sound** (up to two missing hypothesis clauses in `I-M2`). Independently recomputed all 12 rows $\times$ 8 columns of **Table 1** (`paper.tex` lines 408–419) for $(DE/3, V/3)$ from $n = 0$ through $n = 35$: **every entry matches identically**, yielding the exact $/72$ site grid, digit masses $(4, 3, 2, 3)/12$, open-unit-square mass $4/9$, and rectangle discrepancy $5/9$. The $(\Psi/3, U/3)$ pair masses $(2, 3, 1, 2)/8$ and $9/16$ match both Lean (`triangular_pentagonal_*`) and `s0-audit-automata-ray-lambert-sol.md` §3.
- **Remark 5.3 (`5/12 + \sqrt{3}/72`):** **Sound and properly scoped.** Accurately explains why $(DE + D(E^3))(1/2)/3$ lies outside Definition 1.1 (two incommensurable quadratic schedules with competing next terms) and assigns it to Candidate G without claiming its proof here.
- **Cross-check vs `s0-audit-automata-ray-lambert-sol.md` (§3):** Complete agreement on `GF-254`, `GF-255`, `GF-257` (all audited `sound` in Stage 0).

### 1.2 Findings and Drop-In Repairs (Candidate I)

- **[Moderate `I-M1`] Missing §P5 `submission/` directory and `README.md`.**
  - *Location:* `papers/candidate-i-qseries-automata-v1/` (9 files total, vs 15 files in Candidates H and A).
  - *Issue:* Only a plain summary and one outreach draft appear inside `PRIORITY_AND_READINESS.md` (§§2, 4). Standalone `submission/abstract.txt`, `submission/summary.md`, `submission/announcement.md`, `submission/alphaxiv.md`, `submission/reviewer-inquiry.md`, `submission/reviewer-packet.md`, and a package `README.md` are absent.
  - *Drop-in repair:* Create `papers/candidate-i-qseries-automata-v1/submission/` with the six draft files matching the schema of `papers/candidate-h-positive-partitions-v1/submission/` and `papers/candidate-a-signed-lambert-v1/submission/` (each explicitly marked `DRAFT ONLY — NOT SUBMITTED / NOT SENT` and carrying the AI-disclosure and non-peer-review disclaimers), plus a directory `README.md` indexing all files.

- **[Moderate `I-M2`] Missing non-terminating hypothesis in Theorem C and missing nonnegativity constraint on $u$ in Lemma 4.1.**
  - *Location:* `papers/candidate-i-qseries-automata-v1/paper.tex`, lines 161 (`Theorem C`) and 364–368 (`Lemma 4.1`).
  - *Issue:*
    1. Theorem C says *"Let $Y_1, Y_2$ be admissible in the same radix $b$"*, omitting *"each with infinitely many nonzero terms"* (which Theorem A line 120 includes). If either series terminates, $\sigma_{n,h}$ and $\nu_i$ are undefined.
    2. Lemma 4.1 states *"let $O \ge 1$ and $u \in \Z$"* and immediately defines $F(x) = e(\lambda\sqrt{u + Ox})$ on $[0, X]$; for $u < 0$, $u + Ox$ is negative near $x = 0$.
  - *Drop-in repair:*
    - Line 161: replace `Let $Y_1,Y_2$ be admissible in the same radix $b$` with `Let $Y_1,Y_2$ be admissible in the same radix $b$, each with infinitely many nonzero terms,`.
    - Line 364: replace `let $O\ge1$ and $u\in\Z$` with `let $O\ge1$ and $0\le u<O$`, and in line 368 note `for $m\ge1$ (the $m=0$ term is $O(1)$)` so $F'(x)$ is bounded on $[1, X]$ without an endpoint singularity at $x = 0$ when $u = 0$.

- **[Minor `I-m1`] Implicit use of Lemma 2.1 in Lemma 2.2 proof (`paper.tex` line 266).**
  - *Issue:* $|\gamma_{j+1}| \le C'(j+2)^{D'}$ is written in terms of the nonzero-term index $j$ without justifying $n_{j+1} = O(j)$.
  - *Drop-in repair:* Insert at the start of the last sentence of line 266: `By Lemma~\ref{lem:period} the vanishing pattern $[c_h(n)=0]$ is eventually periodic with at least one nonzero term per period, so $n_{j+1}=O(j)$, $e_{j+1}=O(j^2)$, and hence $|\gamma_{j+1}|\le C'(j+2)^{D'}$, ...`.

- **[Minor `I-m2`] Abstract and `metadata.toml` state only $s = 1$ while immediately citing pentagonal ($s = 2$) series.**
  - *Location:* `paper.tex` lines 42–46; `metadata.toml` lines 23–25.
  - *Drop-in repair:* Add after `quasipolynomial`: `(or a finite sum of such interleaved progressions with common leading coefficient)`.

- **[Minor `I-m3`] Lambda-variable typo in Lemma 2.1 proof and $d = 1$ exponent notation.**
  - *Location:* `paper.tex` line 234 (`the function $n\mapsto f_{h,r_0}(r_0+pm)$ is integer-valued in $m$`); lines 219 & 223 (`$\beta=0$ if $d=1$` with $\beta^{Q_g(m)}$ when $Q_g(m) \le 0$).
  - *Drop-in repair:* Change `$n\mapsto f_{h,r_0}(r_0+pm)$` to `$m\mapsto f_{h,r_0}(r_0+pm)$`. Replace `($\beta=0$ if $d=1$)` with `(when $d=1$ every head $H_{n,h}$ is identically $0\in\Z/1\Z$ and $o=1$)`.

- **[Minor `I-m4`] One-sentence compression in Theorem A(c) proof (`paper.tex` lines 312–313).**
  - *Issue:* Does not explicitly state that if the thickened optimal circular arc crosses $0 \equiv 1$, its complement in $[0, 1)$ is an interval attaining the bound as a deficit.
  - *Drop-in repair:* Add after `(h-1)/d+2\epsilon.`: `If this thickened arc crosses $0\equiv1$, its complement in $[0,1)$ is an interval whose deficit equals the arc's excess.`

- **[Minor `I-m5`] Stale branch-tip diff claim (`VERIFICATION.md` line 3, `LEDGER.md` line 52, `metadata.toml` line 18).**
  - *Issue:* Claims *"The Phase 42 branch tip has no change under `NormalityChecker/` or `scripts/` since that baseline."* At `d1e0f42`, `NormalityChecker/` is unchanged and all cited Phase 41 scripts are byte-identical to `b4c8865`, but new `scripts/phase42_*.py` files exist.
  - *Drop-in repair:* Reword to *"All of `NormalityChecker/` and all cited Phase 41 scripts are byte-identical to `b4c8865`."*

- **[Minor `I-m6`] Underfull-box count mismatch (`LEDGER.md` U7 vs `VERIFICATION.md` §1).**
  - *Issue:* `LEDGER.md` line 83 says `three cosmetic underfull boxes`; `VERIFICATION.md` line 33 says `4 cosmetic (badness 1721 in the byline; three in the kernel-verified item list)`.
  - *Drop-in repair:* Update `LEDGER.md` U7 to say `four cosmetic underfull boxes (one in the byline and three in the kernel-verified item list)`.

- **[Minor `I-m7`] `independent_check.py` `1e-3` threshold misses `010`, `101` for `phi(-2^-4)/5` at $L=3$.**
  - *Location:* `papers/candidate-i-qseries-automata-v1/independent_check.py` line 40.
  - *Issue:* At $N = 200{,}000$, `010` and `101` each occur 223 times (once per jump $4n^2 \le 200{,}000$, empirical frequency $0.001115 > 10^{-3}$), so the script prints `near-zero words: ['000', '111']` even though the theoretical zero-frequency words are `['000', '010', '101', '111']`.
  - *Drop-in repair:* Raise the edge-noise filter at $N = 200{,}000$ to `< 5e-3` (with an inline comment explaining the $\approx 223/200000 \approx 1.1\times 10^{-3}$ jump-transition frequency) or print all $2^L$ exact counts at $L = 3$.

- **[Minor `I-m8`] Record Stage 0 reconstruction & Bourke–Hitchcock–Vinodchandran locator in `VERIFICATION.md`/`LEDGER.md`.**
  - *Drop-in repair:* Note in `VERIFICATION.md` §4 and `LEDGER.md` U2 that [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](s0-audit-automata-ray-lambert-sol.md) (§3) independently reconstructed `GF-254`, `GF-255`, `GF-257` as `sound` (AI review only, not independent human peer review) and cites Bourke–Hitchcock–Vinodchandran Theorems 5.4 and 5.10 (`https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf`); primary publisher verification of U2 remains a pre-release gate.

---

## 2. Manuscript 2 — Candidate H (`papers/candidate-h-positive-partitions-v1/`)

**Files audited:** `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `README.md`, `metadata.toml`, `byline.tex`, `submission/*` (all 6 files), `paper.pdf`. Cross-checked against [`notes/phase42/s0-audit-bank-log-gemini.md`](s0-audit-bank-log-gemini.md) (§1: `GF-245`), [`notes/phase41/w3-cross-track-exploitation-astra.md`](../phase41/w3-cross-track-exploitation-astra.md) (§3), [`NormalityChecker/JointArithmeticFrontiers.lean`](../../NormalityChecker/JointArithmeticFrontiers.lean), and [`NormalityChecker/ArithmeticSynthesis.lean`](../../NormalityChecker/ArithmeticSynthesis.lean).

### 2.1 Mathematical Audit Summary

- **Subpower bank lemma (Theorem B, §3, `GF-245`):** **Sound.** The manuscript unifies the Wave I fixed-$\alpha$ / coefficient-`60` proof and the Wave III $C > 2\log 2$ proof into a single proof covering every $H \in [e^{CL/l}, p/2)$ simultaneously. Every inequality was rechecked:
  - Step 1: $\log\cos x \le -x^2/2$ on $(-\pi/2, \pi/2)$ gives $\sum (y_m/p)^2 \le \frac{2}{\pi^2}\log(p-1) < L/4$; bad set $\le (L/4) H^{2\alpha}$.
  - Step 2: $10(d+r) < 3J$ keeps $(J+2i)k \in [H, 2H)$; odd count in $[H/J, 5H/(4J)]$ is strictly $\ge H/(8J) - 1$; surviving odd $k \ge H/(16J)$.
  - Step 3: column subtraction gives $p^{r-1} \mid \det A$; size comparison gives $\operatorname{rank}_{\Q} < r$. (Minor terminology slip `H-m1`: calls the Leibniz bound $r! M^r$ "Hadamard's inequality".)
  - Step 4: Lagrange interpolation at $d+1$ non-roots of $P$ in $\{0,\dots,2d\}$ gives $\log\mathrm{ht}(f) = o(L/l)$; Bézout gives $f \mid Q$ with all shift indices inside $[0, d+r]$ (note `H-m3`: state $\deg Q \ge 1$ explicitly).
  - Step 5: $|v| \le 1.25 p H^{1-\alpha} < 0.625 p^2 < p^2$, at most $2$ classes mod $p$ per $R$ (including small multiplicative order $B = \pm 1$), at most $3.5 H^{1-\alpha} < 4 H^{1-\alpha}$ integers per class; Lemma 3.1 gives $(1+o(1))\frac{\log 2}{l}(L + \log H) \le (\frac{\log 2}{C} + o(1))\log H$ uniformly for all $e^{CL/l} \le H < p/2$, contradicting Step 2 since $\alpha > \log 2 / C$.
- **Near-linear partition (Theorem A, §4):** **Sound.** Stage cutoffs $X = 8^i$ ($i \ge 0$), sentinel banks $m_k, 2m_k \in (T_X, 4T_X]$, marker $m_X \in (4T_X, 8T_X]$, disjoint windows $T_{8X} \ge 8T_X$, deadline $M_N \le 64 N H(8N)$, and exact last binary position $m + \log_2 m$ (Prop. 4.3) are all verified.
- **Lower bound (Theorem C, §5), quadratic & $3/2$ partitions + barrier (Theorem D, §6), factorial impossibility (Theorem E(c), §8), unfinished aggregate (Theorem F, §9):** **All sound.** Verified $P_1(r) = \lceil 36 r^6 / (r^2 - 1)^2 \rceil = 256, 411, 977, 1839$ for $r = 2, 3, 5, 7$, $4 T_X < 64 N^{3/2} + 64 N$, Størmer top-pair smoothness and elementary $b=2$ bound $t_0 = 9$, and unit reconciliation $0.7213N$ vs $1.4427N$ bits ($N$ nats).
- **Zero `"Weil-type"` contamination:** Confirmed `paper.tex` contains **zero** claims of Weil-type bounds; `LEDGER.md` U8 rightly flags the spurious `"Weil-type"` wording in `docs/registry/GF.toml` (`GF-245`), matching `S0-Audit-Bank-Log-Gemini` §1.7 item 1. (`PRIORITY_AND_READINESS.md` line 46 mentions "short-interval and Weil-type bounds" only as a specialist domain for potential exponential-sum referees, not as an input to Theorem B.)
- **Cross-check with `S0-Audit-Bank-Log-Gemini` (`becdbe4`) and Phase 42 Track C (`2202e53`):**
  - `S0-Audit-Bank-Log-Gemini` (`notes/phase42/s0-audit-bank-log-gemini.md`) ran in parallel with Candidate H and has now independently reconstructed `GF-245` (`sound with explicit minor repairs`, 0 mathematical gaps, zero-float verifier `scripts/phase42_audit_bank_log_gemini.py`). Candidate H's package files still claim that reconstruction is pending and must be updated to cite it — while explicitly preserving that **cross-provider AI reconstruction is not independent human peer review**.
  - Phase 42 Track C ([`notes/phase42/w1-partitions-astra.md`](w1-partitions-astra.md), commit `2202e53`, polylogarithmic banks) is later Phase 42 research **outside the pinned `b4c8865` Phase 41 baseline**. Keeping `paper.tex` cleanly pinned to `b4c8865` is correct and avoids mixing unreviewed Phase 42 work into a baseline-pinned manuscript; only a brief baseline-boundary note in `LEDGER.md` / `PRIORITY_AND_READINESS.md` is needed so readers understand why §10 line 613 states that a polylogarithmic bank bound is open at the pinned baseline.

### 2.2 Findings and Drop-In Repairs (Candidate H)

- **[Moderate `H-M1`] Truncated/garbled sentence in `paper.tex` lines 112–113 (rendered verbatim on `paper.pdf` page 2).**
  - *Location:* `papers/candidate-h-positive-partitions-v1/paper.tex` lines 112–113; `paper.pdf` page 2.
  - *Observed text:* `by this proof and is not claimed to be optimal. Theorem~\ref{thm:A} improves\nElementary variants of the construction give two weaker bounds, both proved below, and delimit what a counting-only argument can reach:`
  - *Drop-in repair:* Replace lines 112–113 with:
    ```latex
    by this proof and is not claimed to be optimal. Theorem~\ref{thm:A} improves two
    weaker bounds proved below by elementary variants of the construction, which also
    delimit what a counting-only argument can reach:
    ```
    and recompile `paper.pdf` on Hail.

- **[Moderate `H-M2`] Proof gap in §7 (`Native radix-six rows` sentinel primes & window size; `Dissections` ternary stream).**
  - *Location:* `papers/candidate-h-positive-partitions-v1/paper.tex` lines 515–518 and 527–531.
  - *Issue:*
    1. For native radix-six rows with free-prime lift $\ell = 3$, line 517 says *"the remaining steps (descent, disjoint stage windows, deadline) are unchanged"*. That fails for **sentinel primes** ($h_{\text{odd}}(p) = p$, e.g. $p = 5, 7, 11, 13, 17, 19, 23, 29$): Section 4's sentinel bank uses $m_k$ and $2m_k$ for odd $k < p$, which breaks oddness under doubling and collides under tripling when $3 \mid k$ (at $p = 5$, only one odd $3$-free ray $k = 1$ exists). Moreover, even non-sentinel banks with $\ell = 3$ lie in $(T_X, 6T_X]$ rather than $(T_X, 4T_X]$. As in `w3-cross-track-exploitation-astra.md` line 99 (reconstructed in `s0-audit-bank-log-gemini.md` §1.6), sentinel primes need $p - 1$ successive $3$-lifts $q 3^a, \dots, q 3^{a+p-2}$ starting above $T_X$, placing all banks in $(T_X, C_0 T_X]$ for the finite constant $C_0 = \max(6, \max_{h_{\text{odd}}(p)=p} 3^{p-1})$ (finite by Remark 3.2), and stage cutoffs must use ratio $R > C_0$ (not $8$).
    2. In `Dissections` line 530, *"Each uses the clean stream of Theorem A for its banks"* is inaccurate for (ii) (`L(1, \chi_{-3})`, ternary dissection in $\Z[1/3]$), which splits off the **ternary** clean stream $\sum 9^{-n}/n$ and applies the radix-3 analog of Theorem A (free lift $\ell = 3$, $B = 9^{-L}$, $p = 2$ as a sentinel prime).
  - *Drop-in repair:*
    - Lines 517–518: replace `and the remaining steps (descent, disjoint stage windows, deadline) are unchanged; no marker is needed.` with `For the finitely many sentinel primes ($h_{\mathrm{odd}}(p)=p$), take $p-1$ successive $3$-lifts $q3^a,q3^{a+1},\dots,q3^{a+p-2}$ starting just above $T_X$ (each gives a unit residue mod $p$, so Lemma~\ref{lem:units} applies). Non-sentinel banks lie in $(T_X,6T_X]$ and all banks lie in $(T_X,C_0T_X]$ for the finite constant $C_0=\max(6,\max_{h_{\mathrm{odd}}(p)=p}3^{p-1})$; taking geometric stage cutoffs with ratio $R>C_0$ keeps stage windows disjoint, and descent and the deadline argument proceed as in Section~\ref{sec:partition} (no marker is needed).`
    - Line 530: replace `Each uses the clean stream of Theorem~\ref{thm:A} for its banks, with the same deadline.` with `Items (i) and (iii) use the dyadic clean stream of Theorem~\ref{thm:A} for their banks; item (ii) uses the ternary clean stream $\sum 9^{-n}/n$ with free lift $\ell=3$, sentinel $p=2$, and the same deadline.`

- **[Moderate `H-M3`] Stale `S0-Audit-Bank-Log-Gemini` pending status across five package files + missing Phase 42 Track C baseline note.**
  - *Location:* `paper.tex` lines 164, 646; `LEDGER.md` U1 (line 78) & U8 (line 85); `VERIFICATION.md` §6 (line 130); `PRIORITY_AND_READINESS.md` §1 (line 17) & §5 (lines 75, 81); `metadata.toml` line 50.
  - *Issue:* All five files state that `S0-Audit-Bank-Log-Gemini` is still running in parallel / pending. In fact, [`notes/phase42/s0-audit-bank-log-gemini.md`](s0-audit-bank-log-gemini.md) (commit `becdbe4`) is complete and returned verdict `sound with explicit minor repairs` (0 mathematical gaps, zero-float verifier `scripts/phase42_audit_bank_log_gemini.py`, and confirmation of U8 that `GF-245` uses zero Weil bounds).
  - *Drop-in repair:*
    - Update `LEDGER.md` U1, `VERIFICATION.md` §6, `PRIORITY_AND_READINESS.md` §5, `metadata.toml` `review_status`, and `paper.tex` lines 164 & 646 to cite `notes/phase42/s0-audit-bank-log-gemini.md` (`becdbe4`) as a completed cross-provider AI reconstruction of Theorem B (`sound with explicit minor repairs`), while **explicitly keeping the disclaimer that cross-provider AI reconstruction is NOT independent human peer review** and keeping human refereeing of §3 Steps 3–5, primary DdSH verification (U2), and a fuller literature search (U6) as blocking release gates.
    - Add a two-sentence baseline-scope note to `LEDGER.md` §4 and `PRIORITY_AND_READINESS.md` §5 stating that `paper.tex` is intentionally pinned to the verified Phase 41 baseline `b4c8865` (hence §10 line 613 reflects the `b4c8865` state regarding polylogarithmic banks) and deliberately excludes later Phase 42 Track C developments ([`notes/phase42/w1-partitions-astra.md`](w1-partitions-astra.md), commit `2202e53`) pending independent review.

- **[Minor `H-m1`] Leibniz determinant bound mislabeled "Hadamard's inequality".**
  - *Location:* `paper.tex` line 274; `LEDGER.md` line 13; `VERIFICATION.md` line 116; `submission/reviewer-packet.md` lines 5, 11.
  - *Issue:* $r!\,(2JpH^{-\alpha})^r$ is the elementary Leibniz expansion bound; Hadamard's inequality gives the sharper $r^{r/2}(2JpH^{-\alpha})^r$.
  - *Drop-in repair:* Replace `By Hadamard's inequality` with `By the Leibniz expansion` (or change $r!$ to $r^{r/2}$ if keeping Hadamard's inequality), and align the companion docs.

- **[Minor `H-m2`] Typo `$v_p \ge -D_p$` instead of `$v_\ell \ge -D_\ell$` in Lemma 4.1 proof (`paper.tex` line 370).**
  - *Drop-in repair:* Change `and $v_p\ge-D_p$ at the other primes $\ell<p$` to `and $v_\ell\ge-D_\ell$ at the other primes $\ell<p$`.

- **[Minor `H-m3`] Implicit $\deg Q \ge 1$ in Step 4 and $l > 3\log l$ in Lemma 3.1 (`paper.tex` lines 280, 320).**
  - *Drop-in repair:* Add `and $\deg Q\ge1$ (since $z_0\ne0$)` at line 280; add `(with $p$ large enough that $l>3\log l$)` to Lemma 3.1 line 320.

- **[Minor `H-m4`] Floor off-by-one in §6(b) (`paper.tex` line 492).**
  - *Issue:* From $y \ge 2\sqrt{p} + 4$, $w = \lfloor y \rfloor$, and $d > w$, one gets $d \ge \lfloor 2\sqrt{p}\rfloor + 5 > 2\sqrt{p} + 4$, not necessarily $d \ge 2\sqrt{p} + 5$ (still amply sufficient for $\lfloor d^2/4 \rfloor \ge p - 1$).
  - *Drop-in repair:* Replace `$d\ge2\sqrt p+5$` with `$d>2\sqrt p+4$`.

- **[Minor `H-m5`] Strict `< 16 N^2` vs weak `\le 16 N^2` alignment with Lean `quadratic_dyadic_partition`.**
  - *Location:* `paper.tex` line 467, `LEDGER.md` line 16, `VERIFICATION.md` line 11 write `< 16 N^2`, whereas Abstract line 59, Theorem D(a) line 116, and Lean `quadratic_dyadic_partition` (`JointArithmeticFrontiers.lean:1395`) state `n \le 16 * N ^ 2`.
  - *Drop-in repair:* Use `M_N \le 16 N^2` uniformly across `paper.tex` line 467, `LEDGER.md` line 16, and `VERIFICATION.md` line 11 so the stated theorem matches the Lean declaration verbatim.

- **[Minor `H-m6`] BibTeX `Stormer` warning and lowercased `D` in `paper.pdf` page 12.**
  - *Location:* `papers/candidate-h-positive-partitions-v1/references.bib` lines 64–72.
  - *Issue:* `$x^2-Dy^2=\pm1$` lacks braces around `{D}`, so `plain.bst` lowercases it to `x^2 - dy^2 = ±1` on page 12 of `paper.pdf`. In addition, `number = {2}` without `volume` in `@article` generates a BibTeX warning.
  - *Drop-in repair:* Write `$x^2-{D}y^2=\pm1$` and either fold `No. 2` into `journal = {Vidensk. Selsk. Skrifter, I. Math.-Naturv. Klasse, No.~2}` (dropping `number`) or record `volume = {1897}` to obtain 0 BibTeX warnings.

- **[Minor `H-m7`] Update `LEDGER.md` U8 to record `S0-Audit-Bank-Log-Gemini` confirmation.**
  - *Drop-in repair:* Note in U8 that `S0-Audit-Bank-Log-Gemini` (§1.7 item 1) independently confirmed `GF-245` uses zero Weil bounds and provided the drop-in fix for `docs/registry/GF.toml` line 3567.

- **[Minor `H-m8`] Stale `git diff b4c8865 HEAD -- NormalityChecker scripts papers` empty claim (`LEDGER.md` line 5, `VERIFICATION.md` line 18).**
  - *Drop-in repair:* Narrow to *"All of `NormalityChecker/` and all cited Phase 41 scripts remain byte-identical to `b4c8865` (commits after `eb33c18` add only `papers/candidate-*` and `scripts/phase42_*.py`)."*

---

## 3. Manuscript 3 — Candidate A (`papers/candidate-a-signed-lambert-v1/`)

**Files audited:** `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `checks/replay_certificates.py`, `metadata.toml`, `byline.tex`, `submission/*` (all 6 files), `paper.pdf`. Cross-checked against [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](s0-audit-automata-ray-lambert-sol.md) (§§5–6: `GF-258`, `GF-253`), [`notes/phase41/w1-signed-octal-binary-astra.md`](../phase41/w1-signed-octal-binary-astra.md), [`notes/phase41/w3-cross-track-exploitation-astra.md`](../phase41/w3-cross-track-exploitation-astra.md), [`notes/phase40/w1-signed-lambert-astra.md`](../phase40/w1-signed-lambert-astra.md), [`notes/phase41/w2-lean-sol.md`](../phase41/w2-lean-sol.md), and the Lean files `SignedLambertAsymmetry.lean`, `SignedBorrowClosure.lean`, `JointArithmeticFrontiers.lean`, `FrontierEscape.lean`, `Base256Lambert.lean`, and `ArithmeticSynthesis.lean`.

### 3.1 Mathematical Audit Summary & Cross-Check Boundary Clarification

- **Clarification of Candidate A scope vs `s0-audit-automata-ray-lambert-sol.md` (`GF-253`, `GF-258`):**
  - Candidate A treats the **signed** Lambert series $E_+(2^k) = \sum (2^{kn}+1)^{-1}$ and $E_+^*(2^k) = \sum \mu(n)^2/(2^{kn}+1)$ (`GF-66`, `GF-176`, `GF-188`, `GF-191`, `GF-209`, `GF-224`, `GF-231`, `GF-252`, `BA-108`, `BA-117`, `BA-118`): binary simple nonnormality at $k \ge 16$ (ordinary) and $k \ge 15$ (squarefree), base-16 arithmetic cost $B \le 2.026393745 < 33/16$ (TV $\ge 0.009026563$), and the signed octal `BA-118` 98% circulation barrier.
  - Neither `GF-253` (critical **unsigned** squarefree $E^*(2) = \sum \mu(n)^2/(2^n - 1)$, $D^+ \le 0.996864033$ — which belongs to **Candidate D**) nor `GF-258` (binary ternary-ray pair $(T_1, T_2)$ — which belongs to **Candidate B**) is part of Candidate A. (Note: the figure `0.996393` mentioned in the review brief does not occur anywhere in the repository; it appears to blend `0.996864033` from `GF-253`/Candidate D with `2.026393745` from `GF-231`/Candidate A.)
  - **Audit coverage consequence:** Because `s0-audit-automata-ray-lambert-sol.md` reconstructed `GF-253` and `GF-258` (both `sound`) rather than Candidate A's `GF-176`–`GF-231`/`GF-252`/`BA-118`, Candidate A's analytic sections (§4 one-third law, §5 descent, §6 Halász phase transfer, §7 barriers) rely on earlier Phase 36–41 cross-provider reviews plus the kernel-verified finite lemmas and exact rational replays, with no Phase 42 Stage 0 fresh proof reconstruction yet. This reinforces keeping Candidate A gated on independent human specialist review.
- **Core theorem and proof audit:**
  - *Prop. 2.1 (Signed coefficients):* Both $c(m) = (1-a)\tau(u) = \tau(m)\ind_{2\nmid m} - \tau(m/4)\ind_{4\mid m}$ and squarefree $c^*(m) \in \{2^{\omega(u)}, 0, -2^{\omega(u)+1}\}$ are **sound** (kernel-verified for $c(m)$, replayed for $m \le 3000$).
  - *Prop. 3.1 (Digit identity & prefix conservation):* **Sound** (checked line-by-line against `SignedBorrowClosure.lean:122`; one minor inequality-direction slip in line 171 noted in `A-m1`).
  - *Lemma 4.1 (Isolated atom forces $0^L$ / $1^L$) & §4.3–4.4 (One-third law, cubic minorant $p_3$, integral $3526006879/6936000000 > 1/2$):* **Sound** (checked every step of Lemma 4.1; two localized typos in §4.2 intuition noted in `A-M3`).
  - *§5 (Descent $78 \to 16$):* Verified the marked three-tag selector inequality $\frac{2P}{1-A} + 2z \ge 1$ for $A = 1/n$ (attained identically on $z \in [0, A]$ by extreme point $(A, \dots, A, A-z)$ and strictly $> 1$ for $z > A$). **Sound.**
  - *§6 (Radix floors, Prop. 6.3, Prop. 6.4, Theorem C):* Verified cyclic carry inequalities for $\pi_+ = (2,1,2,1), \pi_- = (1,2,4,2)$, exact hexadecimal free-end costs `[0,2,1,3,2,4,3,2,1,3,2,4,3,2,1,0]` with mean $33/16$, TV bound $(33/16 - 2.026393745)/4 = 0.00902656375 > 0.009026563$ using $|\EE_\nu g - \EE_U g| \le 4\,\mathrm{TV}(\nu, U)$ for $g \in [0, 4]$, squarefree pile compression ($m = 2^{40}$, NAF length $\le \frac{3}{2}m + \log_2 m + 1 \implies$ weight $\le \frac{3}{4}m + O(\log m) < m$), and stretches $k = 1, 2$ barrier ($\kappa_w(\ell) \le 1/3 < 3/(4k)$). **Sound.**
  - *§7 (Barriers, Theorem D):* Symmetric cone (widths 1–4), period-3 margin, all-period 98% octal circulation (38 states, 77 edges, 2,000,000 digits), and matching saving (`> 2.01 × 10^{-28}`) match `GF-252`/`BA-118` quantitatively, **except** for the misattributed Lean lemmas and Granville–Soundararajan Cor. 1 boundary detailed in `A-M2` and the dropped $\{2,3\}\subseteq S$ hypothesis in §9 (`A-M1`).
  - *Lean line anchors:* All **23 linked anchors** in `VERIFICATION.md` / `paper.tex` + all **7 additional named declarations** (`coefficient_pos_of_odd`, `coefficient_zero_of_mod_four`, `coefficient_neg_of_four_dvd`, `periodic_weighted_signed_normalization`, `carry_potential_telescopes`, `asymmetric_carry_minima_exact`, `asymmetric_free_end_minimum`) verified verbatim against `NormalityChecker/*.lean` at `b4c8865`.

### 3.2 Findings and Drop-In Repairs (Candidate A)

- **[Moderate `A-M1`] Dropped hypothesis $\{2, 3\} \subseteq S$ and wrong external input `[7]` on companion `200/(411k)` bound (`paper.tex` line 366).**
  - *Location:* `papers/candidate-a-signed-lambert-v1/paper.tex` line 366 (`§9 A companion bound, not a digit result for E_+`).
  - *Issue:*
    1. States `the second backward difference series \prod_{p\in S}(1-S_p)^2 E(Q) with coefficient \tau(m)\ind_{(m,\prod S)=1}, has binary one-frequency at most 200/(411k) < 1/2 for every k\ge 1` without defining $S_p E(Q) = E(Q^p)$, without setting $Q = 2^k$, and — critically — **dropping the load-bearing hypothesis $\{2, 3\} \subseteq S$**! Without $2, 3 \in S$, the bound is false (e.g., $S = \emptyset$ gives $E(2) > 1$, and $S = \{5\}$ has support density $4/5 > 1/2$).
    2. Wrongly attributes the Euler-product transfer to `\cite{GS1999}` (`[7]`, Granville–Soundararajan). Per [`notes/phase41/w1-signed-octal-binary-astra.md`](../phase41/w1-signed-octal-binary-astra.md) line 157, the proof uses only CRT, a uniformly integrable divisor envelope, and nonnegative carrying — zero Halász or Granville–Soundararajan input.
  - *Drop-in repair:* Replace line 366 with:
    ```latex
    \paragraph{A companion bound, not a digit result for $E_+$.}
    For any finite set of primes $S$ containing $2$ and $3$, with $S_pE(Q):=E(Q^p)$ and $Q=2^k$,
    the second backward-difference series $\prod_{p\in S}(1-S_p)^2E(2^k)$ has coefficient
    $\tau(m)\ind_{(m,\prod S)=1}$ and binary one-frequency at most $200/(411k)<1/2$ for every
    $k\ge1$ (GF-252; the rational inequality is kernel-verified as
    \leanref{ArithmeticSynthesis}{L1308}{\texttt{divisor\_\allowbreak{}difference\_\allowbreak{}binary\_\allowbreak{}bound}},
    and the Euler-product transfer is a paper proof using CRT, a uniformly integrable divisor
    envelope and nonnegative carrying, with no Hal\'asz input). This is a statement about a
    different series and decides nothing about $E_+(2^k)$.
    ```

- **[Moderate `A-M2`] Misattributed Lean boundary-flux lemmas and inaccurate Granville–Soundararajan Cor. 1 boundary (`paper.tex` Table 1 & §7.3, `LEDGER.md`, `VERIFICATION.md`).**
  - *Location:* `paper.tex` lines 111, 115, 347, 349; `LEDGER.md` lines 23, 36, 60; `VERIFICATION.md` lines 39, 69.
  - *Issue:*
    1. `paper.tex` line 347 and `LEDGER.md` line 36 attach `discrete_boundary_flux` (`ArithmeticSynthesis.lean:1196`) and `source_boundary_flux` (`ArithmeticSynthesis.lean:1214`) to **Theorem D(c)** (the 38-state octal 98% Euler-tour circulation `BA-118`). In `NormalityChecker/ArithmeticSynthesis.lean` (`section PackedCarries`) and `notes/phase41/w2-lean-sol.md` lines 50 & 54, those two lemmas prove discrete summation-by-parts for source-displacement flux — which enters the endpoint-count / distance-sum transport in `GF-253` and the packing mechanism of **Theorem D(d)** (`w3-cross-track-exploitation-astra.md` line 19), NOT the Euler-tour circulation of Theorem D(c)!
    2. `paper.tex` line 349 writes *"The matching count rests on a Halász-type bound [7] (External input) in a binary companion..."* — conflating `GF.toml`'s scope note with Theorem D(d). Per `notes/phase41/w1-signed-octal-binary-astra.md` lines 15–24, **Granville–Soundararajan 1999 Cor. 1** (`arXiv:math/9911246v1`, `[7]`) supplies the quantitative Halász bound for **least-bit phase equidistribution** (used in Proposition 6.4 / Theorem C(a) base-16 and $\ell \ge 5$, Theorem D(a)–(c)'s uniform phase supply $\mu_s(n)/3$, and §7.4), whereas the matching count (`> 2.01 × 10^{-28}`) in Theorem D(d) rests on the fixed-tag local Gaussian factorial comparison + suffix sieve (Mertens estimates). Conversely, Table 1 row `Thm. C(a)` (line 111) omits `[7]` even though line 297 explicitly cites `\cite{Halasz1968,GS1999}` for Prop. 6.4!
  - *Drop-in repair:*
    - In `paper.tex` line 347, remove the clause attributing `discrete_boundary_flux` and `source_boundary_flux` to Theorem D(c)'s circulation; instead cite them in Theorem D(d) (line 349) as the finite summation-by-parts identities underlying the endpoint-count / displacement-flux bound (or note explicitly that Theorem D(c) has no Lean formalization).
    - In `paper.tex` line 349, replace `The matching count rests on a Hal\'asz-type bound~\cite{GS1999} (External input) in a binary companion and is a \evidence{paper proof} with \evidence{finite certificates}.` with `The matching count uses the fixed-tag local Gaussian factorial comparison and suffix sieve (Mertens estimates) and is a \evidence{paper proof} with \evidence{finite certificates}; Granville--Soundararajan~\cite{GS1999} Cor.~1 enters through the least-bit phase equidistribution of Section~\ref{sec:radix} that supplies the phase-uniform atom density $\mu_s(n)/3$ in parts (a)--(c).`
    - In Table 1 (`paper.tex` lines 111–115), add `\cite{GS1999}` Cor. 1 alongside Halász `\cite{Halasz1968}` in rows `Thm. C(a)`, `Thm. C(b,c)`, `Thm. D(a,b)`, and `Thm. D(c,d)` (specifically for the least-bit phase law), and update `LEDGER.md` lines 28, 36, 39, 60 and `VERIFICATION.md` lines 39, 69 to match.

- **[Moderate `A-M3`] Two localized mathematical typos in §4.2 (`paper.tex` lines 199 & 203) and wrong journal name for Halász (1968) in `LEDGER.md` line 59.**
  - *Location:* `papers/candidate-a-signed-lambert-v1/paper.tex` lines 199, 203; `LEDGER.md` line 59.
  - *Issue:*
    1. Line 199: `moves the source one column to the right` — inverted! Increasing $v_2(c(m))$ by $1$ decreases $q(m) = km - v_2(c(m))$ by $1$, moving the source one column **to the left** (more significant bit: $2 \cdot 2^{-km} = 2^{-(km-1)}$).
    2. Line 203: `is \lambda_-\cdot\frac{4k}3\cdot\frac1k=\frac13` — spurious factor $\frac{1}{k}$! Since $\lambda_- = 1/(4k)$, $\lambda_- \cdot \frac{4k}{3} = \frac{1}{3}$ directly (the extra $1/k$ yields $1/(3k)$).
    3. `LEDGER.md` line 59: writes `Halász, Acta Arith. 1968` instead of `Halász, Acta Math. Acad. Sci. Hungar. 1968` (`references.bib` line 74 is correct).
  - *Drop-in repair:* Change `to the right` → `to the left` (line 199), change `\lambda_-\cdot\frac{4k}3\cdot\frac1k=\frac13` → `\lambda_-\cdot\frac{4k}3=\frac13` (line 203), recompile `paper.pdf` on Hail, and fix `Acta Arith.` → `Acta Math. Acad. Sci. Hungar.` in `LEDGER.md` line 59.

- **[Minor `A-m1`] Swapped strict/non-strict inequalities in Proposition 3.1 proof (`paper.tex` line 171).**
  - *Issue:* Writes `P_j - M_j > -M_j \ge -\lfloor M_j \rfloor - 1`; when $P_j = 0$, $P_j - M_j = -M_j$, while $-M_j > -\lfloor M_j \rfloor - 1$ is always strict.
  - *Drop-in repair:* Change to `P_j - M_j \ge -M_j > -\lfloor M_j \rfloor - 1`.

- **[Minor `A-m2`] Readiness classification scale inconsistency (`PRIORITY_AND_READINESS.md` line 9).**
  - *Issue:* Invents an A/B/C/D scale and falsely states *"the repository contains no earlier definition"* (see Cross-Cutting `X-1` above).
  - *Drop-in repair:* Reference `papers/CANDIDATES.md`'s Categories 2–4 scale and state **Category 2 (ready for targeted specialist review) / gated Category 3 (not ready for journal submission)** (keeping the four substantive gating reasons unchanged).

- **[Minor `A-m3`] One-clause compression in Theorem C(b) NAF weight bound (`paper.tex` line 310).**
  - *Drop-in repair:* Expand `(it has length at most 3m/2+\log_2m+1)` to `(it has length at most 3m/2+\log_2m+1, and nonadjacency forces weight at most \lceil(3m/2+\log_2m+1)/2\rceil < m for m=2^{40})`.

- **[Minor `A-m4`] Open-problem item (4) wording (`paper.tex` line 364).**
  - *Issue:* States *"Fixed-$k$ upper and lower digit discrepancy statements $D^+ < 1$ and $D^- > 0$ for $E_+(2^k)$ are not addressed here."* For $k \ge 16$, Theorem B's $f_0^- > 1/2$ already forces $D^-(E_+(2^k); 2) \ge f_0^- - 1/2 > 0$ via $[0, 1/2)$.
  - *Drop-in repair:* Rephrase to *"Quantitative fixed-$k$ upper discrepancy bounds $D^+ < 1$ (and lower discrepancy $D^- > 0$ for $k \le 15$) are not addressed here."*

- **[Minor `A-m5`] Residual first-moment phrasing (`paper.tex` line 316).**
  - *Drop-in repair:* Replace `(first moment minus retained mass)` with `(upper first moment minus retained first-moment mass $\sum_n n\,\underline\mu_\sigma(n)$)`.

- **[Minor `A-m6`] Scope wording for `checks/replay_certificates.py` in `VERIFICATION.md` line 48.**
  - *Issue:* `replay_certificates.py` recomputes the hexadecimal floor `33/16` from scratch, but takes the arithmetic cost bound `2.026393745` and `tv_numer` as quoted inputs from `GF-231` (as the script itself honestly comments).
  - *Drop-in repair:* Clarify in `VERIFICATION.md` line 48 that `replay_certificates.py` recomputes `33/16` from scratch and checks the TV inequality against the `GF-231` certified cost bound `2.026393745` (whose full prime-convolution certificate is in `scripts/phase40_signed_lambert_astra.py`).

---

## 4. Deliverable 4 — Candidate G Outline (`notes/phase42/p2-candidate-g-outline-sonnet.md`)

**File audited:** [`notes/phase42/p2-candidate-g-outline-sonnet.md`](p2-candidate-g-outline-sonnet.md). Cross-checked against [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](s0-audit-automata-ray-lambert-sol.md) (§4: `GF-256`), [`notes/phase41/w1-euler-automata-astra.md`](../phase41/w1-euler-automata-astra.md), and [`docs/registry/GF.toml`](../../docs/registry/GF.toml) (`GF-256`, lines 3783–3797).

### 4.1 Audit Summary

- **Organizational boundary with Candidate I (§2):** **Sound and cleanly enforced.** Keeps general quadratic-exponent automaton theory, sharp denominator ceiling $b^k \le d+1$ (`BA-124`), Jacobi dilations, and same-$q$ joint laws (`9/16`, `5/9`) in Candidate I; assigns Euler-specific arithmetic, the `D^j E^3(1/2)/(3e)` family, the irrational mixed-series frequency `5/12 + √3/72` (`{Y}`) / `7/12 - √3/72` (`|Y|`), the denominator-17 Euler law, `BA-125`, lattice thetas, and `E_2^2` barriers to Candidate G.
- **Recommended G1/G2 split (§5):** **Sound.** Splitting exact classifications (`G1`, §§2–6) from mostly Conditional/Open lattice-theta and `E_2^2` material (`G2`, §§7–10) and gating G1 on Candidate I's stability is well judged.
- **`GF-256` repairs (§3 and §4 item 5):**
  - The **`{Y}` vs `|Y|` repair** (`5/12 + √3/72` for fractional part `{Y}`, `7/12 - √3/72` for magnitude `|Y|`) is accurately incorporated in §4 item 5 (line 40).
  - The **`"even-order"` wording repair** (§3, lines 24–30) cleanly explains the parity mix-up (`ord_{3e} 2` even vs `ord_e 2` odd, order-two normality fails) and flags both stale Phase 41 notes and the `GF-256` registry title.
  - **However**, two Moderate mathematical defects remain: (1) line 26 gives the **wrong example parameter `e = 3·7^a, 3·23^a`** (where `ord_e 2` is EVEN!); (2) lines 16 and 39 **miss the second explicit repair from `s0-audit-automata-ray-lambert-sol.md` line 62**, overclaiming zero-drift at odd prime powers across all three of $E, E^3, \theta_3$ (when $\theta_3(1/2)/7$ has nonzero forcing-period drift $4 \pmod 7$).

### 4.2 Findings and Drop-In Repairs (Candidate G Outline)

- **[Moderate `G-M1`] Missed second `GF-256` explicit repair from `s0-audit-automata-ray-lambert-sol.md` §4 (zero-drift scope fails for $\theta_3$).**
  - *Location:* `notes/phase42/p2-candidate-g-outline-sonnet.md` lines 9, 16, 39.
  - *Issue:* Lines 16 and 39 state *"explicit zero-drift at odd prime powers"* alongside *"every denominator coprime to $b$"* for $E, E^3, \theta_3$. As proved in `s0-audit-automata-ray-lambert-sol.md` line 62 (and `w1-euler-automata-astra.md` lines 27, 39), the odd-local-factor zero-drift involution argument applies **only to $E$ and $E^3$ at odd prime powers**, and **fails for unary $\theta_3$** (counterexample: $\theta_3(1/2)/7$ has normalized forcing-period sum $4 \not\equiv 0 \pmod 7$) and general even coprime $d$ (which require the forcing-period drift-copy / atom-splitting closure).
  - *Drop-in repair:*
    - Line 16: replace `explicit zero-drift at odd prime powers` with `explicit zero-drift at odd prime powers for E and E³ (and forcing-period drift closure / atom splitting for unary θ₃ and even coprime d)`.
    - Line 39: replace `Zero drift at odd prime powers, CRT synchronization, the oriented-site classification, atom splitting for even d.` with `Zero drift at odd prime powers for E and E³ (restricting the involution proof to those two Euler streams; unary θ₃ such as θ₃(1/2)/7 has nonzero forcing-period drift 4 mod 7 and uses the general drift-copy / atom-splitting closure alongside even coprime d), CRT synchronization, and the oriented-site classification.`

- **[Moderate `G-M2`] Wrong parameter `e` in the `D^j(E^3)(1/2)/(3e)` example (`line 26`).**
  - *Location:* `notes/phase42/p2-candidate-g-outline-sonnet.md` line 26.
  - *Observed text:* `Examples e = 3·7^a, 3·23^a come from ord_{7^a} 2 and ord_{23^a} 2 being odd.`
  - *Issue:* Because $\operatorname{ord}_3(2) = 2$ is even, $\operatorname{ord}_{3 \cdot 7^a}(2) = \operatorname{lcm}(2, \operatorname{ord}_{7^a}(2))$ is **even**, violating the theorem's hypothesis `ord_e 2` odd (and giving denominator $3e = 9 \cdot 7^a$ instead of $3 \cdot 7^a$). In `w1-euler-automata-astra.md` line 49, `3·7^a` and `3·23^a` are the **denominators `3e`**, corresponding to `e = 7^a` and `e = 23^a`!
  - *Drop-in repair:* Replace `Examples e = 3·7^a, 3·23^a come from ord_{7^a} 2 and ord_{23^a} 2 being odd.` with `Examples e = 7^a, 23^a (giving denominators 3e = 3·7^a, 3·23^a) come from ord_{7^a} 2 and ord_{23^a} 2 being odd.`

- **[Minor `G-m1`] Cross-reference Stage 0 reconstruction of `GF-256` in §5 Gate (i).**
  - *Drop-in repair:* Note in §5 Gate (i) (line 55) that [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](s0-audit-automata-ray-lambert-sol.md) (§4) independently reconstructed the `5/12 + √3/72` (`{Y}`) / `7/12 - √3/72` (`|Y|`) area calculation and zero-drift boundary as `sound with explicit repairs` (AI review only; independent human verification remains Gate (i)).

- **[Minor `G-m2`] Note remaining `GF-256` registry-statement repairs in §3 line 30.**
  - *Drop-in repair:* Add to line 30 that when `docs/registry/GF.toml` is next edited, `GF-256`'s `statement` (line 3789) should also adopt both `s0-audit-automata-ray-lambert-sol.md` §4 repairs: name `{Y}` vs `|Y|` explicitly for `5/12 + √3/72`, and restrict the zero-drift justification to `E, E³` at odd prime powers.

---

## 5. Deliverable 5 — First-Four-Published-Papers Audit (`notes/phase42/p3-published-papers-audit-sonnet.md`)

**File audited:** [`notes/phase42/p3-published-papers-audit-sonnet.md`](p3-published-papers-audit-sonnet.md). Cross-checked against [`papers/alphaxiv-records.toml`](../../papers/alphaxiv-records.toml), [`papers/RELEASES.md`](../../papers/RELEASES.md), [`papers/manifest.toml`](../../papers/manifest.toml), the four archived `metadata.toml` / `paper.tex` / `references.bib` / `paper.pdf` files, [`papers/07-synthetic-expansions-v2/CHANGES.md`](../../papers/07-synthetic-expansions-v2/CHANGES.md), [`docs/principal-results.md`](../../docs/principal-results.md), and [`docs/registry/GF.toml`](../../docs/registry/GF.toml).

### 5.1 Cross-Check Summary

- **Identification of the first four externally published papers (§1):** **100% accurate.** Matches `papers/alphaxiv-records.toml` verbatim: Paper VI (`06-multiplicative-lambert`, v1.0), Paper I (`01-stoneham-polynomials-v2`, **v2.0**), Paper VII (`07-synthetic-expansions`, v1.0), Paper X (`10-discrepancy-arithmetic`, v1.0), all published 26 November 2026 under `manuscripts-v2.0.0` (`83b19741a2caae1f1c0fdbcd48646524ba99b788`, Lean pin `e4809cf561573aef588e6ffc491a35cdb79fd9ec`). All four PDF SHA-256 digests were recomputed and match `papers/RELEASES.md` and `p3-published-papers-audit-sonnet.md` identically.
- **Errata check & Paper VII `lem:freeze` audit (§4, line 65):** **Verified accurate.** Directly read `papers/07-synthetic-expansions/paper.tex` line 921 (`\label{lem:freeze}`): it indeed hypothesizes $J(n) \ge L + L/d$ (which implies $J \ge L$), so the Phase 21 `J \ge L` omission does **not** affect the published Paper VII v1.0 archive. No recorded erratum invalidates any principal theorem of Papers VI, I v2.0, VII, or X.
- **Manai (`arXiv:2508.09319`) citation gap check:** **Verified accurate on all four archives.** Zero occurrences of `Manai` in `paper.tex` or `references.bib` across all four archived papers (`06`, `01-v2`, `07`, `10`). Flagging Manai for Paper I's priority paragraph is well scoped.
- **Strongest later results & revision recommendations (§§2–6):** **Substantively sound** across all four papers (VI → new sequel preferable; I v2.0 → minor revision to cite Manai & add degree-129 certificate; VII v1.0 → v2.0 revision already drafted, needs typesetting and human read; X v1.0 → no revision needed, new paper preferable for `GF-198`/`GF-200`).
- **One Moderate factual error found:** In §4 (Paper VII), the audit read only the superseded **26 November** table in `papers/07-synthetic-expansions-v2/CHANGES.md` and missed the **27 November split section** (lines 5, 95–142), producing three inaccurate statements about the current `07-synthetic-expansions-v2/` draft (`P3-M1`).

### 5.2 Findings and Drop-In Repairs (Published-Papers Audit)

- **[Moderate `P3-M1`] Misread `papers/07-synthetic-expansions-v2/CHANGES.md` (missed the 27 November split moving `Manai25` and `ProtectedPole` to Paper XII).**
  - *Location:* `notes/phase42/p3-published-papers-audit-sonnet.md`, lines 67, 69, 71.
  - *Issues (verified directly against `papers/07-synthetic-expansions-v2/CHANGES.md` lines 5, 67, 111, 122, 140–141 and `07-synthetic-expansions-v2/references.bib`):*
    1. Line 67 lists `ProtectedPole (commit 347ec3f, per the draft's CHANGES.md)` as new Lean formalization in the v2 draft. In fact, `CHANGES.md` lines 111 & 140 explicitly state that **`ProtectedPole` was dropped from `07-synthetic-expansions-v2/`** when §9 moved to Paper XII (only a stale `% comment` at `07-synthetic-expansions-v2/paper.tex` line 13 mentions it).
    2. Line 69 states *"The draft v2's CHANGES.md records that it adds comparisons with Manai (arXiv:2508.09319), Titchmarsh, ... and states that no priority is claimed for normal numbers with a prescribed irrationality exponent as such."* In fact, `CHANGES.md` lines 111 & 122 state that **`Manai25` was removed from `07-synthetic-expansions-v2/references.bib`** and the Manai / irrationality-exponent comparisons moved to companion draft Paper XII (`papers/12-all-prime-normality-exponents/`), leaving only a one-sentence cross-reference pointer at `paper.tex` line 271 (and 0 `Manai` entries in `07-synthetic-expansions-v2/references.bib`).
    3. Line 71 states *"Its own CHANGES.md says that the 27 November draft has not been typeset, that the new material rests on source arguments with one cross-provider review each, and that the assembled manuscript has not been reviewed as a whole."* More accurately, the 26 November assembled draft **did** receive a full cross-model review (`notes/phase22/reviews/paper-vii-v2-review.md`, `ACCEPT AFTER REVISION`: 0 Critical, 6 Major, 12 Minor, all answered in full); it is the **27 November post-split Phase 23 additions** that have only source-note reviews and no re-review of the reassembled manuscript (`CHANGES.md` lines 67, 141).
  - *Drop-in repair:*
    - Line 67: replace `` `ProtectedPole` (commit `347ec3f`, per the draft's CHANGES.md); `` with `` (`ProtectedPole` at commit `347ec3f` was moved out of `07-synthetic-expansions-v2/` into companion Paper XII in the 27 November split, per `CHANGES.md` lines 111 and 140); ``.
    - Line 69: replace the second sentence with: `In the 26 November draft of v2, CHANGES.md added comparisons with Manai (arXiv:2508.09319) and irrationality-exponent results, but the 27 November split moved §9, the Manai25 bibliography entry, and the irrationality-exponent comparison into companion draft Paper XII (papers/12-all-prime-normality-exponents/), leaving only a pointer sentence in 07-synthetic-expansions-v2/paper.tex (§1, line 271) and keeping Titchmarsh, Hooley, Landau, Bambah–Chowla, Selberg–Delange, Wooley, DEKKM, and Ghidelli in v2.`
    - Line 71: replace `that the new material rests on source arguments with one cross-provider review each, and that the assembled manuscript has not been reviewed as a whole` with `that the 26 November assembled draft completed a full cross-model review (paper-vii-v2-review.md, ACCEPT AFTER REVISION, answered in full), while the 27 November post-split Phase 23 additions rest on source-note reviews and have not been re-reviewed as an assembled whole`.

- **[Minor `P3-m1`] Clarify Lean vs `docs/principal-results.md` line numbers (§3 line 40, §4 line 58, §5 line 75).**
  - *Issue:* Line 40 writes `PeriodicPolynomialNormal.coprime_polynomial_statement_checked, L166 in the principal-results record`; `L166` (and `L436`, `L343`, `L1486` in §§4–5) are line numbers in the respective `NormalityChecker/*.lean` files as cited by `docs/principal-results.md` (not line numbers inside `docs/principal-results.md`).
  - *Drop-in repair:* Write `(Lean L166, linked from docs/principal-results.md)` (and similarly `Lean L436`, `Lean L343`, `Lean L1486`).

- **[Minor `P3-m2`] Line-match vs token-match clarification in Paper VI grep count (§2 line 34).**
  - *Issue:* `Sude 14` counts matching **lines** across `paper.tex` (5 lines) and `references.bib` (9 lines); raw token occurrences are 16 because one citation line contains two `Sude*` keys.
  - *Drop-in repair:* Change `14 occurrences` to `14 matching lines`.

- **[Minor `P3-m3`] Minor completeness additions for Paper I (`GF-260` mixed products) and Paper VI (`GF-237`–`GF-239`/`GF-256`).**
  - *Drop-in repair:* In §3 line 46, note that `GF-260` also proves `D^- = 0` and cluster set `[0, D^+]` for the mixed product $\alpha(2,3)\alpha(2,5)$ alongside `GF-241`'s `4/11 + 2.85·10^{-30}` bound. In §2 line 28, mention `GF-237`/`GF-239`/`GF-256` (Candidate G) as later repository progress on the $\theta_3(1/2)^2$ / Euler-square side that leaves Paper VI v1.0 unchanged.

---

## 6. Consolidated Pre-Release Action Checklist (Priority Order)

1. **Candidate H (`H-M1`, `H-M2`, `H-M3`):** Fix the truncated sentence on `paper.tex` lines 112–113 (and rebuild `paper.pdf` on Hail), add the sentinel-prime $(p-1)$-lift / $C_0$ / stage-ratio $R > C_0$ paragraph and ternary clean-stream note in §7, and update the five stale `S0-Audit-Bank-Log-Gemini` status lines plus a Phase 42 Track C baseline-boundary note.
2. **Candidate A (`A-M1`, `A-M2`, `A-M3`):** Restore $\{2,3\}\subseteq S$ and remove the erroneous `GS1999` attribution on line 366, fix the `discrete_boundary_flux`/`source_boundary_flux` and `GS1999` Cor. 1 boundaries in Table 1 / §7.3 / `LEDGER.md` / `VERIFICATION.md`, fix the two §4.2 typos (`to the left` and removing `\cdot 1/k`) and rebuild `paper.pdf` on Hail, and fix `Acta Arith.` → `Acta Math. Acad. Sci. Hungar.` in `LEDGER.md`.
3. **Candidate I (`I-M1`, `I-M2`):** Add the missing 6-file `submission/` draft folder + `README.md`, add *"each with infinitely many nonzero terms"* to Theorem C and `$0 \le u < O$` to Lemma 4.1, and rebuild `paper.pdf` on Hail.
4. **Candidate G Outline (`G-M1`, `G-M2`):** Fix `e = 7^a, 23^a` (for denominator `3e`) on line 26 and restrict the zero-drift involution claim on lines 16 & 39 to `E, E³` at odd prime powers per `s0-audit-automata-ray-lambert-sol.md` §4.
5. **Published-Papers Audit (`P3-M1`):** Correct lines 67, 69, and 71 to reflect the 27 November split of `07-synthetic-expansions-v2/` into Paper XII (`Manai25` and `ProtectedPole` moved to Paper XII; 26 Nov assembled draft reviewed in `paper-vii-v2-review.md`).
6. **Cross-cutting (`X-1`):** Align Candidate A's readiness label (`B`) onto `papers/CANDIDATES.md`'s Categories 2–4 scale (**Category 2 / gated Category 3**) so all three Campaign VIII candidates share one uniform readiness rubric.

**Final Reminder:** **Cross-provider AI review is not independent human peer review.** Completing items 1–6 makes all three manuscript packages internally consistent, mathematically clean, and ready for **targeted independent human specialist review (Category 2)** — not for unrefereed journal submission or public announcement without owner sign-off and specialist refereeing.
