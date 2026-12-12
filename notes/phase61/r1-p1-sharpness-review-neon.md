# Cross-Provider Adversarial Referee Report — Phase 61, Wave I, `W1-P1` (`R1-P1-SharpnessTwoSided-Neon`)

- **Referee:** `R1-P1-SharpnessTwoSided-Neon` (Gemini 4 Neon, XHigh — adversarial cross-provider referee)
- **Date:** 2026-12-11
- **Audited targets (strictly read-only; zero edits made, zero git commits):**
  1. [`notes/phase61/w1-p1-sharpness-twosided-astra.md`](w1-p1-sharpness-twosided-astra.md) (139 lines, 19,125 bytes, pure LF)
  2. [`scripts/phase61_w1_p1_sharpness_astra.py`](../../scripts/phase61_w1_p1_sharpness_astra.py) (296 lines, 12,014 bytes, pure LF, SHA-256 `6ae2e18c5ce5b2c696a8a97cdaa5737c6b972fea3713dd8540ac3299a5b6fa80`)
- **Verdict:** **`Accept with minor fixes`**
- **Findings summary:** `0 Critical`, `0 Major`, `3 Minor`, `3 Nit`.
- **Peer-review caveat:** **Cross-provider AI review is not independent human peer review.**

---

## 1. Executive Summary

Every theorem, inequality, quantifier chain, edge-case estimate, source comparison, and exact finite certificate in [`w1-p1-sharpness-twosided-astra.md`](w1-p1-sharpness-twosided-astra.md) and [`phase61_w1_p1_sharpness_astra.py`](../../scripts/phase61_w1_p1_sharpness_astra.py) withstands independent adversarial re-derivation, primary-PDF verification, independent AST auditing, and dual-mode exact replay:

1. **Yu `2612.11441v1` & Krisman `2612.00577v1` check (PASS):** Verified verbatim against both primary PDFs (`arXiv:2612.11441v1`, 7 Dec 2026; `hexagon:2612.00577v1`, 6 Dec 2026). Equation (1) matches Yu Theorem 1.1 (p. 3, eq. (1.1)) and Theorem 1.6(1) (p. 4) with numerator placement of $s_P(|p|) s_D(q)$, overlapping $P \cap D$, unreduced fractions $p/q$, and $p \ne 0$ exclusion; $p = 0$ is explicitly handled when instantiating the repository's `SmoothBound` in §5 via $y_A > 3$. Yu is explicitly credited for rational grouping by $(s_P, s_D)$ (§1, §3, Wave II Handoff).
2. **Conditioning on outside cells, independence, and $r \asymp 1$ / $m = 0$ edge cases (PASS):** Because the cell partition and window $W_{h,m}$ are deterministic functions of $(G, h, \varepsilon, a, d)$, conditioning on all cells not completely contained in $W_{h,m}$ leaves the freed cells mutually independent with their exact uniform middle-half laws by Fubini's theorem. The conditional range has width $L \le (A/15) 16^{-m} \le (A/3840) r$ (both $A \in \{1, 8\}$), ensuring $L + 2\delta < r$ uniformly for all $r \in [16^{-(2h+2)}, 8)$ once $16^{\varepsilon h} > 514$, so at most one rational center in the group meets the conditional range. The grid spacing $16^{-M} > (r/16^3) Q^{-\varepsilon/2}$ strictly exceeds the closed bad-interval diameter $2\delta = 512 r Q^{-\varepsilon}$ uniformly for $h > 21/(2\varepsilon)$, including $r \in [1, 8)$ (where $m = 2$) and $r = 16^{-(2h+2)}$ (where $m = 2h + 4$).
3. **Uniformity in $m \in [0, 2h + 4]$ and arbitrarily slow (or steeply jumping) $G$ (PASS):** Restricting the unfrozen window to the upper half $W_{h,m} = (m + \varepsilon h/4, m + \varepsilon h/2] \cap \mathbb{Z}$ forces every intersecting dyadic shell start into $[\varepsilon h/8, 3h]$ uniformly across all $0 \le m \le 2h + 4$ (even at $m = 0$ or $m = 2$). For $h \ge 64/\varepsilon$, $W_{h,m} \subseteq [16, \infty)$ is completely tiled by cells of shells $j \ge 4$, so at most the two extreme cells are partial even across shell boundaries. Since $k_j \to \infty$ (however slowly $G \to \infty$) and $k_j \le j = O(\log h)$, $w_h = o(h) \implies t(h) \to \infty$ uniformly in $m$, every counted middle half eventually exceeds $\sqrt{h}$ uniformly in $m$, and $(4h + 8)^{|P|+|D|} h^{-t(h)/2} = O_{P,D}(h^{-2})$ is summable in $h$.
4. **Countable intersections & transcendence (PASS):** Intersecting over finite $(P, D)$, rational $\varepsilon \in (0, 1]$, and $A \in \{1, 8\}$ yields full measure; monotonicity in $\varepsilon$ for $q \ge 1$ lifts to all real $\varepsilon > 0$. Injectivity of the base-16 map on $\{0, A\}^{\mathbb{N}}$ ($A \in \{1, 8\}$) and infinitely many cells with $\ge 2$ choices make both pushforward measures atomless, so removing countable $\overline{\mathbb{Q}} \cap \mathbb{R}$ leaves full measure simultaneously for $y_1$ and $y_8$, with $\mu(y_A) = 2$ by Dirichlet plus $(P, D) = (\varnothing, \varnothing)$.
5. **All-prefix concentration & slow normalized gain across all $b = 2^k$, plus all-radix lower gain via `GF-524` (PASS):** Lower divergence $R_N(y_A; b) \to +\infty$ for every fixed integer $b \ge 2$ follows immediately from `SmoothBound y_A` and kernel-verified `NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_smoothBound`. For every fixed $b = 2^k$ ($k \ge 1$) and every integer prefix $N \ge 2$, exact bit-to-digit grouping ($\lceil 4t/k \rceil$ for $A = 1$, $\lceil (4t - 3)/k \rceil$ for $A = 8$) and the half-open interval $[0, b^{-K})$ ($K = \lceil \log_b N \rceil$) prove both $1 - D_N(y_A; 2^k) = O_k((\log N)^3/N) \to 0$ and (using the delayed schedule $2^{\lfloor j/2 \rfloor} \le \sqrt{C_k N} \le N$ for $N \ge C_k$ and monotonicity of $G$) $R_N(y_A; 2^k) = O_k(1 + \sqrt{G(N)}) = o(G(N))$ along the **entire** sequence $N \to \infty$. Non-power-of-two upper concentration is cleanly marked **Open**.
6. **Independent replay & AST audit (PASS):** Local Windows execution of both `python -I -B` and `python -I -B -O` exited `0` with empty stderr and byte-identical 501-byte stdout matching both SHA-256 digests in §6 verbatim. Independent AST inspection confirmed zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Assert`, zero negative `**` exponents, and stdlib-only exact imports. Independent direct computation verified all four $N = 192$ affine cylinder discrepancy formulas across $\theta \in \{0, 1/2, 1\}$.

No `Critical` or `Major` findings were identified. Three `Minor` expositional/certificate-alignment items (amplitude $A = 8$ coverage/disclosure in `check_scales`, one-phrase justification of strict $x_n < b^{-K}$ for half-open $[0, b^{-K})$, and explicit $h \ge 64/\varepsilon$ shell-coverage cutoff / $q_0 \ge 1, s_\varnothing(n) = 1$ inline) and three `Nit` items are recorded in Section 3.

---

## 2. Adversarial Audit by Checklist Item

### 2.1. Checklist Item 1 — Yu `2612.11441v1` (Thms 1.1 & 1.6, §§6.3–6.4) and Krisman `2612.00577v1` (§1)

Both cited primary PDFs were fetched directly and checked page-by-page against [`w1-p1-sharpness-twosided-astra.md:5-29`](w1-p1-sharpness-twosided-astra.md#L5-L29):

- **Yu `arXiv:2612.11441v1` (stamped `7 Dec 2026`, 24 pages):**
  - *Theorem 1.1, eq. (1.1), p. 3:* For finite prime sets $P, D$ and $\varepsilon > 0$, there exists $Q = Q(P, D, \varepsilon) \ge 1$ such that for all integers $q \ge Q$ and all nonzero integers $p$,
    $$\left|\pi - \frac{p}{q}\right| > \frac{s_P(|p|) s_D(q)}{q^{2+\varepsilon}}, \qquad s_S(n) = \prod_{\ell \in S} \ell^{v_\ell(n)}, \quad s_\varnothing(n) = 1.$$
    Explicitly states: "The prime sets $P$ and $D$ may overlap, and the fraction $p/q$ may be unreduced." Equivalently $|\pi - p/q| \prod_{\ell \in P} |p|_\ell \prod_{\ell \in D} |q|_\ell > q^{-2-\varepsilon}$ with normalized $\ell$-adic absolute values on the left. Matches Astra lines 5–11 and 22 verbatim.
  - *Theorem 1.6, p. 4:* For every countable $E \subset \mathbb{R}$, produces transcendental $x \in (0, 1) \setminus E$ satisfying (1) the identical two-sided Ridout inequality for all finite $(P, D)$, $\varepsilon > 0$, $q \ge Q(x, P, D, \varepsilon)$, $p \ne 0$, and (2) all $T$-invariant Borel probability measures on $\{0, \dots, b - 1\}^{\mathbb{N}}$ as weak subsequential limit points of $\mu_{b,N}(x)$ in every integer base $b \ge 2$.
  - *§§6.3–6.4, pp. 21–22:* Lemma 6.2 (p. 21) proves two-scale decay $\exp(-c_\varepsilon u^{3/4})$ for Yu's changing-base Cantor measure; §6.4 (p. 22) partitions rational centers by $(g_P, g_D) = (s_P(|p|), s_D(q))$ to obtain $r$-separation $r = g_P g_D / (4Q^2)$ even for overlapping $P \cap D$ and unreduced fractions.
  - *Explicit credit:* Astra explicitly credits Yu for rational grouping in §1 (line 24), §3 (by structure), and Wave II Handoff (line 135: "Credit Yu specifically for grouping by $(s_P, s_D)$").
  - *Partial-overlap discussion (line 26):* Checked and sound. Because radix evaluation $\pi_b : \{0, \dots, b-1\}^{\mathbb{N}} \to [0, 1]$ is continuous, weak convergence $\mu_{b, N_k}(x) \Rightarrow \nu_{\mathrm{unif}}$ pushes forward to Lebesgue measure on $[0, 1]$ (for irrational $x$, no endpoint ambiguity), where partitioning $[0, 1]$ at $i/L$ controls every interval up to $2/L + o(1)$, yielding $D_{N_k}(x; b) \to 0$. Similarly, the Dirac law $\delta_{0^\infty}$ gives frequency $\to 1$ on every clopen cylinder $[0^m]$, hence concentration inside $[0, b^{-m})$ and $D_{N'_k}(x; b) \to 1$. By contrast, Astra's (2) controls the **entire** sequence $N \to \infty$ (not a subsequence) and its exact rate $R_N(y_G; 2^k) = o(G(N))$.
  - *$p = 0$ boundary:* Properly excluded in (1) (since $s_P(0)$ is undefined / $|0|_\ell = 0$) and explicitly included when passing to the repository's `SmoothBound` in §5 (line 102) via $y_A > 3 > 1 \ge q^{-(1+\varepsilon)}$ for all $q \ge 1, \varepsilon > 0$.
- **Krisman `hexagon:2612.00577v1` (PDF `CreationDate: 2026-12-06`, 18 pages):**
  - *Theorem 1.1, p. 2:* Gives $|x - p/q| > s_D(q) q^{-2-\varepsilon}$ for $x = u \log s + v$ ($s \in \mathbb{Q}_{>0} \setminus \{1\}$, $u \in \mathbb{Q} \setminus \{0\}$, $v \in \mathbb{Q}$), all $p \in \mathbb{Z}$, and all $q \ge Q(x, D, \varepsilon)$, unreduced fractions allowed.
  - *§6, pp. 12–13:* Section 6 begins on p. 12; Proposition 6.1 (p. 13) shows the cleared matrix $E(0)$ retains full row rank $M$, and Proposition 6.2 (p. 13) deduces $\kappa = 0$ for any Yu-type polynomial row decomposition, leaving the numerator form open. Matches Astra line 28 accurately (see Nit 2 on the p. 12 vs. p. 13 link).

**Verdict for Item 1:** **PASS.**

---

### 2.2. Checklist Item 2 — Rational Grouping, Conditioning on Outside Cells, Independence, and $r \asymp 1$ / $m = 0$ Edge Cases (§§2–4)

Let $G : \mathbb{N} \to \mathbb{R}$ be positive nondecreasing with $G(N) \to \infty$. On each shell $[2^j, 2^{j+1}) \cap \mathbb{Z}$ ($j \ge 4$),
$$k_j = \max\!\left(1, \min\!\left(j, \left\lfloor \sqrt{G(2^{\lfloor j/2 \rfloor})} \right\rfloor\right)\right)$$
satisfies $1 \le k_j \le j \le 2^j/4$ (even if $0 < G(4) < 1$), so every cell has length $\ge \lfloor 2^j/j \rfloor \ge 4$. Independently picking one position uniformly in each cell's middle half defines $y_A = 3 + A \sum_{t \in T} 16^{-t}$ ($A \in \{1, 8\}$), with $3 < y_A < 3 + \frac{8}{15} 16^{-15} < 4$ deterministically.

1. **Numerator cutoff and group count (§3, lines 44–46):**
   Fix $A \in \{1, 8\}$, finite prime sets $P, D$, and $0 < \varepsilon \le 1$, and set $Q = 16^h$ ($h \in \mathbb{Z}_{\ge 1}$). Any violation (including equality) of (1) with $Q \le q < 16Q$ and $p \in \mathbb{Z} \setminus \{0\}$ satisfies
   $$\left|y_A - \frac{p}{q}\right| \le \frac{s_P(|p|) s_D(q)}{q^{2+\varepsilon}} \le \frac{|p|}{q} q^{-\varepsilon}.$$
   Once $h \ge 1/(4\varepsilon)$, we have $q^{-\varepsilon} \le 16^{-\varepsilon h} \le 1/2$, so by the triangle inequality
   $$\frac{|p|}{q} \le |y_A| + \left|y_A - \frac{p}{q}\right| < 4 + \frac{|p|}{2q} \implies 0 < |p| < 8q < 128 Q = 2^{4h+7}.$$
   This holds uniformly for both positive and negative $p \ne 0$. Grouping by $(a, d) = (s_P(|p|), s_D(q))$, every prime $\ell \ge 2$ satisfies $\ell^{v_\ell(|p|)} \le |p| < 2^{4h+7} \implies v_\ell(|p|) \in \{0, \dots, 4h+6\}$ and similarly $v_\ell(q) \in \{0, \dots, 4h+3\}$, giving at most $(4h + 7)^{|P|} (4h + 4)^{|D|} \le (4h + 8)^{|P|+|D|}$ groups (including $P = \varnothing$ or $D = \varnothing$, where $(4h+8)^0 = 1$).
2. **Factorization, duplicate centers, and separation (3)–(4) (§3, lines 46–61):**
   Writing $p = au, p' = au', q = dv, q' = dv'$ ($u, u' \in \mathbb{Z} \setminus \{0\}$, $v, v' \in \mathbb{Z}_{\ge 1}$) gives $pq' - p'q = ad(uv' - u'v)$ regardless of whether $P \cap D \ne \varnothing$, whether $\gcd(|p|, q) > 1$, or whether $p, p'$ differ in sign.
   - Equal centers $p/q = p'/q'$ within a group share the identical upper radius $\delta = ad Q^{-2-\varepsilon} = 256 r Q^{-\varepsilon}$ (which depends only on $(a, d, Q, \varepsilon)$), so collapsing duplicate presentations within each group preserves the exact union of bad intervals. A rational value appearing in multiple groups via distinct unreduced presentations is double-counted harmlessly under the union bound over $(a, d)$.
   - Distinct centers $p/q \ne p'/q'$ in the same group have $|uv' - u'v| \ge 1$, hence
     $$\left|\frac{p}{q} - \frac{p'}{q'}\right| = \frac{|pq' - p'q|}{qq'} \ge \frac{ad}{qq'} > \frac{ad}{(16Q)^2} = r.$$
   - Exact range of $r$: since $a \ge 1, d \ge 1$ and $a \le |p| < 128Q, d \le q < 16Q$,
     $$16^{-(2h+2)} = \frac{1}{(16Q)^2} \le r < \frac{(128Q)(16Q)}{256Q^2} = 8.$$
   - Concrete $r > 1$ example (line 61): $Q = 16, q = 243 = 3^5, p = 729 = 3^6, P = D = \{3\}$ gives $r = 3^{11}/256^2 = 177147/65536 \approx 2.703 > 1$. Verified.
3. **Coarse scale $m$, edge cases $r \asymp 1$ and $m = 0$, and Eq. (5) (§4, lines 65–75):**
   With $k = \lceil \log_{16}(1/r) \rceil$, every $r \in [16^{-(2h+2)}, 8)$ satisfies $1/16 < 1/8 < 1/r \le 16^{2h+2}$, so $-1 < \log_{16}(1/r) \le 2h + 2$, hence $0 \le k \le 2h + 2$. Therefore $m = \max(0, k + 2) = k + 2$ satisfies $2 \le m \le 2h + 4$ (in particular $m = 0$ is never attained for $r < 8$, and $m = 2$ for every $r \in [1, 8)$). From $\log_{16}(1/r) \le k < \log_{16}(1/r) + 1$, negating and exponentiating yields Eq. (5) across the entire interval $[16^{-(2h+2)}, 8)$:
   $$\frac{r}{16^3} < 16^{-m} \le \frac{r}{16^2}.$$
   Explicit endpoint checks:
   - At $r \to 8^-$ ($m = 2$): $8/4096 = 1/512 < 1/256 \le 8/256 = 1/32$. Holds.
   - At $r = 1$ ($m = 2$): $1/4096 < 1/256 \le 1/256$. Holds.
   - At $r = 1 - \eta$ ($0 < \eta < 15/16$, $m = 3$): $(1-\eta)/4096 < 1/4096 \le (1-\eta)/256$. Holds.
   - At $r = 16^{-(2h+2)}$ ($m = 2h + 4$): $r/16^3 < r/16^2 = 16^{-(2h+4)} \le r/16^2$. Holds.
4. **Conditioning, exact product independence, conditional support, and grid separation (§4, lines 75–95):**
   Fix a group $(a, d)$ (hence fixed $r, m, M = m + \lfloor \varepsilon h / 2 \rfloor$). Let $\mathcal{F}_{h,m} = \{C : C \subseteq W_{h,m}\}$ be the finite set of cells completely contained in $W_{h,m} = (m + \varepsilon h/4, m + \varepsilon h/2] \cap \mathbb{Z}$.
   - *Exact conditional independence:* Both the cell partition and $\mathcal{F}_{h,m}$ are deterministic (independent of the random draw $T$). Because the ambient law is the product measure $\bigotimes_C \mathrm{Unif}(M(C))$ over all cells $C$, Fubini's theorem implies that freezing every coordinate $t_C$ for $C \notin \mathcal{F}_{h,m}$ leaves the coordinates $(t_C)_{C \in \mathcal{F}_{h,m}}$ mutually independent with their exact uniform laws on $M(C)$. Partial cells overlapping $\partial W_{h,m}$ are frozen with $\mathcal{F}_{h,m}^c$ and introduce no coupling. Moreover, the bad event for group $(a, d)$ is the preimage of a finite union of closed intervals under the continuous radix map, hence Borel measurable.
   - *Conditional support vs. $r$-separation:* Let $x_0 = 3 + A \sum_{C \notin \mathcal{F}_{h,m}} 16^{-t_C}$ be the fixed translate. Every $C \in \mathcal{F}_{h,m}$ lies in $\{m + 1, \dots, M\}$, and distinct cells are pairwise disjoint, so every conditional value $y_A(\mathbf{t}) = x_0 + A \sum_{C \in \mathcal{F}_{h,m}} 16^{-t_C}$ lies in $[x_0, x_0 + L]$ with
     $$L \le A \sum_{i = m + 1}^{\infty} 16^{-i} = \frac{A}{15} 16^{-m} \le \frac{A}{3840} r \le \frac{r}{480} \qquad (A \in \{1, 8\}).$$
     A closed bad interval $[z - \delta, z + \delta]$ meets $[x_0, x_0 + L]$ iff $z \in [x_0 - \delta, x_0 + L + \delta]$, an interval of length
     $$L + 2\delta \le r \left(\frac{A}{3840} + 512 \cdot 16^{-\varepsilon h}\right).$$
     Whenever $16^{\varepsilon h} > 514$ (i.e. $h > \log_{16}(514)/\varepsilon$, completely independent of $r, m, P, D$, and the frozen coordinates), $L + 2\delta < r$. Since any two distinct centers in group $(a, d)$ differ by $> r$, **at most one** center $z$ in the group has a bad interval intersecting $[x_0, x_0 + L]$.
   - *Grid spacing $16^{-M}$ vs. closed bad-interval diameter $2\delta$:* For distinct choice vectors $\mathbf{t} \ne \mathbf{t}'$ on $\mathcal{F}_{h,m}$, the integers $16^M (y_A(\mathbf{t}) - x_0) = \sum_{C \in \mathcal{F}_{h,m}} A \cdot 16^{M - t_C}$ have distinct base-16 digit sets in $\{0, A\}$ ($A \in \{1, 8\} \subset \{1, \dots, 15\}$) because the cells $C \in \mathcal{F}_{h,m}$ are disjoint and $M - t_C \in \mathbb{Z}_{\ge 0}$. By uniqueness of finite base-16 expansions, $|y_A(\mathbf{t}) - y_A(\mathbf{t}')| \ge 16^{-M}$. By (5) and $M \le m + \varepsilon h/2$,
     $$16^{-M} \ge 16^{-m} Q^{-\varepsilon/2} > \frac{r}{16^3} Q^{-\varepsilon/2}, \qquad \frac{2\delta}{16^{-M}} < \frac{512 r Q^{-\varepsilon}}{(r/16^3) Q^{-\varepsilon/2}} = 2^{21} \cdot 16^{-\varepsilon h/2} = 2^{21 - 2\varepsilon h}.$$
     For all $h > 21/(2\varepsilon)$ (uniformly across ALL $r \in [16^{-(2h+2)}, 8)$, including $r \asymp 1$ at $m = 2$ and $r = 16^{-(2h+2)}$ at $m = 2h + 4$), $2\delta < 16^{-M}$ strictly. Thus the unique candidate closed interval $[z - \delta, z + \delta]$ captures at most one choice vector $\mathbf{t}$.

**Verdict for Item 2:** **PASS.**

---

### 2.3. Checklist Item 3 — Uniformity in Scale $m \in [0, 2h + 4]$ and Arbitrarily Slow $G$ (§4)

We checked [`w1-p1-sharpness-twosided-astra.md:81-96`](w1-p1-sharpness-twosided-astra.md#L81-L96) for arbitrarily slowly growing $G(N) \to \infty$ (as well as arbitrarily rapidly or jumpily growing $G$) uniformly over all integers $0 \le m \le 2h + 4$ (including $m = 0$):

1. **Window length:** Since $m \in \mathbb{Z}$, $|W_{h,m}| = \lfloor \varepsilon h/2 \rfloor - \lfloor \varepsilon h/4 \rfloor > \varepsilon h/4 - 1$, independent of $m$.
2. **Dyadic shell range:** For any $0 \le m \le 2h + 4$ and $0 < \varepsilon \le 1$, every integer $t \in W_{h,m}$ satisfies $\varepsilon h/4 < t \le 2h + 4 + h/2 = 2.5h + 4$. Thus:
   - Once $h \ge 64/\varepsilon$, $\varepsilon h/4 \ge 16$, so $W_{h,m} \subseteq [16, \infty)$ is **completely covered** by shells $j \ge 4$ (see Minor F-03 on stating this threshold explicitly).
   - Every shell $[2^j, 2^{j+1})$ meeting $W_{h,m}$ has $2^{j+1} > \varepsilon h/4 \implies 2^j > \varepsilon h/8$, and for $h \ge 8$, $2^j \le 2.5 h + 4 \le 3h$. Hence $j = \log_2 h + O_\varepsilon(1)$ uniformly in $m$, with $j_{\min}(h) = \lceil \log_2(\varepsilon h/8) \rceil \to \infty$.
3. **Uniform complete-cell count $t(h) \to \infty$:** Across all shells $j$ meeting $W_{h,m}$, the maximum cell width satisfies
   $$w_h \le \max_{2^j \in [\varepsilon h/8, 3h]} \left(\frac{2^j}{k_j} + 1\right) \le \frac{3h}{\min_{j \ge j_{\min}(h)} k_j} + 1.$$
   Because $G(N) \to \infty$ (no matter how slowly), $k_j = \max(1, \min(j, \lfloor \sqrt{G(2^{\lfloor j/2 \rfloor})} \rfloor)) \to \infty$ as $j \to \infty$, so $\min_{j \ge j_{\min}(h)} k_j \to \infty$, forcing $w_h = o(h)$. For $h \ge 64/\varepsilon$, the cells across all shells $j \ge 4$ partition $[16, \infty) \cap \mathbb{Z}$ into contiguous disjoint integer intervals whose shell boundaries coincide with cell boundaries. Any contiguous integer interval $W_{h,m} \subseteq [16, \infty)$ intersects at least $|W_{h,m}|/w_h$ cells, and only its leftmost and rightmost intersecting cells can be partial (even when $W_{h,m}$ straddles one or more dyadic shell boundaries $2^j$). Hence
   $$t(h) = \min_{0 \le m \le 2h + 4} \#\{C : C \subseteq W_{h,m}\} \ge \frac{\varepsilon h/4 - 1}{w_h} - 2 \longrightarrow \infty$$
   uniformly over all $0 \le m \le 2h + 4$ (note that $t(h)$ depends on the fixed pair $(G, \varepsilon)$, fixed before taking $h \to \infty$).
4. **Uniform middle-half width $\ge \sqrt{h}$:** Every cell in a shell $j$ meeting $W_{h,m}$ has $k_j \le j \le \log_2(3h)$, hence cell length $\ge \lfloor 2^j/k_j \rfloor > (\varepsilon h/8)/\log_2(3h) - 1$. Even allowing integer rounding of the middle half to lose up to 2 choices at each end (§2, line 36), every such cell offers at least $\frac{1}{2}((\varepsilon h/8)/\log_2(3h) - 1) - 2 \gg_\varepsilon h/\log h$ choices, which exceeds $\sqrt{h}$ for all $h \ge h_2(\varepsilon)$, uniformly in $m$ and independent of how rapidly $G$ grows.
5. **Conditional mass, integration, and summability:** For $h$ past all cutoffs (depending only on fixed $G, \varepsilon$), each group $(a, d)$ has conditional bad probability at most $\prod_{C \in \mathcal{F}_{h,m}} |M(C)|^{-1} \le h^{-|\mathcal{F}_{h,m}|/2} \le h^{-t(h)/2}$ (valid since $h \ge 1$ and $|\mathcal{F}_{h,m}| \ge t(h)$). Integrating over $\mathcal{F}_{h,m}^c$ gives unconditional group probability $\le h^{-t(h)/2}$. Summing over the $\le (4h + 8)^{|P|+|D|} \le (12h)^{|P|+|D|}$ groups yields total shell-$h$ bad probability
   $$\le (4h + 8)^{|P|+|D|} h^{-t(h)/2} \le 12^{|P|+|D|} h^{-2} = O_{P,D}(h^{-2})$$
   once $t(h) \ge 2(|P| + |D| + 2)$, which is summable in $h$. By the first Borel–Cantelli lemma, almost surely only finitely many shells $h$ have any violation (including equality), giving a strict inequality for all $q \ge q_0 = 16^{h^*}$ and all $p \ne 0$.

**Verdict for Item 3:** **PASS** (with Minor F-03 noting the explicit $h \ge 64/\varepsilon$ shell-entry cutoff).

---

### 2.4. Checklist Item 4 — Countable Intersections, Real $\varepsilon$, and Transcendence (§4)

Checked [`w1-p1-sharpness-twosided-astra.md:96-98`](w1-p1-sharpness-twosided-astra.md#L96-L98):

- **Countable intersection:** Finite subsets of primes are countable, so pairs $(P, D)$ of finite prime sets are countable; $\mathbb{Q} \cap (0, 1]$ is countable; amplitudes $A \in \{1, 8\}$ number two. Thus the intersection of all corresponding probability-1 events has probability 1.
- **Lifting from rational $\varepsilon' \in (0, 1]$ to all real $\varepsilon > 0$:** Given any real $\varepsilon > 0$, choose $\varepsilon' \in \mathbb{Q} \cap (0, \min(1, \varepsilon)]$. For all $q \ge \max(2, q_0(y_A, P, D, \varepsilon'))$, $q > 1 \implies q^{-(2+\varepsilon)} \le q^{-(2+\varepsilon')}$ (in fact valid even at $q = 1$), so the strict inequality (1) holds at $\varepsilon$.
- **Atomlessness and transcendence:** Every shell $j \ge 6$ has cell length $\ge \lfloor 2^j/j \rfloor \ge 10$, so infinitely many cells have $\ge 2$ middle-half choices under any rounding convention (and all cells $j \ge 4$ have $\ge 2$ choices under `trim = L // 4`). For any two distinct digit sequences $(d_i), (d'_i) \in \{0, A\}^{\mathbb{N}}$ ($A \in \{1, 8\}$) first differing at index $r$,
  $$\left|\sum_{i=1}^\infty (d_i - d'_i) 16^{-i}\right| \ge A \cdot 16^{-r} - \sum_{i=r+1}^\infty A \cdot 16^{-i} = \frac{14}{15} A \cdot 16^{-r} > 0,$$
  so the radix map is injective on the support of the product measure. Hence every singleton $\{\alpha\} \subset \mathbb{R}$ has preimage of size $\le 1$ and probability $\le 2^{-s}$ for every $s \ge 1$, i.e., probability $0$. Since $\overline{\mathbb{Q}} \cap \mathbb{R}$ is countable, both pushforward measures assign mass $0$ to $\overline{\mathbb{Q}}$, leaving a full-measure event on which both $y_1$ and $y_8$ are transcendental simultaneously.
- **Ordinary irrationality exponent $\mu(y_A) = 2$:** Transcendence implies irrationality, so Dirichlet's approximation theorem gives $\mu(y_A) \ge 2$, while $P = D = \varnothing$ in (1) (plus $p = 0$ via $y_A > 3$) gives $\mu(y_A) \le 2$.

**Verdict for Item 4:** **PASS.**

---

### 2.5. Checklist Item 5 — All-Prefix Concentration & Slow Gain Across All $b = 2^k$, and All-Radix Lower Gain via `GF-524` (§5)

Checked [`w1-p1-sharpness-twosided-astra.md:12-18,100-116`](w1-p1-sharpness-twosided-astra.md#L100-L116) against [`NormalityChecker/BinaryDiscrepancy.lean#L10-L13`](../../NormalityChecker/BinaryDiscrepancy.lean#L10-L13), [`NormalityChecker/Basic.lean`](../../NormalityChecker/Basic.lean), and [`NormalityChecker/Phase60AllRadixDiscrepancy.lean#L24-L28,L284-L288`](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L24-L28):

1. **Radix and discrepancy conventions:**
   - `BinaryDiscrepancy.lean` defines `radixDiscrepancy b x N` over `0 ≤ a ∧ a < c ∧ c ≤ 1` using `frequency (shift b x) a c N`, which counts `i ∈ Finset.range N` (i.e., $0 \le n < N$) with `a ≤ Int.fract (b^n * x) ∧ Int.fract (b^n * x) < c` (left-closed, right-open $[a, c)$). Matches Astra line 18 (with Nit 2 suggesting explicit $[a, c)$ notation).
2. **All-radix lower gain $R_N(y_A; b) \to +\infty$ for EVERY fixed integer $b \ge 2$ (`GF-524`):**
   - For any draw $y_A$ in the full-measure event of §4, any finite prime set $D$, and any real $\varepsilon > 0$: taking $P = \varnothing$ in (1) and restricting to $D$-smooth $q \ge \max(1, q_0)$ gives $s_D(q) = q$, hence $|y_A - p/q| > q^{-(1+\varepsilon)}$ for all nonzero $p \in \mathbb{Z}$. For $p = 0$, $|y_A - 0/q| = y_A > 3 > 1 \ge q^{-(1+\varepsilon)}$ for all $q \ge 1$.
   - Thus `SmoothBound y_A` holds verbatim as defined at `Phase60AllRadixDiscrepancy.lean:24-27`.
   - Applying the kernel-verified `NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_smoothBound` (`Phase60AllRadixDiscrepancy.lean:284-288`, `GF-524`) yields $R_N(y_A; b) \to +\infty$ for **every fixed integer $b \ge 2$** on that same draw $y_A$.
3. **Exact spike alignment in base $b = 2^k$ for ARBITRARY $k \ge 1$:**
   - For $y_A = 3 + A \sum_{t \in T} 16^{-t}$ ($T \subseteq \mathbb{Z}_{\ge 16}$), each hex spike $t \in T$ contributes $2^{-4t}$ ($A = 1$) or $2^{-(4t - 3)}$ ($A = 8$), placing distinct binary `1` bits at 1-indexed fractional bit positions $m = 4t$ or $m = 4t - 3$ (all $\ge 61$, pairwise distinct, zero carries).
   - Grouping binary bits into length-$k$ base-$b$ fractional digits $d_i$ ($i \ge 1$, occupying binary positions $(i - 1)k + 1, \dots, ik$), a binary `1` at position $m$ falls in base-$b$ digit $i = \lceil m/k \rceil$ (i.e., $\lceil 4t/k \rceil$ for $A = 1$, $\lceil (4t - 3)/k \rceil$ for $A = 8$).
   - If $d_i \ne 0$ for some $1 \le i \le X$, then some spike satisfies $4t - 3 \le m \le ik \le kX$, hence $t \le (kX + 3)/4$. Because each spike hits at most one base-$b$ block (and multiple binary `1`s in one block still yield only one nonzero base-$b$ digit),
     $$H_b(X) = \#\{1 \le i \le X : d_i \ne 0\} \le \#\{t \in T : t \le (kX + 3)/4\}$$
     holds for **every** $k \ge 1$, **every** $X \ge 1$, and **both** $A \in \{1, 8\}$.
4. **All-prefix upper bound (7) along the ENTIRE integer sequence $N \ge 2$:**
   - Fix $b = 2^k$ ($k \ge 1$) and any integer $N \ge 2$. Set $K = \lceil \log_b N \rceil \ge 1$, so $b^K \ge N$ and $0 < b^{-K} \le 1/b < 1$.
   - For any $0 \le n < N$, $x_n = \{b^n y_A\} = \sum_{j=1}^\infty d_{n+j} b^{-j}$. If $d_{n+1} = \cdots = d_{n+K} = 0$, then $0 \le x_n \le b^{-K}$, and in fact **$x_n < b^{-K}$ strictly** (so $x_n \in [0, b^{-K})$) because $y_A$ has infinitely many zero base-$b$ digits and never ends in $(b - 1)^\infty$ (see Minor F-02).
   - Each nonzero digit $d_i$ ($1 \le i \le N + K - 1$) affects at most $K$ starting indices $n \in [i - K, i - 1] \cap [0, N - 1]$. Thus the number $B$ of starts $0 \le n < N$ outside $[0, b^{-K})$ satisfies $B \le K H_b(N + K - 1) \le K H_b(N + K)$.
   - Evaluating `radixDiscrepancy` on the half-open subinterval $[0, b^{-K})$ gives $D_N \ge (N - B)/N - b^{-K} = 1 - b^{-K} - B/N$, hence Eq. (7) holds for **every** $N \ge 2$:
     $$0 \le N(1 - D_N(y_A; b)) \le N b^{-K} + K H_b(N + K) \le 1 + K H_b(N + K).$$
5. **Delayed schedule, arbitrary jumps of $G$, and simultaneous asymptotics:**
   - For all $N \ge 2$, $(k(N + K) + 3)/4 \le C_k N$ (with a constant $C_k$ depending only on $k$, e.g., $C_k = k$). Relevant hexadecimal shells $j \ge 4$ satisfy $2^j \le C_k N$, so there are $\le \log_2(C_k N) = O_k(\log N)$ such shells.
   - For every such shell, $2^{\lfloor j/2 \rfloor} \le \sqrt{2^j} \le \sqrt{C_k N} \le N$ once $N \ge C_k$. Because $G$ is nondecreasing, $G(2^{\lfloor j/2 \rfloor}) \le G(N)$ holds **even if $G$ jumps arbitrarily steeply immediately past $N$**, giving $k_j \le \max(1, \sqrt{G(N)}) \le 1 + \sqrt{G(N)}$. Independently, $k_j \le j = O_k(\log N)$.
   - Summing over the $O_k(\log N)$ shells and multiplying by $K = \lceil \log_b N \rceil = O_k(\log N)$ in (7) yields, along **all** integer prefixes $N \to \infty$:
     $$1 - D_N(y_A; 2^k) = O_k\!\left(\frac{(\log N)^3}{N}\right) \to 0, \qquad R_N(y_A; 2^k) = O_k(1 + \sqrt{G(N)}) = o(G(N)).$$
   - Quantifier order is cleanly honored: the measure depends only on $G$; a single draw works for every integer $b \ge 2$ (lower gain) and every $b = 2^k$ (upper concentration and slow gain), with cutoffs allowed to depend on $b$. Non-power-of-two upper concentration is rightly left **Open**.

**Verdict for Item 5:** **PASS** (with Minor F-02 on explicitly justifying strict $x_n < b^{-K}$).

---

### 2.6. Checklist Item 6 — Independent Exact Replay, AST Audit, and Script Verification (§6)

1. **Dual-mode exact replay (Windows CPython, repository root):**
   - `python -I -B scripts/phase61_w1_p1_sharpness_astra.py`: exit `0`, stderr `0` bytes, stdout `501` bytes.
   - `python -I -B -O scripts/phase61_w1_p1_sharpness_astra.py`: exit `0`, stderr `0` bytes, stdout `501` bytes.
   - Byte-identical stdout across both modes; exact SHA-256 parity with [`w1-p1-sharpness-twosided-astra.md:131`](w1-p1-sharpness-twosided-astra.md#L131):
     - Source (`12,014` bytes): `6ae2e18c5ce5b2c696a8a97cdaa5737c6b972fea3713dd8540ac3299a5b6fa80` (exact match).
     - Stdout (`501` bytes): `74c1e43058c3af363591ef3592b786e55270d83eafe8d4e6e152d58defdd4d10` (exact match).
     - Stderr (`0` bytes): empty in both modes.
   - Both audited files verified pure LF (`0` CRLF bytes).
2. **Independent AST audit:**
   - Parsed the entire 296-line script independently with `ast.parse`:
     - Imports: `ast`, `sys`, `collections.defaultdict`, `fractions.Fraction`, `itertools.product`, `math.gcd`, `math.isqrt`, `pathlib.Path` (stdlib-only, zero numeric-float or third-party modules).
     - `ast.Div`: `0` occurrences (covers `/` and `/=`).
     - `ast.Assert`: `0` occurrences (runtime checks use `check()` raising `ValueError`, active under `-O`).
     - `float`/`complex` constants, names, attributes, or aliases: `0` occurrences.
     - Every `ast.Pow` (`**`) node (33 total) has a strictly nonnegative integer exponent (no float-returning negative integer powers).
   - Embedded 10 rejection fixtures verified.
3. **Line-by-line mathematical verification of script functions:**
   - `check_groups()` (lines 52–82): Correctly preserves raw signed and unreduced presentations across 5 prime-set pairs and $Q \in \{1, 16\}$, sorts by `Fraction(p, q)`, checks `ad | det`, handles duplicate centers vs. separated neighbors (`xx - x > r`), and reproduces `13622 3775 1237 36`.
   - `shell_count()` (lines 85–95) & `check_cell_counts()` (lines 111–157): Verified exact equivalence of all three schedule formulas in §6 line 128 at $n = 2^{\lfloor j/2 \rfloor}$ (in particular for `plateau`, `(1 + level).bit_length() - 1 == floor(log_2(1 + L))` and `(1 + log_level).bit_length() == 1 + floor(log_2(1 + floor(log_2(1 + L))))`). Verified that integer eligibility `m + left < first and last <= m + right` with `left = (eps * h) // 4`, `right = (eps * h) // 2` matches `(m + eps*h/4, m + eps*h/2]` exactly for rational `eps`, that `first_shell..last_shell` misses no eligible cell, and that `brute=True` independently validates the full sweep at $h = 256, 1025$.
   - `check_scales()` (lines 160–186): Verified exact integer power comparison `(512 * r) ** den < mesh ** den * q0` and `(512 * r) ** den < (r - width) ** den * q0` for $\varepsilon = 1/\mathrm{den}$, and $128$ distinct words in `middle(16, 31) × middle(32, 63)`. Flagged amplitude $A = 1$-only scope in Minor F-01.
   - `log_interval()`, `discrepancy()`, `arc_oracle()`, `check_prefixes()` (lines 189–270):
     - `log_interval(x, 16)`: Exact positive-term $\operatorname{atanh}$ series with exact geometric tail bound for $1 \le x \le 2$.
     - `discrepancy()` and `arc_oracle()`: Verified Niederreiter's exact formula $D_N = 1/N + \max_i(i/N - x_{(i)}) - \min_i(i/N - x_{(i)})$ (valid even with ties) and circular consecutive-block equivalence.
     - `check_prefixes()`: Verified that $G = 1$ on $n \le 16$ gives $k_j = 1$ for $j = 4, \dots, 9$, that spikes $3 \cdot 2^{j-1} = (24, 48, 96, 192, 384, 768)$ sit at the exact midpoints of the middle halves, and that every continuation has fractional part `(low + theta) / unit` ($0 < \theta < 1$, `unit = 15 * 16^1023`). Crucially verified the **affine-extremizer theorem** used on lines 244–246: because `residue + b^k < unit` prevents wrapping, every phase $x_k(\theta)$ is affine on $[0, 1]$; equal sort orders `order(0) == order(1)` force nondecreasing order $x_{p_0}(\theta) \le \cdots \le x_{p_{n-1}}(\theta)$ for **all** $\theta \in [0, 1]$ by convexity, making every sorted score $S_i(\theta) = i/n - x_{p_i}(\theta)$ affine on $[0, 1]$; equal extremizers `(largest, smallest)` at $\theta = 0$ and $\theta = 1$ therefore force the exact same extremizers and exact affine identity $D_n(\theta) = \frac{1 + i^* - j^*}{n} + x_{p_{j^*}}(\theta) - x_{p_{i^*}}(\theta)$ throughout the entire cylinder $\theta \in [0, 1]$. Also verified that continuation spikes at $t \ge 1024$ have base-$b$ digit index $\ge \lceil 4096/5 \rceil = 820 \gg 200 \ge n + k$, so `hits` is exact for every continuation in the cylinder.
     - Independent Python recomputation of $D_{192}$ from first principles across $\theta \in \{0, 1/2, 1\}$ confirmed all four printed tuples:
       - Base `2`: $D_{192} = 182/192 + x_{96} - x_{90}$, $\lfloor 10^6 R_{192} \rfloor = 470311$.
       - Base `8`: $D_{192} = 189/192 + x_{128} - x_{30}$, $\lfloor 10^6 R_{192} \rfloor = 217066$.
       - Base `16`: $D_{192} = 188/192 + x_{96} - x_{22}$, $\lfloor 10^6 R_{192} \rfloor = 171844$.
       - Base `32`: $D_{192} = 187/192 + x_{154} - x_{37}$, $\lfloor 10^6 R_{192} \rfloor = 235155$.

**Verdict for Item 6:** **PASS** (with Minor F-01 and Nits F-04, F-06).

---

## 3. Findings Register

| ID | Severity | Location | Summary |
|---|---|---|---|
| **F-01** | **Minor** | [`phase61_w1_p1_sharpness_astra.py:173,183-185`](../../scripts/phase61_w1_p1_sharpness_astra.py#L173), [`w1-p1-sharpness-twosided-astra.md:128`](w1-p1-sharpness-twosided-astra.md#L128) | `check_scales()` tests only amplitude $A = 1$ (`width = Fraction(1, 15 * 16 ** m)` and $A = 1$ words) and does not sample $r$ close to the upper endpoint $8$ (since `(u=0, c=15)` is skipped, leaving only `r = 1, 3/2` in $[1, 8)$), while §6 line 128 does not disclose that `check_scales()` specializes to $A = 1$ (unlike line 129, which explicitly states "with amplitude 1" for `check_prefixes()`). |
| **F-02** | **Minor** | [`w1-p1-sharpness-twosided-astra.md:106`](w1-p1-sharpness-twosided-astra.md#L106) | §5 states that vanishing digits $n + 1, \ldots, n + K$ imply $x_n \in [0, b^{-K})$ without adding the one-phrase reason why the strict upper bound $x_n < b^{-K}$ holds (namely, $y_A$ has infinitely many zero digits and cannot end in trailing $(b - 1)^\infty$). |
| **F-03** | **Minor** | [`w1-p1-sharpness-twosided-astra.md:5-11,67,83`](w1-p1-sharpness-twosided-astra.md#L5-L11) | (a) In the Uniformity Lemma (line 83), covering $W_{h,m}$ entirely by cells of shells $j \ge 4$ requires $h \ge 64/\varepsilon$ (so $W_{h,m} \subseteq [16, \infty)$), which is left implicit under "for all large $h$". (b) In the head statement (lines 5–11), adding $q_0 \ge 1$ and $s_\varnothing(n) = 1$ inline alongside (1) makes the front theorem self-contained (matching Yu Thms 1.1 & 1.6(1)). (c) On line 67, $\max(0, \cdot)$ in $m = \max(0, \lceil \log_{16}(1/r) \rceil + 2)$ is harmlessly redundant since $r < 8 \implies m \ge 2$ automatically. |
| **F-04** | **Nit** | [`w1-p1-sharpness-twosided-astra.md:128`](w1-p1-sharpness-twosided-astra.md#L128) | The §6 height list enumerates six heights ($256, 1025, 2^{24}, 2^{64}, 2^{256}, 2^{1024}$) before reporting the seventh height $h = 2^{16384}$ for the middle (`slow`) schedule two sentences later; noting "(plus $2^{16384}$ for the middle schedule)" inline keeps the list exact on first read. |
| **F-05** | **Nit** | [`w1-p1-sharpness-twosided-astra.md:18,28`](w1-p1-sharpness-twosided-astra.md#L18) | Line 18 says "half-open subintervals of $[0, 1]$"; writing $[a, c) \subseteq [0, 1]$ ($0 \le a < c \le 1$) matches `NormalityChecker/BinaryDiscrepancy.lean#L11-L13` verbatim. Line 28 links `[Krisman, §6]` to `#page=12` (accurate for the start of §6; Propositions 6.1–6.2 themselves appear on p. 13). |
| **F-06** | **Nit** | [`phase61_w1_p1_sharpness_astra.py:17-25`](../../scripts/phase61_w1_p1_sharpness_astra.py#L17-L25), [`w1-p1-sharpness-twosided-astra.md:131`](w1-p1-sharpness-twosided-astra.md#L131) | The embedded AST self-audit checks `ast.Div`, `ast.Assert`, and `float`/`complex` literals/identifiers without explicitly checking negative exponents in `ast.Pow` or `decimal.Decimal` (independent audit confirmed zero such occurrences). For downstream `W1-P2` promotion hygiene, the internal host name `Hail` on line 131 should remain internal to phase notes and not appear in public paper prose. |

### Detailed Discussion of Minor Findings

- **F-01 (`Minor`):** Analytically, §4 handles both $A = 1$ and $A = 8$ seamlessly via $L \le (A/15) 16^{-m} \le (A/3840) r$ (leaving $L/r \le 1/480$ even at $A = 8$), and for $r \in [1, 8)$ the grid ratio is bounded by $2^{20} Q^{-\varepsilon/2} < 2^{21} Q^{-\varepsilon/2}$. In the verifier, `check_scales()` sets `width = Fraction(1, 15 * 16 ** m)` and skips `(u=0, c=15)` because $15 \ge 8$, leaving only $r \in \{1, 3/2\}$ above $1$ and amplitude $A = 1$ only. Either adding $A = 8$ and a near-endpoint sample such as `c = Fraction(15, 2)` at `u = 0` to `check_scales()`, or explicitly stating "at amplitude 1" in §6 line 128, aligns the finite certificate completely with §§2–5.
- **F-02 (`Minor`):** In Lean (`NormalityChecker/BinaryDiscrepancy.lean#L11-L13`), `frequency` uses half-open intervals `a ≤ u i ∧ u i < c`. Concluding $x_n \in [0, b^{-K})$ from $d_{n+1} = \cdots = d_{n+K} = 0$ requires strict inequality $x_n < b^{-K}$, which fails for terminating-alias $(b - 1)^\infty$ tails in general but holds for every draw $y_A$ because every shell $j \ge 4$ has at most $j$ ones among $4 \cdot 2^j$ bits (hence infinitely many zero base-$b$ digits). Adding one phrase in §5 makes both the paper proof (`W1-P2`) and the Lean handoff (`W1-F2`) completely self-contained.
- **F-03 (`Minor`):** None of (a)–(c) affects validity: (a) for $h \ge 64/\varepsilon$, $\varepsilon h/4 \ge 16 \implies W_{h,m} \subseteq [16, \infty)$ is tiled completely by shells $j \ge 4$; (b) $q_0 \ge 1$ and $s_\varnothing(n) = 1$ are already implied by the domain $n \ge 1$ and standard empty-product convention (and stated in §1 line 22); (c) keeping $\max(0, \cdot)$ is harmless, though simplifying to $m = \lceil \log_{16}(1/r) \rceil + 2$ (and noting $r < 8 \implies m \ge 2$) slightly streamlines §4 and the `W1-F2` scale interface.

---

## 4. Wave II Handoff Assessment & Verdict

- **`W1-P2` (Candidate S paper draft):** The theorem statement, §§2–5 proof, Yu rational-grouping attribution, and Krisman comparison are ready for direct incorporation into Candidate S (folding in F-02 and F-03(a)–(b) in prose, and keeping `Hail` out of public paper text per F-06). The remark on line 135 explaining why two-sided Ridout for $y_8 = 8y_1 - 21$ must be proved directly at amplitude $A = 8$ rather than by affine shift (since $p \mapsto p + 21q$ alters $s_P(|p|)$) is sharp and worth retaining.
- **`W1-F2` (Lean sharpness formalization):** All three deterministic interfaces outlined on line 137 — the smooth-part determinant divisibility $ad \mid pq' - p'q$ and separation (3), the coarse-scale inequalities (5) and $2\delta < 16^{-M}$ for $16^{-(2h+2)} \le r < 8$, and the digit-grouping count $K H_b(N + K)$ with bit index $4t$ or $4t - 3$ and grouped index $\lceil 4t/k \rceil$ or $\lceil (4t-3)/k \rceil$ — are mathematically exact and cleanly decoupled from measure theory. Note F-02 when formalizing $x_n \in [0, b^{-K})$ against `NormalityChecker.radixDiscrepancy`.
- **Evidence-label discipline:** Properly separates `Paper proof` (almost-sure two-sided sparse theorem), `Kernel-verified` (`NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_smoothBound`), `External input` (Yu `2612.11441v1` and Krisman `2612.00577v1`, used only for source comparison and not as hypotheses of the $y_G$ theorem), `Finite certificate` (exact Python verifier), and `Open` (concentration/upper rate in non-power-of-two bases for this measure). Baseline commit `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` matches `git rev-parse HEAD`.

**Final Verdict:** **`Accept with minor fixes`** (`0 Critical`, `0 Major`, `3 Minor`, `3 Nit`). **Cross-provider AI review is not independent human peer review.**
