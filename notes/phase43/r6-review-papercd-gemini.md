# Phase 43 Cross-Provider Manuscript Audit (`R6-PaperCD-Gemini`)

- **Reviewer:** Gemini (`R6-PaperCD-Gemini`, cross-provider adversarial review).
- **Reviewed commit:** `2c2469ff87a2d7d0217e3702892926fa8393bdf1` (branch `research/phase-43-intrinsic-discovery-release`, worktree `t3-1f9db3fa-28917985b58fa5bc`).
- **Reviewed packages (`W1-P2-PaperCD-Sonnet`):**
  1. **Paper C** — `papers/candidate-j-automatic-discrepancies-v1/` (18-page Hail PDF, 16 files).
  2. **Paper D** — `papers/candidate-a-signed-lambert-v2/` (19-page Hail PDF, 16 files).
- **Epistemic disclaimer:** **Cross-provider AI review is not independent human peer review.** Every finite check reported below certifies only its stated finite domain; infinite proofs, external analytic inputs, and priority assessments remain subject to independent human specialist peer review. No manuscript, script, Lean, registry, or benchmark file was modified by this audit.

---

## 0. Executive Summary and Verdicts

| Package | Verdict | Critical | Moderate | Minor | PDF Pages / Bytes / SHA-256 Match |
|---|---|---:|---:|---:|---|
| **Paper C** (`candidate-j-automatic-discrepancies-v1`) | **Sound with repairs** | **0** | **1** | **7** | 18p / 586,436 B / exact match |
| **Paper D** (`candidate-a-signed-lambert-v2`) | **Sound with repairs** | **0** | **1** | **4** | 19p / 562,215 B / exact match |

**Protected-file and pin integrity (PASS).**
- `git show --stat 2c2469f` confirms commit `2c2469f` touches **only** the 32 new files under `papers/candidate-j-automatic-discrepancies-v1/` and `papers/candidate-a-signed-lambert-v2/`.
- `git diff 20df915..2c2469f` confirms **zero edits** to `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/candidate-a-signed-lambert-v1/`, `papers/RELEASES.md`, `papers/CANDIDATES.md`, archived manuscripts, or git tags.
- Both packages are cleanly pinned to the verified Phase 42 baseline `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f655c9362c70478028b3d3f03fd16108d6`). All 5 pinned repository paths cited in URLs exist at `20df915`, and all **28 Lean 4 line anchors** cited in Paper D match `20df915` verbatim.
- **Phase 43 Track H pin discipline (Paper D):** Phase 43 Wave I's new arbitrarily-many-source octal packet theorem (`notes/phase43/w1-lambert-frontiers-sol.md` §6, H3: $(L+4)$-source packet of span $3L+2$ saving 7 with every proper subset saving 0, audited `Sound` by `R2-Gemini` in commit `2f5c97e`) is **cleanly outside** Paper D's `20df915` pin, with zero post-pin leakage. Keeping Paper D strictly pinned to `20df915` is good release discipline; H3 belongs in a future post-Phase-43 revision (or a clearly segregated post-pin remark if the owner later wants a forward pointer).

---

## 1. Paper C Audit — `papers/candidate-j-automatic-discrepancies-v1/`

### 1.1 Mathematical Fidelity and Proof Verification

Audited `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `submission/ALPHAXIV_SETUP.md`, `independent_check.py`, `metadata.toml`, `README.md`, `byline.tex`, `submission/*`, and `paper.pdf` against `GF-279`, `GF-280`, `BA-135`, and Phase 42 review `notes/phase42/r6-review-wildcard-gemini-sol.md`.

1. **Theorem A (Finite-Depth Extremal-Endpoint Principle, §2, lines 62–68, 138–165):** Sound. Lemma 2.1's uniform convergence via finite CDF mesh, arc-complement symmetry, and atomless reflection invariance are airtight. Theorem 2.2's last-$m$ selection $t \le M_m$, $t > M_{m+1}$ works cleanly across ties and internal gaps, and Remark 2.4 properly notes that unique ergodicity + atomless $\nu$ already exclude eventually constant tails. All Phase 42 R6 §1 repairs are incorporated ("continuous", not "nowhere-differentiable"; endpoint bounds without interior monotonicity).
2. **Theorem B (Thue–Morse two-digit law and Mahler's reciprocal $Y_b$, §3, lines 70–82, 167–216):** Sound. Lemma 3.1's unique alignment for $L \ge 4$, band floor $m(L) = 1/(3\cdot 2^k)$ on $2^{k-1}+1 < L \le 2^k+1$, sharpness via trimmed $\sigma(v)$, and thresholds $L_0 = 5$ ($b = 2$), $L_0 = 2$ ($b \ge 3$) are complete. Lemma 3.2's six lexicographic extremal words, Theorem 3.3's antisymmetry on $[0, \Delta/(b-1)]$, direct $b=3,4,5$ and $b\ge 6$ inequalities for $a_{01} - x_{\min}$, and Corollary 3.4's three regimes ($D_\infty(Y_2;2) = Y_2$ fixed point via $Y_2 = 2 - 4\tau_2$, $D_\infty(Y_3;3) = \frac{2}{3} Y_3$, $D_\infty(Y_b;b) = 2Y_b - 1$ for $b \ge 4$) all incorporate the R6 §2 repairs cleanly.
3. **Theorem C (Rudin–Shapiro, §4.1, lines 84–91, 219–229):** Sound. Order 3, length-4 frequencies $\{1/32, 3/32\}$, floor $1/(8\cdot 2^k)$, and $L_0 = 6$ ($b=2$), $L_0 = 4$ ($b \ge 3$) check out. Independently verified $S^2(\sigma_{\mathrm{RS}}^4(B)) = \mathtt{ACABDBDCDBABDB}$ (binary coding `01001011100010`, integer $4834$, $F(b_{010010}) = 11/32$, yielding $D_\infty(\rho_2;2) = (797+\rho_2)/8192$) and that `ACABDB` is the unique legal length-6 symbolic preimage of `010010`. Independently verified the universal $b=3$ prefix inequality $\sum_{i\le 4} w_i 3^{-i} + 1/162 < F(a_w)$ for all $w \ne 0000$ (see **[C-M1]** for its omission from `independent_check.py`).
4. **Theorem D (Regular paperfolding, transcendence, and $P_2/3$, §4.2, lines 93–100, 231–251):** Sound.
   - Starting-index residue count mod $2^{k+1}$ gives the all-length floor $2^{-(k+2)}$ without relying on Allouche's $4L$ count (used only for sharpness at $L \ge 7$).
   - Independently checked every step of the $2$-adic greedy maximizer proof at $\alpha = -1/3$: $s_k = (4^k-1)/3$, base case $111 \implies \alpha \equiv 1 \pmod 4$, first undetermined index $n_1 = (2^{2k-1}+1)/3$ forcing $c_0 = 1$, intermediate undetermined index $n_2 = 2\cdot 4^k - s_{k+1}$ where $b_{n_2} = 1$ forces agreement without strict win, and $n_2' = (5\cdot 4^k + 1)/3$ forcing $c_1 = 0$.
   - Quartic Mahler equation $f(q) = q^2/(1-q^4) + q/(1-q^8) + q^{-1}f(q^4)$ and iterated series verified.
   - **Transcendence proof (Step 5, line 244):** Sound. The shifts $N_r^{(\epsilon)} = -m - \alpha_1 + (1+2\epsilon)2^r$ create a hole at position $m$ in $u$ taking $\epsilon \in \{0,1\}$ while stabilizing all other positions, whereas $3(n-m-\alpha_1)-1 \equiv -1 \pmod 3$ never vanishes so $v$ has no hole; this produces two orbit-closure points differing by $b^{-m}$ for every $m \ge 1$, proving irrationality of $\delta_b$. Because $\delta_b$ is irrational, the sign of the tail $\sum_{j \ge n+1} c_j b^{-(j-n)}$ is strictly determined by the first nonzero $c_j$ even at $b=2$, making the borrow first-order definable over automatic predicates, addition, and order, so Büchi–Bruyère + Adamczewski–Bugeaud apply. (See **[C-m2]** for the undefined symbol $\tau_{n+1}$.)
   - **$P_2/3$ simple normality (Step 6, line 246):** Independently verified $R_{2^K q} \equiv S_q + \lfloor q/2 \rfloor - q \pmod 3$ and $R_{2^K q + j} - 2^j S_q \equiv C_{K,j}(q \bmod 6) \pmod 3$ for $K = 2, 3, 4, 5$ and all $0 \le j < 2^K$; the $6\times 6$ $\mathbb{Z}[\omega]$ matrix annihilating polynomial and spectral radius $\sqrt{3} < 2$ are exact; $f_0(P_2/3;2) = (1 + F_{\mathrm{PF}}(1/2))/3 = 1/2$ is exact.
   - Remark 4.1 properly segregates finite oscillation measurements and records the falsified $-10/3$ Rudin–Shapiro guess (disagrees at bit 31).
5. **Theorem E (Sturmian, Fibonacci, and Christoffel spikes, §5, lines 102–104, 253–270):** Sound. Lexicographically monotone intercept coding gives $x_{\max} - x_{\min} = 1/b$ and universal lower bound $1 - 1/b$. Fibonacci $L_0 = 3$ floor ($\phi^{-k}$ on $F_k \le L < F_{k+1}$) and all six endpoint inequalities (including $a_{101} = (1 + x_{\min})/b$ via lower intercept $1 - \phi^{-1} + 0^+$, and R6's repaired six-symbol bound $5/32 < \phi^{-3}$ for inequality (6)) check out. Christoffel binary span $(2^{q-1}-1)/(2^q-1)$, lower bound $2^{q-1}/(2^q-1) > 1/2$, lower semicontinuity, and falsification of the $1/2$ plateau (empty relative interior) are exact.
6. **Theorem F (Fermat-order dichotomy, scaling, mixed denominators, and `BA-135`, §6, lines 106–116, 272–377):** Sound.
   - Lemma 6.1 replaces the Phase 42 lifting argument with the R6 factor-counting proof ($v_p(D_k(b)) \ge k - r_p$).
   - Theorem 6.2 (`thm:nondyadic`): pure squaring cycle, $F_0, F_1$ bijectivity on finite orbit $O$, aperiodicity via $F_0(v_0) = v_0$, choice $\rho \in (\max(1/2, \rho_{\mathrm{nt}}), 1)$ avoiding log factors, and the universal commutator $[H, H_1](\vec y, t, \kappa) = (\vec y - 2(-1)^t\mathbf{1}, t, \kappa)$ (verified algebraically in coordinates $z = (-1)^t y_j$) are exact. (See **[C-m4]** for one compressed line in Step 3.)
   - Theorem 6.3 (`thm:cancel`): product cancellation $b^{2^k-1} Y_b/d = m Y_{b^{2^k}}$, digit formula $d_n = m(1-2t_n)+Bt_n-t_{n+1}$, lower bound $> 1 - (k+2)/2^k$ (holds for all $k \ge 1$ since $(1-2^{-2^k})^{-1} \le 4/3 < 2$), and the two-block exact formula for the eight Fermat-order $\tau_2/d$ frequencies are sound. (See **[C-m3]** for stating $k \ge 1$ explicitly.)
   - Proposition 6.4 (`prop:half`): every inequality in R6's repaired proof of $\lim_{k\to\infty} D_\infty(Y_2/(2^{2^k}-1);2) = 1/2$ ($D_k(2) = 2^{M-1}Y_2/Y_{2^M} \le 2^{M-2}$, tail $< 2^{-(M+j+1)}$, boundary $|S_{n,j}| < Y_2/(4Y_{2^M}) + 2^{-(2M+2)} < Y_2/2 = x_{\min}$, $M-k+1$ phases giving $\liminf \ge 1/2$, Thue–Morse comparison $\|x_{n,j} - y_{n,j}\| < 2^{-k}$ on $k < j \le M$, and upper bound on $[0, x_{\min})$, $[x_{\min}, x_{\max}]$, $(x_{\max}, 1]$) was verified line by line and is airtight.
   - Theorem 6.5 (`thm:mixed`): mixed-denominator factorization $D_\infty(Y_b/d;b) = D_\infty(Y_b/d_{\mathrm{F}};b)/d_{\mathrm{nf}}$ via circle-multiplication/tiling commutation, infinitude of non-dyadic-order primes via $N_q = (b^q-1)/(b-1)$, and `BA-135` ($\operatorname{Dim}_{FS}(x/d;b) = 0$ via BHV 2005 Thm. 5.10 and $x/d \notin K_b$ via subgroup closure) are sound. (Note on Gate G2: for $\operatorname{Dim}_{FS} = 0$, the base-$b$ vs base-$2$ normalization of block entropy cannot change a zero limit, since $0 \cdot \log_2 b = 0$; confirming the exact theorem wording in BHV 2005 remains worthwhile.)

### 1.2 Bibliography, PDF, and §P5 (`ALPHAXIV_SETUP.md`) Audit

- **Bibliography (`references.bib`):** All 20 entries are cited, 0 missing citations, 0 uncited entries. Classical entries (`Mahler1929`, `Dekking1977`, `Dekking1992`, `Allouche1992`, `AlloucheCosnard1983`, `Berstel1994`, `AlloucheCurrieShallit1998`, `FerencziMauduit1997`, `AlessandriBerthe1998`, `AdamczewskiBugeaud2007`, `BHV2005`, `BHMV1994`, `Bugeaud2012`, `Queffelec2010`, `AlloucheShallit2003`, `Lothaire2002`) have accurate titles, authors, journals, years, and page ranges; `Coons2020` honestly flags its unconfirmed volume number (and 2013 vs 2020 date discrepancy) in both `.bib` and `LEDGER.md` (Gate G2). `ProjNote`, `ProjR6`, and `ProjGF32` resolve at commit `20df915`.
- **PDF integrity:** 18 pages, 586,436 bytes, SHA-256 `0bee78ca7d0024725ce3fe9b1eaa458353a6e497a811bde2eed6420b8ff9b14e` matches `VERIFICATION.md:35` and `submission/ALPHAXIV_SETUP.md:13`.
- **17 §P5 items (`submission/ALPHAXIV_SETUP.md`):** All 17 items present, aligned with `papers/submission/POLICIES.md`, marked `NOT SUBMITTED`, honest all-`ai` five-stage disclosure, explicit "no Lean" and "cross-provider AI review is not independent human peer review" disclaimers, zero fake human review. (Two trivial metadata nits in **[C-m7]**.)

### 1.3 Classified Findings for Paper C

#### Critical
*None.*

#### Moderate

- **[C-M1] Moderate — Universal $b=3$ prefix bounds for Rudin–Shapiro and Paperfolding are claimed as certified in `paper.tex`, but omitted from `independent_check.py`**
  - **Locations:** `papers/candidate-j-automatic-discrepancies-v1/paper.tex:228, 242, 389–390`; `papers/candidate-j-automatic-discrepancies-v1/independent_check.py:309–315, 367–374` (and `paper.tex:261, 343`; `independent_check.py:416–419, 661–668`).
  - **Issue:** The all-$b \ge 3$ proofs of Theorem C (`paper.tex:228`) and Theorem D (`paper.tex:242`) rest on finite $b=3$ prefix certificates:
    1. Rudin–Shapiro (`paper.tex:228`): $\sum_{i\le 4} w_i 3^{-i} + \frac{1}{162} < F(a_w)$ for all $15$ legal length-$4$ words $w \ne 0000$ ("is checked at $b=3$").
    2. Paperfolding (`paper.tex:242`): $\sum_{i\le 3} w_i 3^{-i} + \frac{1}{54} < F(a_w)$ for all $7$ legal length-$3$ words $w \ne 000$, and $\sum_{i\le 3}(1-w_i)3^{-i} + \frac{1}{486} < 1 - F(b_w)$ for all $7$ legal length-$3$ words $w \ne 111$ ("both are certified against $F(a_w)$ and $1-F(b_w)$ at $b=3$").
    Our independent exact `Fraction` check confirmed both universal $b=3$ inequalities are **true for every word**. However, `independent_check.py` only executes depth-12 `audit()` for $b = 3..7$ and never runs those universal $b=3$ prefix assertions. Similarly, for Theorem F(c) (`paper.tex:343`), `independent_check.py:661–668` checks a $2^{15}$-digit finite measurement within $1/500$ rather than the exact $2^{k+1}$-shift finite sum (though `paper.tex:343` transparently notes this).
  - **Drop-in repair:**
    1. In `independent_check.py`, inside `check_rs()` right before line 309, add:
       ```python
       cum = F(0)
       for w in sorted(tabs[4]):
           if w != (0, 0, 0, 0):
               ok(sum(F(w[i], 3 ** (i + 1)) for i in range(4)) + F(1, 162) < cum, ("RS b=3 universal bound", w))
           cum += tabs[4][w]
       ```
    2. In `independent_check.py`, inside `check_pf()` right before line 367, add:
       ```python
       cum = F(0)
       for w in sorted(tabs[3]):
           Fa = cum
           cum += tabs[3][w]
           Fb = cum
           if w != (0, 0, 0):
               ok(sum(F(w[i], 3 ** (i + 1)) for i in range(3)) + F(1, 54) < Fa, ("PF b=3 min bound", w))
           if w != (1, 1, 1):
               ok(sum(F(1 - w[i], 3 ** (i + 1)) for i in range(3)) + F(1, 486) < 1 - Fb, ("PF b=3 max bound", w))
       ```
    3. Optionally add the exact $2^{k+1}$-shift evaluation of Theorem 6.3(ii) in `check_scaling()` alongside the $2^{15}$-digit long-division measurement, and record the new assertion count in `VERIFICATION.md` and `paper.tex:394`.

#### Minor

- **[C-m1] Minor — Dangling hardcoded equation reference `(4.3)` in Table 2 and stale Phase 42 note references in `independent_check.py`**
  - **Locations:** `papers/candidate-j-automatic-discrepancies-v1/paper.tex:240, 390`; `papers/candidate-j-automatic-discrepancies-v1/independent_check.py:11, 209, 355, 484, 589`.
  - **Issue:** Table 2 (`paper.tex:390`) refers to `quartic Mahler equation and series (4.3) to $2^{-100}$`, but no equation `(4.3)` exists in `paper.tex` (the iterated series on line 240 is inline and unnumbered; all numbered equations in `paper.tex` are (1)–(6) in Section 6). Likewise `independent_check.py` carries leftover section/equation labels from `notes/phase42/w1-wildcard-gemini.md`: `Section 7` (lines 11, 589; Section 6 in `paper.tex`), `affine identity (2.1)` (line 209), `series (4.3)` (line 355), and `identity (6.1)` (line 484).
  - **Drop-in repair:** In `paper.tex:390`, replace `series (4.3)` with `iterated series for $P_2^{(-1/3)}$` (or turn line 240 into a numbered equation with `\label{eq:pfseries}` and use `\eqref{eq:pfseries}`). Update the comment/assertion strings in `independent_check.py:11, 209, 355, 484, 589` to match `paper.tex`'s Section 6 and unnumbered identities.

- **[C-m2] Minor — Undefined local symbol $\tau_{n+1}$ (clashing with $\tau_b$) in Theorem D Step 5**
  - **Location:** `papers/candidate-j-automatic-discrepancies-v1/paper.tex:244`.
  - **Issue:** Line 244 writes `the borrow $\beta_n=\mathbf 1\{\tau_{n+1}<0\}$ of the tail` without defining $\tau_{n+1}$ (and $\tau_b$ denotes the Thue–Morse constant throughout the paper). Also, at $b=2$, the equivalence between a negative tail and the first nonzero $c_j$ ($j \ge n+1$) being $-1$ uses irrationality of $\delta_2$ (excluding $1, -1, -1, \dots$).
  - **Drop-in repair:** Replace `the borrow $\beta_n=\mathbf 1\{\tau_{n+1}<0\}$ of the tail is first-order definable` with `the borrow $\beta_n=\mathbf 1\{r_{n+1}<0\}$ of the tail $r_{n+1}=\sum_{j\ge n+1}c_jb^{-(j-n)}$ equals $\mathbf 1\{\text{first nonzero }c_j\ (j\ge n+1)\text{ is }-1\}$ (using irrationality of $\delta_b$ to exclude eventual cancellation at $b=2$), which is first-order definable`.

- **[C-m3] Minor — Implicit $k \ge 1$ hypothesis in Theorem 6.3 (`thm:cancel`) and undefined symbol $x_{n,j}$ in Proposition 6.4 (`prop:half`)**
  - **Locations:** `papers/candidate-j-automatic-discrepancies-v1/paper.tex:328, 339, 350, 354`.
  - **Issue:** Line 328 writes `Let $d\mid D_k(b)$` without stating $k \ge 1$; the proof on line 339 uses $D_k(b) < b^{2^k-1} = B/b < B - 1$, which fails at $k = 0$ ($1 < 1$ is false and $B - 1 = 1$ at $b = 2$). On line 354, `compare $x_{n,j}$ on $\T$ with $y_{n,j}$` uses $x_{n,j}$ without having written `x_{n,j}:=\{S_{n,j}\}` on line 350.
  - **Drop-in repair:** On line 328, write `Let $k\ge1$, $d\mid D_k(b)$, $B=b^{2^k}$, $m=D_k(b)/d$.` On line 350, write `the fractional part at shift $2Mn+r$ is $x_{n,j}:=\{S_{n,j}\}$`.

- **[C-m4] Minor — Compressed exposition in Step 3 of Theorem 6.2 (`thm:nondyadic`) and minor imprecision in Theorem C Step 2**
  - **Locations:** `papers/candidate-j-automatic-discrepancies-v1/paper.tex:225, 321`.
  - **Issue:** (a) On line 321, $S_n(b) \bmod d$ via \eqref{eq:taud} contains $b^{2^K q} \equiv c_0^{q \bmod s} \pmod d$, so its additive offset depends on $(j, t_q, q \bmod s)$ — which is precisely why Step 2 conditions on $(t_q, q \bmod s)$; also `r_n` is reused for both $(T_n(b)-t_n)\bmod d$ and $S_n(b)\bmod d$. (b) On line 225, an odd-aligned preimage `B DB AC A` of `010010` desubstitutes to `{A,C} C B {A,B}`, which always contains the forbidden pair `CB`, and contains `CC` only when preceded by `C` (not both unconditionally).
  - **Drop-in repair:** (a) On line 321, after `invertible affine function of $T_q(c_0)$`, add `(with offset determined by $j,t_q,q\bmod s$ through $b^{2^Kq}\equiv c_0^{q\bmod s}\pmod d$, fixed on each fiber of Step~2)`. (b) On line 225, replace `contains the forbidden pairs $CC$ and $CB$` with `contains the forbidden pair $CB$ (and $CC$ if preceded by $C$)`.

- **[C-m5] Minor — Lemma 3.2 summary in `LEDGER.md` and `submission/reviewer-packet.md` conflates Lemma 3.2 with Theorem 3.3**
  - **Locations:** `papers/candidate-j-automatic-discrepancies-v1/LEDGER.md:37`; `papers/candidate-j-automatic-discrepancies-v1/submission/reviewer-packet.md:16`.
  - **Issue:** Both lines summarize Lemma 3.2 as stating the two-branch cylinder extremes (`b_11, a_00` vs `b_01, a_10`), whereas in `paper.tex:181–186` Lemma 3.2 identifies the six lexicographic extremal rays of $X_{\mathrm{TM}}$ and Theorem 3.3 (`thm:twodigit`) performs the two-branch selection.
  - **Drop-in repair:** Update `LEDGER.md:37` (row C5) and `submission/reviewer-packet.md:16` to describe Lemma 3.2 as establishing the six lexicographic extremal rays of $X_{\mathrm{TM}}$ (`S(t)`, `S(\bar t)`, `t`, `\bar t`, `0·t`, `1·\bar t`), and move the 27-gap branch-selection note to row C6 / step 5 (Theorem 3.3).

- **[C-m6] Minor — Misleading print string in `independent_check.py:275`**
  - **Location:** `papers/candidate-j-automatic-discrepancies-v1/independent_check.py:275`.
  - **Issue:** Line 275 prints `fixed point D(Y_2; 2) = Y_2 is Theorem A with the digit sequence of 2*tau_2 mod 1 = tau_2: ok`. In fact $2\tau_2 \bmod 1 \ne \tau_2$; as `paper.tex:211` states accurately, $Y_2 = 2 - 4\tau_2$, so $\{2^n Y_2\} = \{1 - \{2^{n+2}\tau_2\}\}$ (a reflection of the orbit of $\tau_2$ after two shifts).
  - **Drop-in repair:** Replace `with the digit sequence of 2*tau_2 mod 1 = tau_2` with `via Y_2 = 2 - 4*tau_2 (reflected orbit of tau_2 after two shifts)`.

- **[C-m7] Minor — Slug character count and missing keyword in `submission/ALPHAXIV_SETUP.md`**
  - **Location:** `papers/candidate-j-automatic-discrepancies-v1/submission/ALPHAXIV_SETUP.md:15, 18`.
  - **Issue:** `exact-discrepancies-automatic-morphic-constants` is **47 characters**, not 45 (still well under the 120-character limit), and item 7 omits the ninth keyword `automatic sequences` listed in `metadata.toml:13`.
  - **Drop-in repair:** Change `45 characters` to `47 characters` on line 18, and append `; automatic sequences` to the keywords on line 15.

---

## 2. Paper D Audit — `papers/candidate-a-signed-lambert-v2/`

### 2.1 Mathematical Fidelity, Lean Anchors, and Provenance Verification

Audited `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `submission/ALPHAXIV_SETUP.md`, `checks/replay_certificates.py`, `metadata.toml`, `README.md`, `byline.tex`, `submission/*`, and `paper.pdf` against `GF-274`, `BA-118`, `BA-132`, `GF-188`, `GF-209`, `GF-224`, `GF-231`, `GF-252`, `NormalityChecker/ArithmeticOptimization.lean` at `20df915`, Phase 42 reviews `R5`, `R7`, `R8`, and `papers/candidate-a-signed-lambert-v1/`.

1. **Theorem A (Iterated one-third law, §4, lines 60–68, 192–240):** Sound. Order of limits ($N \to \infty$ first at fixed $k$, then $k \to \infty$) is explicitly preserved in the abstract, Theorem A, Remark 1.1 (`rem:notclaimed`), `LEDGER.md`, and `README.md`. No fixed-$k$ exact frequency is claimed. Coefficient identities (Proposition 2.1) and cubic minorant/integral $3526006879/6936000000 > 1/2$ match Lean and `replay_certificates.py`.
2. **Theorem B (Binary thresholds $k \ge 16$ / $15$ and Stage 6 open-stretch ceilings, §§5–6, lines 70–76, 241–278):** Sound.
   - Stages 1–5 thresholds ($k \ge 16$ ordinary, $k \ge 15$ squarefree) and enclosures match v1.0 and `GF-188`/`GF-209`/`GF-224`.
   - Stage 6 (`GF-274`, §6): Displacement Lemma 6.1 ($x_n(h+d) \ge 2^{-d} x_n(h)$) and Clamping Lemma 6.2 ($\min(\lambda(q-j), \lambda(q'-j)) = 2^{j-\max(q,q')}$ for $j < \min(q,q')$, else $0$) faithfully incorporate Phase 42 review R5's M-1 repair (dyadic-coin preservation justifying $C_0 = 1 + \sum_{h=1}^{12}(2^h-1)^{-1} + 2\cdot 2^{-12} < 2.6070$). Ceilings $0.502541799$ ($k=15$) and $0.506904887$ ($k=14$ squarefree) match `GF-274` and R5's independent recomputation (including noting R5's slightly tighter direct values $0.502537394$ and $0.506904886$).
3. **Theorem C (Power-of-two radices and base-16 $E_+(8)$, §7, lines 78–85, 279–357):** Sound. Normalization (Lemma 7.1), borrow structure (Lemma 7.2), exact block floors (Proposition 7.3, including hexadecimal $\pi_+ = (2,1,2,1)$, $\pi_- = (1,2,4,2)$, $h=-1$, costs `[0,2,1,3,2,4,3,2,1,3,2,4,3,2,1,0]`, mean $33/16$), transfer (Proposition 7.4), base-16 TV bound $(33/16 - 2.026393745)/4 > 0.009026563$, and kernel-verified base-256 / disjunctivity statements (Theorem C(d)) are all exact. (See **[D-M1]** for the misplaced Halász/GS attribution on Theorem C(b,c) in Table 1, Table 3, and `LEDGER.md`.)
4. **Theorem D (Barriers `BA-108`, `BA-117`, `BA-118`, `BA-132`, and coupled recoding `GF-274`, §8, lines 87–97, 359–410):** Sound.
   - Symmetric cone, period-three margin $[-0.008442473, -0.008349579]$, all-period octal 98% obstruction (`BA-118`, 38 states, 77 edges, 2,000,000 digits, no Lean formalization of the Euler tour honestly stated), and earlier matching credit ($> 2.01 \times 10^{-28}$) match v1.0 and `BA-118`.
   - Coupled source-disjoint recoding (§8.4, `GF-274`): prices $(1,2,4)/(6,5,3)$ (octal) and $(1,2)/(2,1)$ (quaternary), smooth tag $d_0 > 0.164$, Caro–Wei + Cauchy–Schwarz bound $A^2/(A+U)$, and certified savings $> 9.1243 \times 10^{-26}$ per octal digit ($450\times$ matching credit; honestly framed as structural and $\sim 24$ orders of magnitude below the $0.118194622$ deficit) match `w1-lambert-astra.md` §6 and R5. (See **[D-m2]** for defining $\beta$, $u$, and $t$.)
   - Multi-block single-unit minimality (Proposition 8.1, §8.5, `BA-132`): exact congruence proof mod $B - 1$.
5. **Theorem E, Bounded Fourier criterion, and §11 Granville–Soundararajan provenance (§§9–11, lines 411–460):** Sound.
   - Proposition 10.1 (`prop:fourier`) matches `GF-274` cleanly, explicitly noting it characterizes uniqueness of the phase law without supplying it.
   - Section 11 isolates Granville–Soundararajan (`arXiv:math/9911246`, single version 12 Nov 1999; published *Canad. J. Math.* 55 (2003), no. 6, 1191–1230, doi `10.4153/CJM-2003-047-0`), transparently stating that Corollary 1 was read in the arXiv text only and **not** in the journal version (conditional gate G2), and noting that the qualitative Halász–Delange theorem may suffice without claiming any label upgrade from that suggestion. (See **[D-M1]** for refining the `Thm. C(a), \ell \ge 8; (b); (c)` row of Table 3.)
6. **Lean 4 line-anchor and statement-fidelity audit at `20df915`:**
   - Programmatically verified **28/28** Lean line anchors at `20df915` (`SignedLambertAsymmetry` L44, L52, L102, L117; `SignedBorrowClosure` L25, L91, L122, L343; `JointArithmeticFrontiers` L41, L87, L102, L214, L221; `FrontierEscape` L1410, L1422; `Base256Lambert` L17, L36, L41, L559; `ArithmeticSynthesis` L1196, L1214, L1249, L1308; `ArithmeticOptimization` L1302, L1322, L1344, L1349, L1356): **all 28 exact**.
   - Directly inspected `NormalityChecker/ArithmeticOptimization.lean:1295–1362`: `mark_one_clamp_exact`, `mark_one_clamp_dyadic`, `octal_cyclic_carry`, `quaternary_cyclic_carry`, and `carry_saving_ge_modulus` match the manuscript's Lemmas/Propositions word for word.

### 2.2 Bibliography, PDF, and §P5 (`ALPHAXIV_SETUP.md`) Audit

- **Bibliography (`references.bib`):** All 11 entries are cited, 0 missing citations, 0 uncited entries. `GS1999` is upgraded cleanly to `@article` with the confirmed 2003 *Canad. J. Math.* record and an explicit note that the journal text was not read. Unrefereed notes (`Campbell2026`, `MiraCult`, `SudeElem`) are transparently marked unrefereed.
- **PDF integrity:** 19 pages, 562,215 bytes, SHA-256 `aa7a46eb02469d60b3284e8a9e6bd13914cdd991dcfb211266e8ab54eb0624ac` matches `VERIFICATION.md:19–20` and `submission/ALPHAXIV_SETUP.md:13`.
- **17 §P5 items (`submission/ALPHAXIV_SETUP.md`):** All 17 items complete, accurate (37-char slug exact, all 6 keywords match `metadata.toml`, SHA-256/size/pages exact, Lean line numbers exact), marked `NOT SUBMITTED`, honest all-`ai` five-stage disclosure, explicit GS conditional gate and "cross-provider AI review is not independent human peer review" disclaimer, zero fake human review.

### 2.3 Classified Findings for Paper D

#### Critical
*None.*

#### Moderate

- **[D-M1] Moderate — Misplaced Halász / Granville–Soundararajan phase-law attribution (and $\ell \ge 8$ budget note) on Theorem C(b,c) in Table 1, Table 3, and `LEDGER.md`**
  - **Locations:** `papers/candidate-a-signed-lambert-v2/paper.tex:116, 449`; `papers/candidate-a-signed-lambert-v2/LEDGER.md:53, 99`.
  - **Issue:** As proved in `paper.tex:343–347` and recorded in `docs/registry/GF.toml` (`GF-188`, `GF-209`, `GF-224`, `GF-231`):
    - **Theorem C(b)** ($E_+^*(8)$, $\ell \ge 2$), **Theorem C(c)** ($k \ge 4$, $\ell \ge 2$), and **Theorem C(a) for $\ell \ge 8$** use **unit prices** (constant weight $1$ independent of bit phase, plus $m = 2^{40}$ collision compression for C(b) at $\ell = 2, 3$); **none** of them uses the least-bit phase equidistribution law (Halász / GS Cor. 1).
    - Only **Theorem C(a) for $4 \le \ell \le 7$** uses position-weighted prices ($\ell = 5, 6, 7$, `GF-224`) or sign-dependent prices ($\ell = 4$, `GF-231`) requiring Halász / GS Cor. 1.
    Inherited verbatim from v1.0, `paper.tex:116` (`Table 1`, row `Thm. C(b,c)`) erroneously says `$\ell \ge 5$ cases use the least-bit phase law (Halász, [GS1999] Cor. 1)`. `LEDGER.md:53` compounds this by placing both `(block floors \kappa(8..15) all exceed the 0.303977546 budget; superadditivity for \ell >= 8)` (which belongs to Theorem C(a) for $\ell \ge 8$) and `External input: the \ell >= 5 cases use the least-bit phase law` (which belongs to Theorem C(a) for $\ell = 5, 6, 7$) under `(b) E_+*(8), \ell >= 2; (c) k >= 4, \ell >= 2`. Finally, `paper.tex:449` (`Table 3`) and `LEDGER.md:99` carry that misplacement into the new §11 provenance table (`as recorded ... the project ledger names [GS1999] for the \ell >= 5 cases`), blurring the exact separation that §11 is designed to establish.
  - **Drop-in repair:**
    1. In `paper.tex:115` (`Table 1`, row `Thm. C(a)`), change `(GF-231)` to `(GF-209, 224, 231)` and note `Halász [Halasz1968], with Granville--Soundararajan [GS1999], Cor. 1, for the least-bit phase law at $4\le\ell\le7$; Mertens; Dirichlet (unit prices only for $\ell\ge8$)`.
    2. In `paper.tex:116` (`Table 1`, row `Thm. C(b,c)`), replace `Mertens; $\ell\ge5$ cases use the least-bit phase law (Hal\'asz \cite{Halasz1968}, \cite{GS1999} Cor.~1)` with `Mertens; Reitwiesner \cite{Reitwiesner1960} (unit prices only; no Hal\'asz or \cite{GS1999})`.
    3. In `paper.tex:449` (`Table 3`, row `Thm. C(a), \ell \ge 8; (b); (c)`), replace `as recorded` and its Reason with `no` and `unit prices on all phases (plus $m=2^{40}$ compression for (b) at $\ell=2,3$); Mertens and Reitwiesner only` (removing the stale reference to the misplaced v1.0 ledger note).
    4. Update `LEDGER.md:52–53` and `LEDGER.md:99` identically, moving the `0.303977546` ($\ell \ge 8$) floor check from line 53 to line 52 under Theorem C(a).

#### Minor

- **[D-m1] Minor — Incorrect section/subsection numbers (`§8.1`, `§8.2`, `§5`) in companion Markdown files**
  - **Locations:** `papers/candidate-a-signed-lambert-v2/LEDGER.md:13, 14, 18`; `papers/candidate-a-signed-lambert-v2/PRIORITY_AND_READINESS.md:87`; `papers/candidate-a-signed-lambert-v2/submission/reviewer-packet.md:5`.
  - **Issue:** In `paper.tex`, Section 8 has six subsections: §8.1 *Why binary needs the signs* (line 360), §8.2 *The symmetric cone and the base-16 breakthrough* (line 363), §8.3 *Base eight* (line 379), **§8.4 *Coupled source-disjoint recoding*** (line 386), **§8.5 *Minimality of single-unit prices*** (line 399), and §8.6 *Stretches one and two* (line 408). Meanwhile, `Table 2` (`\label{tab:thresholds}`) is in **§1** (line 131), not §5. The companion files cite `§8.1` for coupled recoding (`LEDGER.md:13`, `PRIORITY_AND_READINESS.md:87`, `reviewer-packet.md:5`), `§8.2` for single-unit minimality (`LEDGER.md:14`), and `§5` for Table 2 (`LEDGER.md:18`).
  - **Drop-in repair:** Replace `§8.1` → `§8.4`, `§8.2` → `§8.5`, `Section 8.1` → `Section 8.4`, and (for Table 2 in `LEDGER.md:18`) `§5` → `§1 (and §5)`.

- **[D-m2] Minor — Undefined symbols $\beta$, $u$, and index $t$ in Section 8.4 (`sec:coupled`)**
  - **Location:** `papers/candidate-a-signed-lambert-v2/paper.tex:393–395`.
  - **Issue:** Line 393 displays $A = 0.999\,\beta\,0.99^n s\,\lambda^n/n!$ and $U = 1.001\sum_{t=1}^{n-1} \lambda^{n+t}/((n-t)!(t!)^2)$, and line 395 gives `(n,v,u,D)=(14,3,277,100)` without defining $u$ (the large-prime threshold parameter $X^{1/u}$), $\beta = 1 - n/(\gamma u)$ with $\gamma = 1/6$, or that $t$ in $U$ counts the non-shared elements in each tuple (so the overlap is $n - t$ and the union has size $n + t$).
  - **Drop-in repair:** On line 393, write `with $\beta=1-n/(\gamma u)$ ($\gamma=1/6$, large-prime cutoff $X^{1/u}$), $A=0.999\,\beta\,0.99^{\,n}\,s\,\lambda^n/n!$, and $U=1.001\sum_{t=1}^{n-1}\lambda^{n+t}/((n-t)!(t!)^2)$ (summing over non-overlap size $t=1,\dots,n-1$, so two intersecting $n$-tuples have union size $n+t$)`.

- **[D-m3] Minor — Unreferenced Table 3 label `\label{tab:gs}` in Section 11**
  - **Location:** `papers/candidate-a-signed-lambert-v2/paper.tex:432, 457`.
  - **Issue:** Table 3 carries `\label{tab:gs}` (line 457), which is never referenced via `Table~\ref{tab:gs}` in the body of Section 11.
  - **Drop-in repair:** Add `(classified result by result in Table~\ref{tab:gs})` at the end of line 432.

- **[D-m4] Minor — Comment understatement in `checks/replay_certificates.py:241`**
  - **Location:** `papers/candidate-a-signed-lambert-v2/checks/replay_certificates.py:241`.
  - **Issue:** Line 241 asserts `F(91243, 10 ** 30) < F(118194622, 10 ** 9) / 10 ** 16` with comment `# still 16+ orders below the 0.118194622 separate-source deficit`, whereas the actual gap is ~24 orders of magnitude ($1.295 \times 10^{24}$), as accurately stated in `paper.tex:397`, `LEDGER.md:62`, and `metadata.toml:33`.
  - **Drop-in repair:** Tighten line 241 to `assert F(91243, 10 ** 30) < F(118194622, 10 ** 9) / 10 ** 24  # ~24 orders below the 0.118194622 separate-source deficit` (also true since $9.1243 \times 10^{-26} < 1.18194622 \times 10^{-25}$).

---

## 3. Verification and Independent Check Log

All required commands were executed cleanly on the unmodified `2c2469f` worktree:

| Command | Exit | Key Output |
|---|---:|---|
| `python -B papers/candidate-j-automatic-discrepancies-v1/independent_check.py` | **0** | `independent exact checks: 160329 assertions` · `all independent checks passed` |
| `python -B papers/candidate-a-signed-lambert-v2/checks/replay_certificates.py` | **0** | `all replay assertions passed` |
| `python -B papers/check_release.py --require-all` | **0** | `Verified source companions and SHA-256 for 15 manuscripts.` |
| `python -B scripts/portal.py check` | **0** | `Portal verified: 461 registered results, 385 Markdown files, links, anchors, identifiers, topics and figures.` |

Additional independent verification executed (ad-hoc read-only Python / git checks, zero files modified):
- **PDF SHA-256 & sizes:** exact match for both `paper.pdf` files (`0bee78ca...ff9b14e`, 586,436 B, 18p; `aa7a46eb...eb0624ac`, 562,215 B, 19p).
- **LaTeX label/citation integrity:** 0 missing labels, 0 missing citations, 0 uncited `.bib` entries across both manuscripts; detected Paper C's hardcoded `(4.3)` (`[C-m1]`) and Paper D's unreferenced `tab:gs` (`[D-m3]`).
- **Paper C independent exact checks:** confirmed $S^2(\sigma_{\mathrm{RS}}^4(B)) = \mathtt{ACABDBDCDBABDB}$ (`01001011100010`), unique legal preimage `ACABDB`, universal $b=3$ prefix inequalities for all 15 RS words $w \ne 0000$ and all 14 PF min/max words ($w \ne 000$, $w \ne 111$), and Paperfolding mod-3 identities $R_{2^K q} \equiv S_q + \lfloor q/2 \rfloor - q \pmod 3$ and $R_{2^K q + j} - 2^j S_q = C_{K,j}(q \bmod 6)$ for $K = 2, 3, 4, 5$.
- **Paper D Lean anchor check:** verified all 28 cited Lean declarations against exact line numbers at `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (`ALL_28_OK: True`), and inspected the 5 new declarations in `NormalityChecker/ArithmeticOptimization.lean:1295–1362`.
- **Protected-file check:** `git show --stat 2c2469f` and `git diff 20df915..2c2469f` verified zero edits to `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/candidate-a-signed-lambert-v1/`, `papers/RELEASES.md`, `papers/CANDIDATES.md`, archived manuscripts, or tags.
