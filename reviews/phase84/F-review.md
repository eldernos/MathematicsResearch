# Phase 84 · F · Independent Adversarial Review of Package F (Prime-Pool Revisit Bound)

*Wave 2 independent adversarial review, written by Antigravity Neon (High) as an AI reviewer. Reviewed base commit `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` (tree `a3dde845a66f7aa6c224757d60237b427c074927`; Package F source commit `3a182510`), both verified before any edit. **Cross-model review is not independent human peer review.** Finite checks establish their stated finite facts only. Zero benchmark statuses change.*

[Phase 84 dispatch §F](../../docs/phase84-dispatch.md#f--prime-pool-revisit-bound) · [Package F note](../../notes/phase84/Primes/README.md) · [Package F checker](../../notes/phase84/Primes/check_revisits.py) · [Inputs](../../notes/phase84/Primes/inputs.json) · [Expected output](../../notes/phase84/Primes/expected_output.txt) · [GF-612 §6](../../notes/phase83/Primes/README.md#6-first-missing-lemma) · [BA-332](../../docs/barriers.md#ba-332)

---

## 0. Overall Verdict and Per-Claim Ledger

**Overall verdict: `ACCEPT WITH MINOR REVISIONS`.**  
**Disposition: `PAUSE` confirmed** under the Phase 84 dispatch §F hard one-phase stop rule.

Every mathematical proof in Sections 1 and 2 of [`notes/phase84/Primes/README.md`](../../notes/phase84/Primes/README.md) — the full-permanent far-swap reduction $\exp(-L_q(A)/11)$ with threshold $b = 44 \log k$, the $(2\kappa - 1)$-window loss floor $\sum_{A \in I} L_q(A) \ge R(q)$, the CRT multi-shift mask factorization, the uniform random-dilation exceptional-set bound, and the abstract CRT short-orbit vs. full-period rarity barrier — reconstructs cleanly with **zero mathematical gaps**. Independent Hail replay of [`check_revisits.py`](../../notes/phase84/Primes/check_revisits.py) passes byte-identically under both `python3 -I -B` and `python3 -I -B -O` (`0ed3d7338f6811eedb003e3076ed5b3179b6409d56cfae257ef2e9d99dfad2b7`).

Two concrete, localized minor repairs are required in Section 3 and the checker before registration/closeout:
1. **Wrong barrier identifier (`BA-333` → `BA-332`):** [`notes/phase84/Primes/README.md`](../../notes/phase84/Primes/README.md) (line 63), [`check_revisits.py`](../../notes/phase84/Primes/check_revisits.py) (line 183), and [`expected_output.txt`](../../notes/phase84/Primes/expected_output.txt) (lines 2, 4) cite **`BA-333`**. In [`docs/barriers.md`](../../docs/barriers.md#ba-332), the Phase 83 F2 prime-pool simultaneous odd-CRT obstruction is **`BA-332`**, whereas **`BA-333`** is the unrelated Phase 83 F3/F4 barrier (quartic Gap-Lemma refutation, Farey proxy-denominator obstruction, 3-adic Hensel indistinguishability for $\pi/(2e)$, and qualitative $\pi/e$ transcendence). *(Coordinator note: [`notes/phase84/Results.md`](../../notes/phase84/Results.md) line 55 also inherited `BA-333` from Package F and should be corrected to `BA-332` in Wave 3.)*
2. **Silent IEEE-754 float division in `check_moments` (`check_revisits.py` line 240):** `require(loss >= min(1, mu) / 11, ...)` evaluates `min(1, mu)` to Python `int` `1` on **8 of 15 shifts** (`a ∈ {0, 1, 2, 3, 4, 5, 7, 14}`) where `mu >= 1`, turning `/ 11` into IEEE-754 floating-point division (`float`) and contradicting [`README.md`](../../notes/phase84/Primes/README.md) line 65 (*"All computations use integers or exact rational arithmetic."*).

| # | Claim | Evidence label | Verdict | Earliest failed step | Required repair |
| --- | --- | --- | --- | --- | --- |
| 1 | Full-permanent far-swap reduction $\exp(-L_q(A)/11)$, $b = 44 \log k$, all-cut partial-pool applicability, $O_h(k^{-3})$ implication, and $\sum_{A \in I} L_q(A) \ge R(q)$ (§1) | Paper proof | **`ACCEPT`** | None | None *(non-blocking note: clarify that $1 \le h \le 8$ discharges `GF-612` Level I $(\mathrm{SAD}_8)$, while full base-$2$ normality via Level III $(\mathrm{SAD}_{\mathrm{all}})$ needs all fixed $h \ge 1$)* |
| 2 | Multi-shift CRT row-mask factorization, single-shift tail $2^{1 + 2b}(4/5)^R$, and uniform random-dilation bound $\min\{1, 8 k^3 (k m_k)\, 2^{1 + 2b}(4/5)^{\max(0, R - B)}\}$ (§2) | Paper proof | **`ACCEPT`** | None | None |
| 3 | Abstract CRT short-orbit vs. full-period rarity barrier (§2) | Paper proof, abstract CRT model | **`ACCEPT`** | None | None |
| 4 | Finite checks, barrier citation, and exact-arithmetic claim (§3, `check_revisits.py`, `expected_output.txt`) | Finite certificate | **`ACCEPT WITH MINOR REVISIONS`** | Citation error at `README.md:63`, `check_revisits.py:183`, `expected_output.txt:2,4` (`BA-333` vs. `BA-332`); float division at `check_revisits.py:240` (`min(1, mu) / 11`) | (1) Replace `BA-333` with `BA-332` in `README.md`, `check_revisits.py`, and `expected_output.txt`; (2) replace `min(1, mu) / 11` on `check_revisits.py:240` with `min(Fraction(1), mu) / 11` (or `11 * loss >= min(1, mu)`); (3) re-run Hail replay to refresh `expected_output.txt` and receipt hash |
| 5 | Scope boundaries, open-problem status, and **PAUSE** disposition under the one-phase stop rule | Scope / governance | **`ACCEPT`** | None | None |

---

## 1. Reconstruction of Section 1 · Full-Permanent Far-Swap Reduction

### 1.1 Definitions and alignment with Phase 83 (`GF-612`)

Let $\kappa = k - 1 \ge 3$. The half-prefix pools $\mathcal{P}_{\kappa, v} = \mathcal{P}_\kappa(2) \cap [v y_\kappa, (v + 1) y_\kappa)$ with $y_\kappa = 2^{\lceil \kappa/2 \rceil}$ and $v \in [2^{\lfloor \kappa/2 \rfloor - 1}, 2^{\lfloor \kappa/2 \rfloor}) \cap \mathbb{Z}$ match `GF-612` identically, as do $m_v = |\mathcal{P}_{\kappa, v}|$, $s_v = \lfloor m_v / 2 \rfloor$, $E_v = \kappa \sum_{w > v} m_w$, and $g_\kappa(p) = 2^{2\kappa - 1}(2^\kappa - 1)/p$.

In `GF-612` Proposition 1.2(1) eq. (1.7), partitioning $\mathfrak{S}(\mathcal{P}_{\kappa, v})$ into free right-action orbits of $G_{s_v} \cong (\mathbb{Z}/2\mathbb{Z})^{s_v}$ generated by the $s_v$ disjoint adjacent transpositions $\tau_\ell = (m_v - 2\ell + 1 \;\; m_v - 2\ell + 2)$ ($1 \le \ell \le s_v$) gives, upon reindexing $j := \ell - 1 \in \{0, \dots, s_v - 1\}$ (from the last pair inward) and using $x_p(\xi) \equiv \xi 2^{2\kappa - 1}/p \pmod 1$:
$$
\bigl|\Psi_{\kappa, v}(\xi)\bigr|
\;\le\; \mathbb{E}_{\sigma}\!\left[\prod_{j = 0}^{s_v - 1} \Bigl|\cos\Bigl(\pi \xi 2^{2\kappa j}\bigl(g_\kappa(\sigma(m_v - 2j - 1)) - g_\kappa(\sigma(m_v - 2j))\bigr)\Bigr)\Bigr|\right].
$$
Let $I_j(\sigma) := \mathbf{1}\{\|\xi 2^{2\kappa j}(g_\kappa(\sigma(m_v - 2j - 1)) - g_\kappa(\sigma(m_v - 2j)))\| \ge 1/4\}$ and $X_v(\sigma) := \sum_{j = 0}^{s_v - 1} I_j(\sigma)$. Because the unordered pair occupying slots $(m_v - 2j - 1, m_v - 2j)$ is uniform on the $\binom{m_v}{2}$ unordered pairs $\{p, r\} \subset \mathcal{P}_{\kappa, v}$ and $\| \cdot \|$ is even, linearity of expectation yields $\mathbb{E}[X_v] = \mu_v(\xi)$ identically (with $\mu_v = 0$ for $m_v < 2$). **Verified.**

### 1.2 Second-moment constant `6` and contraction constant `1/11`

Expanding $\mathbb{E}[X_v^2] = \sum_{j = 0}^{s_v - 1} \mathbb{E}[I_j] + \sum_{j \ne j'} \mathbb{E}[I_j I_{j'}]$:
- If $m_v < 4$, then $s_v \le 1$, the off-diagonal sum is empty, and $\mathbb{E}[X_v^2] = \mu_v \le \mu_v + 6\mu_v^2$.
- If $m_v \ge 4$ and $j \ne j'$, the four primes assigned to rows $j$ and $j'$ form a uniform ordered 4-tuple of distinct elements of $\mathcal{P}_{\kappa, v}$, which equals the law of two independently sampled uniform ordered distinct pairs $(P_1, P_2)$ and $(Q_1, Q_2)$ conditioned on disjointness $D := \{\{P_1, P_2\} \cap \{Q_1, Q_2\} = \emptyset\}$. The exact disjointness probability is
  $$
  \mathbb{P}(D) = \frac{m_v(m_v - 1)(m_v - 2)(m_v - 3)}{(m_v(m_v - 1))^2} = \frac{(m_v - 2)(m_v - 3)}{m_v(m_v - 1)}.
  $$
  For $m_v \ge 4$, $1/\mathbb{P}(D) = \left(1 + \frac{2}{m_v - 2}\right)\left(1 + \frac{2}{m_v - 3}\right)$ is strictly decreasing in $m_v$ and attains its sharp maximum $\frac{4 \cdot 3}{2 \cdot 1} = 6$ at $m_v = 4$. Thus
  $$
  \mathbb{E}[I_j I_{j'}] = \mathbb{P}(A_j \cap A_{j'} \mid D) \le \frac{\mathbb{P}(A_j)\mathbb{P}(A_{j'})}{\mathbb{P}(D)} \le 6\,\mathbb{E}[I_j]\mathbb{E}[I_{j'}],
  $$
  and summing over $j \ne j'$ gives $\mathbb{E}[X_v^2] \le \mu_v + 6 \sum_{j \ne j'} \mathbb{E}[I_j]\mathbb{E}[I_{j'}] \le \mu_v + 6\mu_v^2$. (The cross-term factor $6$ is attained sharply at $m_v = 4$ when row $0$ is far only on $\{p_1, p_2\}$ and row $1$ is far only on $\{p_3, p_4\}$.) **Verified.**

For the contraction constant `1/11`:
1. Every far swap satisfies $\|\cdot\| \in [1/4, 1/2]$, contributing $|\cos(\pi \|\cdot\|)| \le \cos(\pi/4) = 1/\sqrt{2} < 4/5$ (since $25 < 32$), while every near swap contributes $\le 1$. Hence $|\Psi_{\kappa, v}(\xi)| \le \mathbb{E}[(4/5)^{X_v}]$.
2. By Bernoulli's inequality for integer $x \ge 0$, $(5/4)^x = (1 + 1/4)^x \ge 1 + x/4 = (4 + x)/4$, so $(4/5)^x \le 4/(4 + x)$ and $1 - (4/5)^x \ge x/(4 + x)$.
3. For $\mu_v > 0$, Cauchy–Schwarz on $\sqrt{X_v / (4 + X_v)}$ and $\sqrt{X_v(4 + X_v)}$ (both real and nonnegative since $X_v \ge 0$) gives
   $$
   \mu_v^2 \le \mathbb{E}\!\left[\frac{X_v}{4 + X_v}\right]\bigl(4\mu_v + \mathbb{E}[X_v^2]\bigr)
   \implies 1 - |\Psi_{\kappa, v}(\xi)| \ge \frac{\mu_v^2}{4\mu_v + \mathbb{E}[X_v^2]} \ge \frac{\mu_v^2}{5\mu_v + 6\mu_v^2} = \frac{\mu_v}{5 + 6\mu_v}.
   $$
4. For $0 < \mu_v \le 1$, $5 + 6\mu_v \le 11$ gives $\frac{\mu_v}{5 + 6\mu_v} \ge \frac{\mu_v}{11} = \frac{\min(1, \mu_v)}{11}$; for $\mu_v > 1$, strict monotonicity of $t \mapsto \frac{t}{5 + 6t}$ gives $\frac{\mu_v}{5 + 6\mu_v} > \frac{1}{11} = \frac{\min(1, \mu_v)}{11}$; and for $\mu_v = 0$ the bound $1 - |\Psi_{\kappa, v}(\xi)| \ge 0$ holds trivially.
5. Applying $1 - u \le e^{-u}$ across all pools $v \in \mathcal{U}_\kappa^{1/2}(2)$ gives $\prod_v |\Psi_{\kappa, v}(q 2^{A + E_v})| \le \exp(-L_q(A)/11)$. **Verified.**

### 1.3 Threshold `b = 44 log k`, implication to `O_h(k^{-3})`, partial cuts, and window escape

With $b = 44 \log k$ (natural logarithm), every shift $A$ with $L_q(A) > b$ satisfies $\exp(-L_q(A)/11) < \exp(-4 \log k) = k^{-4}$, while shifts with $L_q(A) \le b$ contribute at most $1$. Therefore, for every $q \ge 1$ and $\ell \ge 1$,
$$
\mathcal{A}_\kappa(q; \ell)
\le \frac{\#\{0 \le A < \ell : L_q(A) \le b\}}{\ell} + k^{-4}.
$$
Hence a uniform bound $\#\{0 \le A < \ell : L_q(A) \le 44 \log k\} = O_h(\ell / k^3)$ across $q = h(2^d - 1)$, $1 \le h \le 8$, $1 \le d < k^3$, and $\lfloor 2^k / k^5 \rfloor \le \ell \le k m_k$ immediately implies $\mathcal{A}_{k - 1}(h(2^d - 1); \ell) = O_h(k^{-3})$, discharging `GF-612` Theorem 3.3(2) Level I $(\mathrm{SAD}_8)$ (giving $\mathbb{P}_{1/2}$-a.s. $D^+(U_2; 2) \le \sqrt{2}/3 < 1/2$ and $\underline{f}(U_2; 0), \underline{f}(U_2; 1) > 1/35$; extending the same count to every fixed $h \ge 1$ would discharge Level III $(\mathrm{SAD}_{\mathrm{all}})$ and $\mathbb{P}_{1/2}$-a.s. base-$2$ normality).

Handling of partial active pools and mid-slot cuts is exact: in `GF-612` Proposition 2.1 (2.4)–(2.5), whenever $t$ and $t + d$ both lie in class $k$ (including inside a partial active pool or mid-slot cut), every pool $(k - 1, v)$ strictly precedes $(k, u(t))$ with exact global exponent $t - T_{\mathrm{end}(k - 1, v)} = A_t + E_v$, while $|\mathcal{K}_{t, d}^{\mathrm{act}}(h)| \le 1$; short active classes $L_{K, N, d} < \lfloor 2^K/K^5 \rfloor$ and class-straddling lags are already absorbed into $\mathcal{E}_{\mathrm{cut}}(N) = O((\log N)^{-5})$ in `GF-612` (3.5).

Finally, for each coprime nonsingleton pool $v \in \mathcal{V}_\kappa(q)$ ($m_v \ge 2 \implies s_v \ge 1$) and every $(2\kappa - 1)$-shift window $I = \{A_0, \dots, A_0 + 2\kappa - 2\}$, shifting the starting point to $A_0 + 2\kappa j$ in `GF-612` Theorem 2.2(1) eq. (2.10) forces every pair $\{p, r\} \subset \mathcal{P}_{\kappa, v}$ in every row $0 \le j < s_v$ to be far at least once on $I$. Averaging over pairs and summing over $j$ gives $\sum_{A \in I} \mu_v(q 2^{A + E_v}) \ge s_v \ge 1$. Checking the per-pool cap of $1$: for any $a_1, \dots, a_M \ge 0$, $\sum_i \min(1, a_i) \ge \min(1, \sum_i a_i)$ (if some $a_{i_0} \ge 1$ the LHS is $\ge 1$; if all $a_i < 1$ the LHS equals $\sum_i a_i$). Thus $\sum_{A \in I} \min(1, \mu_v(q 2^{A + E_v})) \ge \min(1, s_v) = 1$, and summing over $v \in \mathcal{V}_\kappa(q)$ proves $\sum_{A \in I} L_q(A) \ge R(q)$. **Verified.**

---

## 2. Reconstruction of Section 2 · CRT Mask Bounds and Abstract Short-Orbit Barrier

### 2.1 Reduced row denominators, CRT factorization, and random-dilation bound

Fix slot assignments in all pools of class $\kappa \ge 3$. In row $(v, j)$ with distinct assigned primes $p, r \in \mathcal{P}_{\kappa, v} \subset [2^{\kappa - 1}, 2^\kappa)$, the unreduced phase factor is
$$
2^{E_v + 2\kappa j}(g_\kappa(p) - g_\kappa(r)) = \frac{2^{E_v + 2\kappa j + 2\kappa - 1}(2^\kappa - 1)(r - p)}{p r}.
$$
Since $\kappa \ge 3$, both $p$ and $r$ are odd primes $\ge 5$, neither divides $r - p$ or a power of $2$, and at most one equals $2^\kappa - 1$ (the only prime in $[2^{\kappa - 1}, 2^\kappa)$ that can divide $2^\kappa - 1$). Thus the reduced denominator $n$ is odd, divides $pr$, and satisfies $n \ge 5$ (attained sharply at $\kappa = 3$, $\{5, 7\}$, where $7 = 2^3 - 1$ cancels). Because rows use pairwise disjoint primes across all pools, their reduced denominators $n$ are pairwise coprime and $\prod n \mid D_\kappa$. Hence $q \sim \mathrm{Unif}(\mathbb{Z}/D_\kappa\mathbb{Z})$ induces independent uniform reduced residues $x = q c \bmod n$ on $\prod \mathbb{Z}/n\mathbb{Z}$ with uniform fiber multiplicity $D_\kappa / \prod n$.

For odd $n \ge 5$, $n/4 \notin \mathbb{Z}$, so $\|y/n\| < 1/4 \iff \min(y, n - y) \le \lfloor n/4 \rfloor$, giving exact single-shift near count $1 + 2\lfloor n/4 \rfloor$. Checking $n = 4t + 1$ ($t \ge 1$) yields $\frac{2t + 1}{4t + 1} \le \frac{3}{5}$ (sharp at $n = 5$), and $n = 4t + 3$ yields $\frac{2t + 1}{4t + 3} < \frac{1}{2} < \frac{3}{5}$. For any finite shift set $J$, row masks $M_{v, j} \subseteq J$ factor by CRT across rows; taking the union over $j$ within each pool records shifts with $X_v \ge 1$, and summing set-bit counts across pools gives the total count $F(q, \boldsymbol{\sigma})$ of failing pool-shift pairs.

For $b > 0$, whenever $L_q(A) \le b$ for all $A \in J$, $\mathbb{P}_{\sigma_v}(X_v \ge 1) \le \min(1, \mu_v)$ gives $\mathbb{E}_{\boldsymbol{\sigma}}[F(q, \boldsymbol{\sigma})] \le |J|b$. By Markov's inequality on the nonnegative random variable $F(q, \boldsymbol{\sigma})$, $\mathbb{P}_{\boldsymbol{\sigma}}(F(q, \boldsymbol{\sigma}) > 2|J|b) \le \frac{|J|b}{2|J|b} = \frac{1}{2}$, so $\mathbb{P}_{\boldsymbol{\sigma}}(F(q, \boldsymbol{\sigma}) \le 2|J|b) \ge \frac{1}{2}$. By Fubini,
$$
\mathbb{P}_{q \bmod D_\kappa}\bigl(\forall A \in J,\; L_q(A) \le b\bigr)
\le 2\,\mathbb{E}_{\boldsymbol{\sigma}}\bigl[\mathbb{P}_{q \bmod D_\kappa}\bigl(F(q, \boldsymbol{\sigma}) \le 2|J|b\bigr)\bigr].
$$
At $J = \{A\}$ (with $Y = F(q, \boldsymbol{\sigma})$ counting failing nonsingleton pools among $R$ total), each nonsingleton pool has $s_v \ge 1$ and pass probability $p_v \le (3/5)^{s_v} \le 3/5$. Independence across pools gives $\mathbb{E}_q[2^{-Y}] = \prod_v \frac{1 + p_v}{2} \le (4/5)^R$, whence $\mathbb{P}_q(Y \le 2b) \le 2^{2b}(4/5)^R$, and averaging over $\boldsymbol{\sigma}$ gives $\mathbb{P}_{q \bmod D_\kappa}(L_q(A) \le b) \le 2^{1 + 2b}(4/5)^R$.

For the uniform random-dilation bound with seed $\lambda h(2^d - 1)$ ($\lambda \sim \mathrm{Unif}(\mathbb{Z}/D_\kappa\mathbb{Z})$, $1 \le h \le 8$, $1 \le d < k^3$, $0 \le A < k m_k$):
- Every prime $p \in \mathcal{P}_\kappa(2)$ satisfies $p > 2^{\kappa - 1}$ while $h(2^d - 1) \le 8(2^{k^3 - 1} - 1) < 2^{k^3 + 2} < 2^{k^3 + 3}$, so at most $t < \frac{k^3 + 3}{\kappa - 1}$ distinct primes in $\mathcal{P}_\kappa(2)$ divide $h(2^d - 1)$, discarding at most $B = \lceil (k^3 + 3)/(\kappa - 1) \rceil$ pools (leaving at least $\max(0, R - B)$ nonsingleton pools).
- On the retained pools, multiplication by $h(2^d - 1)$ is a bijection on the retained CRT torus; dropping discarded pools only reduces $L_q(A)$.
- Union bounding over all $8(k^3 - 1)(k m_k) \le 8 k^3 (k m_k)$ triples $(h, d, A)$ yields the exceptional fraction $\le \min\{1,\, 8 k^3 (k m_k)\, 2^{1 + 2b}(4/5)^{\max(0, R - B)}\}$, outside which $L_{\lambda h(2^d - 1)}(A) > 44 \log k$ and hence $\prod_v |\Psi_{\kappa, v}| < k^{-4}$ at every tested shift. (Note that at large $k$, $R \gg 2^{k/2}$ by `GF-607` Prop. 1.2(2) while $B = O(k^2)$ and $8 k^3 (k m_k) 2^{1 + 2b} = \exp(O(k))$, so this exceptional fraction decays super-exponentially as $\exp(-\Omega(2^{k/2}))$, yet leaves the prescribed multiplier $\lambda = 1$ open.) **Verified.**

### 2.2 Reconstruction of the abstract CRT short-orbit vs. full-period rarity barrier

Fix any block length $M \ge 2$, observation length $\ell \ge M$, coordinate count $R \ge 1$, and desired rarity $\eta > 0$. Choose $R$ distinct primes $P_1, \dots, P_R > \max(2^\ell, (\ell + 1)/\eta)$ (all odd primes $\ge 5$). Define $f_i : \mathbb{Z}/P_i\mathbb{Z} \to \{0, 1\}$ by $f_i(0) = 1$, $f_i(2^a \bmod P_i) = 1$ for $0 \le a < \ell$ with $a \not\equiv 0 \pmod M$, and $f_i = 0$ elsewhere.

We adversarially verify all four properties:
1. **Unambiguous definition:** Since $2^{d_i} > 2^{d_i} - 1 \ge P_i > 2^\ell$ for $d_i := \mathrm{ord}_{P_i}(2)$, we have $d_i \ge \ell + 1$. Therefore $0$ and $2^0, 2^1, \dots, 2^{\ell - 1}, 2^\ell \bmod P_i$ are pairwise distinct, so the assignment is well-defined and $f_i(2^a \bmod P_i) = 0$ for all $0 \le a < \ell$ with $a \equiv 0 \pmod M$ as well as for $a = \ell$.
2. **Universal $M$-shift block escape from every unit:** Take any unit $x \in (\mathbb{Z}/P_i\mathbb{Z})^\times$ and any $A_0 \in \mathbb{N}$, and suppose for contradiction that $f_i(x \cdot 2^{A_0 + t} \bmod P_i) = 1$ for all $t = 0, \dots, M - 1$. Since $x \cdot 2^{A_0 + t} \not\equiv 0 \pmod{P_i}$, there exist unique integers $a_t \in \{0, \dots, \ell - 1\}$ with $a_t \not\equiv 0 \pmod M$ and $x \cdot 2^{A_0 + t} \equiv 2^{a_t} \pmod{P_i}$. Then $2^{a_{t + 1}} \equiv 2^{a_t + 1} \pmod{P_i} \implies a_{t + 1} \equiv a_t + 1 \pmod{d_i}$ for $0 \le t \le M - 2$. Because $0 \le a_{t + 1} \le \ell - 1 < d_i$ and $1 \le a_t + 1 \le \ell < d_i$, this forces exact integer equality $a_{t + 1} = a_t + 1$ (in particular $a_t = \ell - 1$ cannot wrap around because $a_t + 1 = \ell < d_i$ is outside $\{0, \dots, \ell - 1\}$). Hence $a_t = a_0 + t$ for $0 \le t \le M - 1$, which are $M$ consecutive integers and therefore include a multiple of $M$, contradiction!
3. **Arbitrarily strong full-period and uniform-dilation rarity:** $|\mathrm{supp}(f_i)| = 1 + \ell - \lceil \ell/M \rceil \le \ell < \ell + 1$, so $\frac{1}{P_i}\sum_{x \bmod P_i} f_i(x)^2 = \frac{|\mathrm{supp}(f_i)|}{P_i} < \frac{\ell + 1}{P_i} < \eta$. By CRT on $P = \prod_{i = 1}^R P_i$, the full-period squared mean is $< \eta^R$, and for any unit $q \bmod P$ the fraction of random dilations $\lambda \bmod P$ hitting $1$ at any shift $0 \le a < \ell$ is at most $\ell \eta^R$ (arbitrarily small).
4. **Short-orbit mean near $1$ at fixed seed $q = 1$ ($\lambda = 1$):** At $q = 1$, $\prod_{i = 1}^R f_i(2^a \bmod P_i)$ equals $0$ iff $M \mid a$ (which occurs for exactly $\lceil \ell / M \rceil$ values of $a \in \{0, \dots, \ell - 1\}$) and $1$ otherwise, giving exact short-orbit average $1 - \lceil \ell / M \rceil / \ell$ (which stays near $1$ for large $M$ and $\ell \ge M$, matching Phase 83's $1 - \Theta(1/M)$ block-escape bound). *(Remark: the barrier even survives imposing even symmetry $f_i(-x) = f_i(x)$ once $P_i > \max(2^{\ell + 1}, (2\ell + 1)/\eta)$.)*

This construction legitimately blocks any purely numerical deduction of a fixed-multiplier $\lambda = 1$ short-orbit decay bound from coordinate-wise $M$-block escape and uniform CRT dilation rarity alone, while correctly stating that the prime-pool statistic $L_q$ remains open. **Verified.**

---

## 3. Audit of Section 3, `check_revisits.py`, and Independent Hail Replay

### 3.1 Code audit findings

Line-by-line inspection and AST/type instrumentation of [`notes/phase84/Primes/check_revisits.py`](../../notes/phase84/Primes/check_revisits.py) (303 lines, 0 `assert` statements, 0 float literals, 0 CR bytes) confirmed:
- `pools`, `suffixes`, `numerator`, `swap_far`, `energy`, `crt_odd`, `adversary`, `check_torus`, `terminal_target`, `check_obstruction`, `check_orbit`, `check_moments`, and `check_coupling` implement the exact definitions in Sections 1–2 and `GF-612`.
- All numerical statistics cited in Section 3 (`period=12673`, `joint-near=51/12673`, `q=1-short-joint-near=0/24`, `max-terminal-gap=4096/18209` and `61440/350239`, `first-far-deeper` at shift `0` for widths `8` and `10`, `grid=11` and `22`, `energy<=1=10/387` in `1/26` blocks and `0/1507` in `0/80` blocks, `24` permutations across `15` shifts, `2400` coupled identities with `2096` partial end cuts) match `expected_output.txt`. Independent Hail inspection also verified that the 10 low-loss shifts for width-8 CRT are precisely shifts `0..9` (all in block 0, with losses `1/2, 0, 1/3, 1/2, 1/2, 1/6, 2/3, 2/3, 2/3, 1/2`), though `check_orbit` prints `blocks-with-return=1/26 max-low-per-block=10` without explicitly asserting `low[0] == 10`.
- **Minor defect 1 (wrong barrier ID):** `README.md` line 63 (`## 3. BA-333 and finite replay`), `check_revisits.py` line 183 (`BA-333 width=...`), and `expected_output.txt` lines 2 and 4 label the Phase 83 F2 prime-pool CRT obstruction as **`BA-333`**. The authoritative barrier ID in [`docs/barriers.md`](../../docs/barriers.md#ba-332) is **`BA-332`** (`BA-333` is Phase 83 F3/F4).
- **Minor defect 2 (unintended float division at `check_revisits.py:240`):** Three `ast.Div` (`/`) operators occur in `check_revisits.py` (lines 239, 240, 271). Lines 239 and 271 divide a `Fraction` by an `int` (exact `Fraction`), but line 240 reads `require(loss >= min(1, mu) / 11, "rational contraction inequality")`. When `mu >= 1`, Python's `min(1, mu)` returns the `int` `1`, so `1 / 11` performs IEEE-754 floating-point division (`float` `0.09090909090909091`). Instrumentation on Hail showed this triggers on **8 of 15 shifts** in `check_moments(8)` (`a ∈ {0, 1, 2, 3, 4, 5, 7, 14}` where `mu ∈ {4/3, 7/6, 1}`). Because the IEEE-754 float `6550691030972603 / 72057594037927936` slightly exceeds `1/11`, the passed inequality was accidentally stricter, and independent Hail execution with `min(Fraction(1), mu) / 11` confirmed the exact rational inequality holds on all 15 shifts. Nonetheless, line 240 violates `README.md` line 65 (*"All computations use integers or exact rational arithmetic."*) and must be fixed.

### 3.2 Independent Hail replay receipt

Replayed directly from `git archive 13f299f1c130b7f6fe34581fdc7c6b3696c76ccb notes/phase84/Primes` on Hail (`ssh -o BatchMode=yes hail`, `Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) on `2026-12-22T04:19:07Z` inside private `umask 077` directory `/tmp/p84_Frev.h0CqRB` (created via `mktemp -d /tmp/p84_Frev.XXXXXX`, removed on exit via `trap`, and verified absent by a separate SSH check `test ! -e '/tmp/p84_Frev.h0CqRB'` and `ls -ld /tmp/p84_Frev.*`; zero WSL usage; `~/wave3b-timing` and `~/phase83-hail` untouched).

**Verified input SHA-256 hashes (matching committed files at `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`, all 0 CR bytes):**
- `README.md`: `f343243fb8b2836db68f4f531d519cf381ab530e82c43bbbac4b73df8389b22c`
- `check_revisits.py`: `954fc204c0a2d05580d11ea9a3357e2013656a7e14e443635e3331069cb464f0`
- `inputs.json`: `3c9537e4a2f21c6879bb434531c871887f719f3a6be9412cf51cdca1a6fc6236`
- `expected_output.txt`: `0ed3d7338f6811eedb003e3076ed5b3179b6409d56cfae257ef2e9d99dfad2b7`

| Command | Exit | Wall time | stderr bytes | stdout bytes | `cmp` vs. `expected_output.txt` | Output SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `python3 -I -B check_revisits.py` | `0` | `1403 ms` | `0` | `1068` | `0` (byte-identical) | `0ed3d7338f6811eedb003e3076ed5b3179b6409d56cfae257ef2e9d99dfad2b7` |
| `python3 -I -B -O check_revisits.py` | `0` | `1473 ms` | `0` | `1068` | `0` (byte-identical, and byte-identical to normal run) | `0ed3d7338f6811eedb003e3076ed5b3179b6409d56cfae257ef2e9d99dfad2b7` |

---

## 4. Scope Separation and PAUSE Confirmation

All required scope boundaries in [`docs/phase84-dispatch.md`](../../docs/phase84-dispatch.md#f--prime-pool-revisit-bound) are respected:
- **Actual partial pools and all shifts:** Explicitly retained via `GF-612` (2.4)–(2.5) and (3.5) and exercised across 2,096 partial end cuts in `check_coupling`.
- **Short progressions vs. full periods:** Strictly separated both mathematically (random dilation $\lambda \bmod D_\kappa$ vs. fixed $\lambda = 1$) and via the abstract CRT barrier.
- **Typical pool permutations vs. natural order vs. Copeland–Erdős (`BC-48`):** Explicitly kept separate in Section 3; finite computations carry no asymptotic claim for $k \ge 23$; zero upgrades to discrepancy, finite-state dimension, natural prime order, or any benchmark status.
- **PAUSE disposition:** Confirmed under the dispatch §F hard one-phase stop rule. The uniform short-orbit bound at the prescribed seeds ($\lambda = 1$) remains `Open`; the strongest proved reduction ($\exp(-L_q(A)/11)$, random-dilation bound, and abstract CRT barrier) should be preserved after the two minor Section 3 repairs above, and the track should pause without further Phase 84 allocation.
