# Phase 95 Package C2 — Independent Adversarial Proof & Code Review

- **Target package:** `notes/phase95/Hidden/Extensions/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Base commit SHA:** `8ff502aa1a35955bb13d3ee480a81641af02c026`
- **Review branch:** `t3/phase95-c2-extensions-review`
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex; reviewing family: Gemini)
- **Verdict:** **ACCEPT WITH MINOR NOTES**
- **Findings count:** **0 Blocker · 0 Major · 3 Minor**

> **Evidence & review disclaimer.** Finite computations and replay scripts certify only their stated finite arithmetic, combinatorial, and structural inputs; they do not certify infinite limits, Fourier decay envelopes, asymptotic onsets, or existence of the selected transcendental real. Cross-model automated review is not independent human peer review.

---

## 1. Executive Summary

Package C2 (`notes/phase95/Hidden/Extensions/`) extends Phase 95 C1 and Phase 94 `GF-676` along three major directions:

1. **Quantitative box separation (§1):** Exact all-length omitted-box volume $(3r)^{-r}$ and star-discrepancy floor $\frac{1}{2}(3r)^{-r}$ for a single sum of $r = k+1 \ge 2$ consecutive powers; explicit subsequence star-discrepancy bounds $D_{9d}^\star > \frac{1}{24(96W)^r}$ ($d \ge 22$) for multiple prescribed maps (giving a uniform floor $\frac{1}{24(96r_0)^{r_0}}$ for unit-sign supports of size $\le r_0$, including countably many triples); and a sharp proof that no positive dimension-independent subsequence floor can exist when minimal exclusion sizes are unbounded ($\limsup_N D_N \le 2^{1-r}$).
2. **Arbitrary-order multidimensional box law (§2 & §5):** Transfers the universal trial-index law $N^{-1}\log J_{\mathcal{L},S,x}(N,\epsilon) \to I(\epsilon)$ across all four tests (persistent/instantaneous, extreme/star) and arbitrary predetermined injective base lists $\mathcal{L}$ under a localized vector Fourier hypothesis (3) covering Haar measure, Lebesgue rational tuples, curved Cantor images ($\sigma = 1/36$), §4's changing-density limit laws ($\sigma = 1/16$), and the original `GF-676` §8 laws, together with computable onsets for any uniformly total computable array of candidate lists.
3. **Countable prescribed failures with non-degenerating late-stage Fourier decay (§3 & §4):** Constructs one atomless computable limit measure $\lambda$ and one computable transcendental $x$ realizing countably many prescribed failures—unweighted disjoint triples $\{3m-2, 3m-1, 3m\}$, computably locally finite antichains with unit signs (ordinary sums on positive intervals), and arbitrary decidable antichains with integer weights—while preserving a uniform fixed Fourier exponent $1/16$ across all stages and computable prefactors $2(B_i+1)$ on the limit law.

Every mathematical proof, constant, quantifier, effectiveness claim, and obstruction survived independent adversarial falsification attempts. No hidden degeneracy was found in late-stage densities, derivative bounds, coefficient heights, localizations, or onsets. The standalone verifier `notes/phase95/Hidden/Extensions/verify.py` uses zero floats, complex numbers, true divisions, or `assert` statements; replays byte-identically to `expected.txt` (`588` B, SHA-256 `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83`) with empty `stderr` under both `python -I -B` and `python -I -B -O` in isolated scratch directories; matches an independent exact arithmetic cross-check across all 13 transcript lines; and cleanly rejects all deliberate corruptions. `LS-82` and `LS-85` remain untouched and frozen.

---

## 2. Adversarial Mathematical Verification

### 2.1 Quantitative Box Separation (`README.md` §1, lines 35–80)

1. **Single sum at every length (lines 37–51):**
   - For $r = k+1 \ge 2$ and $f(t) = t + \dots + t^r$, on $[0, 1]$ we have $f'(t) \ge 1$ and $f''(t) \ge 2$, with $f([0, 1]) = [0, r] \supseteq [0, 1]$. Moreover $f'(0) = 1 > 0$, so $g = f^{-1}$ extends analytically to a neighborhood of $[0, 1]$ with $g([0, 1]) = [0, g(1)] \subset [0, 1)$.
   - For a transcendental $x = g(Y)$ with fair ternary Cantor code $Y \in [0, 1]$ (digits $0, 2$), $Y = f(x)$ is transcendental, hence irrational and not a ternary endpoint, so $\{3^i Y\} \notin [1/3, 2/3)$ for every $i \ge 0$.
   - Set $w = 1/(3r)$ and $B = [1/3, 1/3 + w) \times [0, w)^{r-1}$. Since $1/3 + 1/(3r) \le 1/2 < 1$, $B \subset [0, 1)^r$ is valid. Every $(u_1, \dots, u_r) \in B$ satisfies $1/3 \le \sum_{j=1}^r u_j < 1/3 + r/(3r) = 2/3$, so the sum does not wrap modulo $1$, forcing $\{3^i Y\} = \sum_{j=1}^r \{3^i x^j\} \in [1/3, 2/3)$—impossible.
   - Hence $B$ has empirical mass $0$ at every $N \ge 1$, giving $D_N \ge \mathrm{vol}(B) = (3r)^{-r}$. Writing $B = \big([0, 1/3+w)\times[0,w)^{r-1}\big) \setminus \big([0, 1/3)\times[0,w)^{r-1}\big)$ expresses $B$ as a difference of two anchored boxes (only the first coordinate is shifted from $0$), so the triangle inequality gives $D_N^\star \ge \frac{1}{2}(3r)^{-r}$ at every $N \ge 1$.
   - Extending extra coordinates by $[0, 1)$ preserves both anchored boxes and volume, transferring the exact floor to every superset of $\{1, \dots, r\}$. For $\epsilon < \frac{1}{2}(3r)^{-r}$, base $3$ fails instantaneous star at every $N \ge 1$, bounding all four indices by $\mathrm{pos}_{\mathcal{L}}(3)$ whenever $3 \in \mathcal{L}$.
   - *Pole check at $y = 0$:* Although $g(0) = 0$ is a pole of negative powers $t^{-m}$, every transcendental code $y \in \mathcal{C}$ has $y > 0$ (infinitely many digits $2$), so a sufficiently deep prefix cylinder $J_w = [u_w, u_w + 3^{-n}]$ containing $y$ has $u_w > 0$ and avoids $0$ on its closed hull, matching §5's safe-cylinder cover.
   - *Branch caveat:* Explicitly noted that this all-length floor chooses the branch $[0, 1]$ deliberately and does not transfer across arbitrary rational rescalings of $Y$.

2. **Several sums on subsequences (lines 53–71):**
   - For $F(t) = \sum_{n \in T} a_n t^n$ ($a_n \in \mathbb{Z}\setminus\{0\}$, $r = |T|$, $W = \sum |a_n|$), if the projection $\pi(z) = \{\sum a_n z_n\}$ has absolute error $\ge \Delta$ on an interval, complementing a deficit gives excess $\ge \Delta$ on a circle arc $A$. Conditioning on any one coordinate $z_{n_0}$ ($a_{n_0} \ne 0$) shows $\pi_*(\mathrm{vol}) = \mathrm{Leb}_{\mathbb{T}}$.
   - Covering $\pi^{-1}(A)$ by the union $U$ of all $1/m$-grid cells meeting $\pi^{-1}(A)$ satisfies $\mu_N(U) \ge |A| + \Delta$. Any $z \in U$ lies within $\ell_\infty$-distance $< 1/m$ of some $z' \in \pi^{-1}(A)$, so $\pi(z)$ lies within circular distance $W/m$ of $A$, giving $\mathrm{vol}(U) \le \mathrm{vol}(\pi^{-1}(A^{(W/m)})) \le |A| + 2W/m$.
   - Averaging $\mu_N(U) - \mathrm{vol}(U) \ge \Delta - 2W/m$ over at most $m^r$ disjoint grid cells and writing a winning cell as an inclusion-exclusion combination of $2^r$ anchored boxes yields (1): $D_N^\star \ge \frac{\Delta - 2W/m}{(2m)^r}$, extending to any superset of $T$.
   - In §4, condition (9) enforces $L^8 F(t) \in \mathbb{Z} + [1/(4L), 3/(4L)]$ with $L = 3^d$ for infinitely many $d$ per map $F$. Writing $L^8 F(t) = M + u$ with $M \in \mathbb{Z}$ and $u \in [1/(4L), 3/(4L)]$ works verbatim for **negative** $F(t)$ as well as positive $F(t)$. For $0 \le k \le d - 1$, $3^k u \in (0, 1/4) \subset [0, 1/3)$, giving $d$ consecutive ternary zeros at indices $i = 8d, \dots, 9d - 1$. For $0 \le k \le d - 4$ ($d - 3$ indices, all $< 9d$), $3^k u \le 3^{d-4}\cdot\frac{3}{4\cdot 3^d} = \frac{1}{108} < \frac{1}{81}$, giving excess on $[0, 1/81)$ at $N = 9d$ at least $\frac{d-3}{9d} - \frac{1}{81} = \frac{8d - 27}{81d}$, which strictly exceeds $1/12$ iff $15d > 324 \iff d \ge 22$ (verified: $47/567 < 1/12$ at $d = 21$; $149/1782 > 1/12$ at $d = 22$). Also $9E_{9d} - 8E_{8d} = 2/3 \implies \max(|E_{9d}|, |E_{8d}|) \ge 2/51$ is exact.
   - Taking $m = 48W$ in (1) gives the strict bound (2): $D_{9d}^\star > \frac{1/12 - 1/24}{(96W)^r} = \frac{1}{24(96W)^r}$. Because (2) is strict, even at equality $\epsilon = \frac{1}{24(96W)^r}$ base $3$ fails persistently at every $N$ and along $N = 9d$ instantaneously (giving $\liminf N^{-1}\log J = 0$). Clear separation from all-length omitted boxes and instantaneous $\limsup = 0$ is maintained.

3. **Impossibility of a dimension-free floor (lines 73–80):**
   - For a minimal exclusion $S$ of size $r \ge 2$, every proper nonempty subtuple is jointly normal in base $3$, so $\delta_N \to 0$ (maximum extreme discrepancy over the $2^r - 2$ proper nonempty subtuples, via finite grid approximation).
   - Flipping each side of length $> 1/2$ to its circle complement $[0, 1) \setminus I_j$ (a union of at most $2$ disjoint half-open intervals) one coordinate at a time keeps every intermediate side a union of at most $2$ disjoint intervals. At each flip on coordinate $m$, the disjoint union $A \sqcup A'$ is a cylinder over the $(r-1)$-element proper subtuple $S \setminus \{m\}$ decomposed into at most $2^{r-1}$ disjoint boxes, so $|\Delta(A) + \Delta(A')| \le 2^{r-1}\delta_N$.
   - After at most $r$ flips, the final product $A_{\rm final}$ has all side lengths $\le 1/2$, hence $\mathrm{vol}(A_{\rm final}) \le 2^{-r}$ and $\mu_N(A_{\rm final}) \le \mu_N(\text{projection onto } r-1 \text{ sides}) \le 2^{1-r} + 2^{r-1}\delta_N$. Since $0 \le \mathrm{vol}(A_{\rm final}) \le 2^{-r} < 2^{1-r}$, we get $|\Delta(A_{\rm final})| \le 2^{1-r} + 2^{r-1}\delta_N$, hence $|\Delta(B)| \le 2^{1-r} + (r+1)2^{r-1}\delta_N$ uniformly over all boxes $B$. Letting $N \to \infty$ gives $\limsup_N D_N \le 2^{1-r}$, ruling out any positive floor uniform over unbounded $r$. **Verified; airtight.**

---

### 2.2 Countable Prescribed Failures & Non-Degenerating Uniform Exponent $1/16$ (`README.md` §§3–4, lines 176–254)

1. **Eligibility & decision algorithm (§3, lines 176–182):**
   - For distinct nonzero integer monomials on $S$, Laurent-coefficient uniqueness gives ineligibility iff $\exists T \in \mathcal{A}$ with $T \subseteq S$ for any nonzero integer weights $a_{T,n}$.
   - For a general finite rational tuple $\mathbf{R} = (R_1, \dots, R_D)$ over $\mathbb{Q}(t)$, clearing a common polynomial denominator $Q \in \mathbb{Q}[t]\setminus\{0\}$ ($R_i = P_i/Q$, $B = \max(\deg Q, \deg P_1, \dots, \deg P_D)$) and first verifying independence of $1, R_1, \dots, R_D$ forces any linear relation $\sum c_i R_i = c_0 + \lambda F_T$ to have $\lambda \ne 0$, hence $Q F_T \in \mathbb{Q}[t]$ of degree $\le B$. Because the extreme Laurent coefficients of $Q F_T$ cannot cancel, $\min T \ge -\mathrm{ord}_0 Q$ and $\max T \le B - \deg Q$, reducing eligibility to finitely many membership queries and linear-rank tests. **Verified; airtight.**
   - *Local finiteness without effective completion (line 182):* Enumerating $\{2e+1, 2e+2\}$ when TM $e$ halts produces a c.e., pairwise disjoint (hence locally finite) antichain whose eligibility predicate decides halting. As noted in Minor finding `C2-m1`, even a *decidable* locally finite antichain ($\{2e+1, 2\langle e, s\rangle + 2\}$ for halting time $s$) fails computable incidence completion and breaks Item 2's $\min|n| \le B$ listing while remaining handled by Item 3's weighted construction.

2. **Effective separation condition (6) and three constructions (§3, lines 184–203):**
   - *Item 1 (unweighted disjoint triples):* $F(t) = t^n P(t)$ ($n = 3m - 2$, $P = 1 + t + t^2 = (t+1/2)^2 + 3/4 \ge 3/4$ everywhere). With $C \ge 1$ bounding $|tP'/P|, |t^2P''/P|$ on $J$, $tF'/(t^n P) \in [n-C, n+C]$ and $t^2F''/(t^n P) \ge n(n-1) - 2nC - C$. For $n \ge 8(C+1)$, $4(n(n-1) - 2nC - C) - n(n+C) = 3n^2 - (9C+4)n - 4C \ge 120C^2 + 276C + 160 > 0$, giving $|tF''/F'| \ge n/4$ and $F', F'' \ne 0$ even on negative intervals.
   - *Item 2 (computably locally finite supports):* On $J$ with $u = \sigma t \in [a, b]$ ($0 < a < b < 1$ or $1 < a < b$) and $F_T = \sum_{n \in T} u^n$, every term of $t^2 F_T'' = \sum n(n-1) u^n$ is positive once $q = \min_{n \in T} |n| \ge 2$ (both $n \ge 2$ and $n \le -2$ satisfy $n(n-1) \ge (q-1)|n| > 0$), giving $t^2 F_T'' \ge (q-1)|t F_T'|$. For mixed-sign $T$, the opposing tail is bounded by $\sum_{j \ge 1} j a^{-j} = a/(a-1)^2$ ($a > 1$) or $b/(1-b)^2$ ($b < 1$), while any single dominant-sign term has magnitude $\ge q$, guaranteeing $t F_T' \ne 0$ for large $q$. Because shrinking $J$ to avoid early derivative roots preserves $a' \ge a > 1$ (resp. $b' \le b < 1$), the cutoff remains valid, and all supports with $q \le Q_0$ are computed from the $2Q_0$ complete incidence lists for $1 \le |n| \le Q_0$.
   - *Item 3 (decidable antichains with arbitrary overlap):* Choosing $p \in T$ maximizing $|p|$ (ties to smaller integer) ensures $p \ne 1$ (since $|T| \ge 2$, $0 \notin T$, and $T = \{-1, 1\}$ picks $p = -1$), hence $|p - 1| \ge 1$. Choosing integer $A_T \ge 1$ so $|tG'|, |t^2G''| \le \frac{1}{4} A_T |p t^p|$ on $J$ yields $\frac{3}{4} A_T |p t^p| \le |t F_T'| \le \frac{5}{4} A_T |p t^p|$ and $|t^2 F_T''| \ge \frac{4|p-1|-1}{4} A_T |p t^p|$, hence $F_T', F_T'' \ne 0$ and $|t F_T''/F_T'| \ge \frac{4|p-1|-1}{5} \to \infty$ as $|p| \to \infty$. Bounded $|p|$ leaves finitely many subsets of $[-M, M]\setminus\{0\}$ to test via membership alone.

3. **Local certificates & coverage without infinite intersection (§3, lines 204–215):**
   - For each eligible $(\mathbf{R}, K)$, freezing the ratio bound $B_0$ on an initial pole/critical-point-free neighborhood $J_0$ of a transcendental $x$ before applying (6) with $B_0 + 1$ fixes a **finite** exceptional family $\mathcal{E}(B_0 + 1)$ whose Wronskian-type numerators $S'' F_T' - S' F_T''$ are nonzero rational functions (vanishing identically implies $(S'/F_T')' \equiv 0 \implies S \in \mathbb{Q} + \mathbb{Q} F_T$, contradicting eligibility). Shrinking $J' \subseteq J_0$ preserves $B_0$ and avoids the finitely many algebraic zeros on $\mathcal{E}(B_0 + 1)$, while for all $T \notin \mathcal{E}(B_0 + 1)$, $|t(S'' F_T' - S' F_T'')| \ge |S' F_T'|((B_0 + 1) - B_0) = |S' F_T'|$, giving $|S'' F_T' - S' F_T''| \ge |S' F_T'|/\max_J|t| > 0$. The identity phase $S(t) = t$ has $B = 0$ and (7) equal to $-F_T'' \ne 0$ on all of $J$.

4. **Late-stage uniformity in §4 (lines 217–254):**
   - Checked explicitly for silent degeneracy of densities, derivative bounds, heights, localization, and onsets:
     - **Acyclicity:** Certificate enumeration is strictly independent of the stage schedule; stage $j$ protects only certificates $1, \dots, j$ and depends only on $w_{j-1}$ and the current active map $F = F_T$; no uniform height or derivative bound across $T \in \mathcal{A}$ is assumed.
     - **Harmonic estimate ($C_j L^{-2}$):** With $u = F(t)$ (endpoints reordered when $F' < 0$, converting $1/F'$ to $1/|F'|$), $\phi(u) = k L^8 u - \xi H(u)$ has fixed-sign $\phi'' = -\xi H''$ and monotone $\phi'$. Integration by parts on pieces with $|\phi'| \ge h$ costs $\le \frac{3\sup|V| + \int|V'|}{2\pi h} < 4A_0/h$; splitting at $|\xi| = T/(2M)$ ($T = |k|L^8$) and excising $|\phi'| < \sqrt{T}$ of length $\le 4M/(c\sqrt{T})$ yields $(8 + 4M/c)A_0/\sqrt{T}$; summing $\sum_{k\ne 0}|\widehat{p_L}(k)| \le CL^2$ over $\sqrt{T} \ge L^4$ gives $C_j L^{-2}$. Crucially, $\inf_{J'}|F'|$, $\sup_J|F'|$, $\sup_J|F''|$, $M$, $c$, $A_0$, and prior density bounds $(P_{j-1}, P'_{j-1})$ are all finite and fixed **before** choosing $L = 3^{d_j}$.
     - **High-frequency estimate ($C_j L^{10}/|\xi|$):** Propagating $P_j = P_{j-1} C L$ and $P'_j = P'_{j-1} C L + P_{j-1} C L^{10} \sup_J|F'|$ correctly accounts for $p_L'(L^8 F)\cdot L^8 F' \sim C L^2 \cdot L^8 = C L^{10}$.
     - **Uniform exponent $1/16$:** Splitting at $|\xi| = L^{16}$ gives $C_j L^{-2}\cdot L = C_j/L$ for $|\xi| \le L^{16}$ (including $|\xi| < 1$ and $\xi = 0$) and $C_j L^{10} |\xi|^{-15/16} \le C_j/L^5 \le C_j/L$ for $|\xi| > L^{16}$. Choosing $L = 3^{d_j} \ge 2^{j+2} C_j$ establishes (8) with fixed exponent $1/16$ at every stage.
     - **Limit law & late-entry onsets:** Certificate $1$ (identity) keeps $\int_J w_j\,dt \in [3/4, 5/4]$, makes real-frequency Fourier transforms Cauchy with tail $2^{-j-2}$, ensures uniqueness and computability of $\int g\,d\lambda$ via periodic extension on period $|J| + 1$ and Fejér approximation, and forces atomlessness via $\frac{1}{2T}\int_{-T}^T \widehat\lambda(\xi) e(\xi t)\,d\xi = O(T^{-1/16}) \to 0$. Any certificate $i$ (however late) integrates $\chi w_{i-1}$ by parts to get $B_i/|\xi|$ with computable $B_i$, then adds (8) from $j = i$ onward and divides by $\lambda_0(J) \ge 3/4 > 1/2$ to obtain (3) on the **limit** law $\lambda$ with fixed exponent $1/16$ and computable prefactor $2(B_i + 1)$.
     - **Closed support & affine transfer:** Portmanteau transfers (9) from all $w_m$ ($m \ge j$) to $\lambda$ simultaneously for all stages; the self-contained proof of two-way rational affine invariance of base-$3$ normality is complete and exact. **Verified; no degeneracy.**

---

### 2.3 Arbitrary-Order Multidimensional Box Law & Effective Arrays (`README.md` §§2, 5, 6, lines 81–175, 255–315)

1. **Vector Fourier hypothesis (3) & measures covered (§2 lines 81–95; §5 lines 257–264):**
   - Verified that a global vector envelope implies (3) via $\|\xi\|_\infty = t\|h+v\|_\infty \ge t/2$ (adjusting $A \mapsto 2A$ in $\exp(-A\sqrt{\log t})$).
   - Verified that §5's self-contained curved-Cantor decay proof yields $|\widehat{H_*\mu}(\xi)| \le 2(C + 108B)|\xi|^{-1/36}$ cleanly (Parseval $\le 65 L 2^{-m}$, unit-bin supremum $\le 2\int$, Taylor error $2\pi \cdot 27 B/(2L) < 108B/L$, level-$m$ hull count $2 + \lceil 1/c \rceil$, Cauchy–Schwarz and $(9/10)^{12} < 1/3$).
   - Verified **transfer to original `GF-676` §8 laws**: because `Selection.md` §8 enumerates rational $(\epsilon, \eta)$ rows, taking a smaller $\eta$ in `Selection.md` produces a rational $r_{\rm old} > r$ with the exact same grid degree $K$ already protected by `Selection.md` §8, while the upper test uses only $\pm e_1$ (degree $1 \le K$). Thus the **exact same `GF-676` laws** satisfy the arbitrary-order box law metrically without altering them.

2. **Lower bound, oriented vector near-pair lemma, and upper bound (§2, lines 96–175):**
   - *Lower bound:* Grid volume cost $\le 2D/g$, initial discard $s = \lfloor \delta N \rfloor$ loses $\le \delta$, Fejér smoothing uses $\int_{|t|\ge u} K_M \le \sup_{|t|\ge u} K_M \le 1/(4Mu^2)$ so $D/(4Mu^2) < \gamma/2$, lowest-digit divisibility prevents zero rows for $b \ge b_0 > K+1$, highest-digit decomposition $\xi = b^j(h_j + v)$ satisfies $\|v\|_\infty \le K/(b_0 - 1) \le \kappa$ and (4). Both regimes ($b > r^N$ single block; $b_0 \le b \le r^N$ small blocks of length $l = \lceil B\log(bN)\rceil$ with $u/\sqrt{s\log b} \le \sqrt{2/\delta}(\sqrt{\log r} + 1/\sqrt{\log 2})$) and small-base square tests $Z_j$ ($\theta = d/(8(2K+1)^D)$) are summable; nested prefixes yield $J_{\rm PE} > \lfloor r^N \rfloor$ eventually.
   - *Oriented vector near-pair lemma (lines 140–150):* For $b \ge c \ge H \ge 4K+2$, choosing a coordinate $d$ where $\xi_d + \eta_d \ne 0$ (or any active coordinate if $\xi + \eta = 0$) forces both rows active in coordinate $d$ by single-row divisibility $|\xi_d| \ge H^s$. Using coordinate-top indices $i, j \ge s$ and magnitudes $u, v \in [1, K]$, the tails plus $H^{s-1} \le (b^i + c^j)/(2c)$ are bounded by $\theta_c(b^i + c^j)$ with $\theta_c = 2K/(c-1) < 1/2$, forcing opposite signs, $\max/\min \le 1 + 4\theta_c$, and via Bernoulli $j|z - c| \le 4c\theta_c = 8Kc/(c-1) \le 16K$ ($z = (ub^i/v)^{1/j}$ independent of $d$). This gives at most $1 + 32K$ integers $c \le b$ per $(b, i, j, u, v)$, and total ordered near pairs $\le Q m N^2$ with $Q = 2(1 + 32K)K^2$ (counting diagonals and both orientations). The reverse-orientation counterexample $b = 10^j + \sum_{l=1}^{j-1} d_l 10^l$ produces $3^{j-1}$ distinct exact larger partners of $10$, confirming the orientation is strictly necessary.
   - *Upper bound (lines 151–175):* Restricting to coordinate $1$ means far pairs have frequencies along $\pm e_1$ (requiring only $h = \pm e_1, v = 0$ in (3), never needing far vector sums to stay inside cones). Auxiliary binomial tail $\mu \ge a^{-n}$, passage bound $W_b < (2a)^{-n} \le \mu/2$, retained set size $m \ge R^N / 2$, unnormalized measure bound $\int W_b\,d\nu \le \mu + E$, and near-pair cost $2\mu + E$ give (5) and summability via $\log H^{s-1} \ge \frac{1}{4}\delta_+(\log R)N^2$.

3. **Computable budgets, uniformity requirements, selection & obstructions (§5 lines 265–306; §6 lines 313–315):**
   - *Array uniformity & repair:* Any uniformly total computable array of candidate lists is repaired slot-by-slot to genuine injections (preserving genuine injections; primitive recursive on primitive recursive input via bounded search through $j+1$, explicitly noting no polynomial-time claim in $\log j$).
   - *Polynomial effective tail (10):* Verified every term of $T_L$ against (4)–(5) with $m \ge R^N/2$: factors $16Q$, $8QA_0$, and $8A_0$ (twice `Selection.md`'s $8Q, 4AQ$ because of $1/m \le 2 R^{-N}$, and $\sum_{N \ge L} 4A_0 2^{-N} = 8A_0 2^{-L}$) are exact.
   - *Universal-envelope uniformity:* Correctly identifies that a metric envelope alone gives no computable thresholds; sufficient uniform inputs are effective cone radii and $A$-thresholds uniform across the searched bases, plus computable local measures, covers, and test moduli.
   - *Potential & onset:* $\int \Phi\,d\lambda \le \frac{1}{4} + \frac{1}{4}\cdot 2 = \frac{3}{4}$, tail $\le 3\cdot 2^{-I_0-2} + \frac{1}{4J_0}$; nested selection yields $\Phi(x^*) \le 2$, excluding algebraic points, enforcing (9), and forcing every unweighted test $< 1$ where $\chi(x^*) > 1/2$ (since $\ge 1$ would force $F_{il}(x^*) > 2^{i+4} > 2^{i+3}$). For $N \ge L(i,1)^2$, $\lfloor r^N \rfloor + 1 > r^N$ (zero lower rounding loss) and $\lceil R^N \rceil < 2R^N$ with $(\log 2)/L(i,1)^2 < \eta/8 < \eta/2$, giving strict error $< \eta$.
   - *Defeating permutation & non-uniformity:* Self-contained van der Corput / Weyl equidistribution proof for $(\{bx\}, \dots, \{b^{N-1}x\})$ yields a computable permutation putting a base with $D_N^\star \ge \frac{N-1}{N} - \frac{1}{8} > \frac{1}{2}$ within the first $2N$ slots for every $N \ge 5$ (all four rates $0$), which cannot be primitive recursive for a witness selected against the primitive-recursive array.
   - *Separations (§2 line 94; §6 line 313):* Scalar input decay alone is insufficient ($x = \sqrt{1+Y}$ has decay $1/36$ while $x^2$ omits ternary $1$); uniform measure on $[0, 1/2)^2$ has every nonzero integer projection density $\le 2$ (discrepancy $\le 1/2$) versus anchored box excess $3/4$; and growing dimension $2N$ for $0 < x < 1/4$ forces $2^i x^{2N} < 2^{-N}$ for all $i < N$, giving star discrepancy $\ge 1 - 2^{-N} > 1/2$. **All verified; airtight.**

---

### 2.4 Priority Comparison & Frozen Baseline Compliance (`README.md` §6, lines 307–316)

- **Manai 2026 (`2609.24665v1`, Thms 1.1–1.4, §4.1)** and **Temur (`10.5281/zenodo.23031283`, Thm 1, §§2–4):** Accurately credited for curved inverse / bad output and computable absolutely normal input with nonnormal reciprocal, and accurately separated from simultaneous failure of prescribed joint tests while all individual nonzero powers retain the full rate law.
- **Banaji–Yu 2026 (`2503.07508v3` / `10.1007/s42543-026-00134-5`, Thm 1.1, Ex. 1.3; `2606.09743v2`, Thm 1.3):** Accurately credited for curved image decay and analytic vector nondegeneracy, and accurately separated from preserving finite-neighborhood decay under infinitely many prescribed density changes.
- **Becher–Slaman, Becher–Bugeaud–Slaman, Álvarez–Becher–Carton:** Accurately separated (base spectra vs. power exponents; unrestricted digitwise-sum streams vs. ordinary powers; shufflers; algebraic independence).
- **Published *Field with Corollary C* v1 (`2612.logarithm-subsums-normality-irrationality-exponent`), `LS-82`, and `LS-85`:** Accurately distinguished; explicitly notes that `LS-82` and `LS-85` remain frozen, and no exponential law, irrationality exponent, or $\log 2$ digit law is inferred for them. Confirmed via `git show --stat 8ff502aa1a35955bb13d3ee480a81641af02c026` that only the 4 files in `notes/phase95/Hidden/Extensions/` were touched.
- Explicitly qualifies the section as an informed comparison of repository source notes without a fresh external search or exhaustive priority claim, and states that cross-model review is not independent human peer review.

---

## 3. Independent Replay & Code Audit of `notes/phase95/Hidden/Extensions/verify.py`

### 3.1 File Integrity & Static AST Audit
- `notes/phase95/Hidden/Extensions/README.md`: `49,003` B, `0` CR bytes, SHA-256 `68a1e324c608cf550a0a6e39697f02d94d16f1d6f24dd5adfee1f4ddd6f4df8d`
- `notes/phase95/Hidden/Extensions/verify.py`: `10,380` B, `0` CR bytes, SHA-256 `9385a24755b39b25018cb4e1c04d5fa174fa927c23efe1b494cd77694e03134b`
- `notes/phase95/Hidden/Extensions/expected.txt`: `588` B, `0` CR bytes, SHA-256 `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83`
- `notes/phase95/Hidden/Extensions/.gitattributes`: `19` B, `0` CR bytes, SHA-256 `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c`
- **AST audit of `verify.py`:** `0` `assert` statements (all checks use `check(...)` raising `ValueError`, active under `-O`), `0` `float`/`complex` constants, `0` `float()`/`complex()` calls, `0` true-division (`/`) operators. Standard-library imports only: `fractions.Fraction`, `itertools.combinations`, `itertools.product`, `math.prod`, `pathlib.Path`, `sys`.

### 3.2 Isolated Scratch Replays & Corruption Controls
Replayed in fresh isolated scratch directories outside the repository (Python `3.13.13`) containing only copies of `verify.py` and `expected.txt`:

| Test | Command / Mutation | Exit | `stdout` bytes | `stderr` | SHA-256 / Outcome |
| --- | --- | ---: | ---: | --- | --- |
| Reference | `notes/phase95/Hidden/Extensions/expected.txt` | — | 588 | — | `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83` |
| Isolated replay 1 | `python -I -B verify.py --check expected.txt` | `0` | 588 | empty (`0` B) | `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83` (byte-identical) |
| Isolated replay 2 | `python -I -B -O verify.py --check expected.txt` | `0` | 588 | empty (`0` B) | `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83` (byte-identical) |
| Bare replay 1 & 2 | `python -I -B verify.py` & `python -I -B -O verify.py` | `0` | 588 | empty (`0` B) | Byte-identical to `expected.txt` |
| Corrupt 1 (LF -> `!`) | Replace final LF of `expected.txt` with `!` (`-I -B` & `-I -B -O`) | `1` | 0 | `transcript mismatch` | Rejected in both modes |
| Corrupt 2 (self) | `python -I -B verify.py --check verify.py` | `1` | 0 | `transcript mismatch` | Rejected |
| Corrupt 3 (CLI) | `python -I -B verify.py --bad` | `1` | 0 | `usage: verify.py [--check expected.txt]` | Rejected |
| Mutation 1 | Change `d >= 22` -> `d >= 21` (`-I -B -O`) | `1` | 0 | `ValueError: four zeros` | Rejected |
| Mutation 2 | Change `16 * k` -> `0 * k` in `oriented()` (`-I -B -O`) | `1` | 0 | `ValueError: width` | Rejected |
| Mutation 3 | Change `h ** (s - 1) - 1` -> `h ** (s - 1)` (`-I -B -O`) | `1` | 0 | `ValueError: near miss` | Rejected |
| Mutation 4 | Change `t <= s` -> `t < s` in `eligible()` (`-I -B -O`) | `1` | 0 | `ValueError: membership versus incidence` | Rejected |
| Mutation 5 | Flip `3 ** 9 > 33 * 11 ** 2` -> `<` (`-I -B -O`) | `1` | 0 | `ValueError: reverse degree trap` | Rejected |
| Mutation 6 | Change `floor = volume * F(1, 2)` -> `F(1, 3)` (`-I -B -O`) | `1` | 0 | `ValueError: star discrepancy` | Rejected |
| Mutation 7 | Flip `F(3, 4) > F(1, 2)` -> `<` (`-I -B -O`) | `1` | 0 | `ValueError: box tolerance` | Rejected |

### 3.3 Independent Mathematical Cross-Check
An independent Python script (separate exact `Fraction` / integer implementation) independently reproduced every numerical value in `expected.txt`:
- Omitted-box widths, volumes, and star floors for $k = 1, 2, 3, 4$: exact match (`1/72`, `1/1458`, `1/41472`, `1/1518750`).
- Zero-block threshold $d = 22$ (`149/1782 > 1/12`, while $d = 21$ gives `47/567 < 1/12`) and triple star floor `1/573308928`: exact match.
- Eligible counts: `triples` $7^4 = 2401$ of $4096$; `overlap` $1129$ of $2048$: exact match.
- Exhaustive 2D vector scan on `[6, 7, 8, 9, 11, 16, 10^9, 10^12]` ($K = 1, s = 3, N = 5, H = 6, L = 36$): `scans=230400`, `exact=656`, `interior=8`, `mixed=524`, `ordered near pairs=14` (8 diagonals + 3 off-diagonal pairs `(11, 6)`, `(16, 8)`, `(10^12, 10^9)` counted both ways), `center groups=19`; boundary control `10` at `(11, 10)` and interior control `1` at `(17, 12)`: exact match.

---

## 4. Findings Ledger

- **Blockers:** `0`
- **Majors:** `0`
- **Minors:** `3`

| ID | Severity | Location | Finding | Recommended Resolution (Optional) |
| --- | --- | --- | --- | --- |
| C2-m1 | Minor | `notes/phase95/Hidden/Extensions/README.md` (lines 182, 198) | The counterexample at line 182 (`{2e+1, 2e+2}` enumerated when machine $e$ halts) establishes that a c.e. locally finite antichain can fail membership/eligibility decidability. The separation between Item 2 (computable local finiteness, unweighted/unit-sign) and Item 3 (decidable, weighted) is even sharper: a *decidable* locally finite antichain such as $\{2e+1, 2\langle e, s\rangle + 2\}$ (for halting time $s$) still has uncomputable complete incidence lists (obstructing Item 2's $\min|n| \le B$ listing) while remaining eligible for Item 3. | Optionally add one sentence noting that even a decidable locally finite antichain can lack effective incidence completion, clarifying why Item 2 requires incidence completion rather than mere decidability. |
| C2-m2 | Minor | `notes/phase95/Hidden/Extensions/README.md` (lines 129, 275–281, 291) | Two harmless expository compressions: (a) line 129 writes "The unsplit first terms across the entire prefix cost at most $r^N e^{-\rho(N-s)}$" per grid set $G$ (summing over the $J_0$ grid sets multiplies by the constant $J_0$, as written explicitly in §5); (b) lines 275–281 and 291 bundle the small-base interpolation threshold $j_0$ ($2(2j+1)/j^2 < d/4$), binomial-tail threshold, and $N \ge 2/\delta$ from §2 under "above all thresholds" for $L(i, l)$. Also, for §1's branch $f(t) = t + \dots + t^r$ on $[0, 1]$, noting that $y = 0 \mapsto t = 0$ is avoided on closed hulls for all transcendental $y > 0$ makes the negative-power domain check explicit. | Optional minor clarifications in prose; no mathematical correction required. |
| C2-m3 | Minor | `notes/phase95/Hidden/Extensions/verify.py` (lines 106–111) | In `derivative_controls()`, the 16 signed Laurent ratio-gap tests verify `second >= (q - 1) * abs(first)` without an explicit `check(first != 0, ...)` guard (independently verified to hold on all 16 cases). | Optionally add `check(first != 0, "vanishing first derivative")` if `verify.py` is ever revised. |

---

## 5. Verdict

**ACCEPT WITH MINOR NOTES** (`0` Blocker, `0` Major, `3` Minor). All theorems, effective constructions, obstructions, priority comparisons, and finite controls in Phase 95 Package C2 at base commit `8ff502aa1a35955bb13d3ee480a81641af02c026` are mathematically sound and independently replayed.
