# Referee Audit R2-Ex-MultiBaseC-Neon

- **Target note:** [w2-ex-multibase-c-sol.md](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w2-ex-multibase-c-sol.md) (raw SHA-256 `6dbc9aaaa1d9b0e68422a39a9fbbe40e5d64439cb19479d09204ba66a78e2993`, masked SHA-256 `2a0afa5c6376b4eaa83196fcb4738ece3b97949c5a4840cb456c3473433c102d`, 38,058 bytes, 0 CR bytes)
- **Target verifier:** [phase62_w2_ex_multibase_c_sol.py](file:///C:/Users/chaos/MathematicsResearch/scripts/phase62_w2_ex_multibase_c_sol.py) (SHA-256 `e42da6947e781f03fc644929dd7a1e153c089ccdb46fb12c1203da091fcd669d`, 10,953 bytes, 0 CR bytes)
- **Reviewer:** Gemini 4 Neon (XHigh) — ultra-skeptical cross-provider referee audit on branch `research/phase-62-classical-digit-distribution`
- **Date:** 2026-12-12
- **Disclaimer:** Cross-provider AI review is not independent human peer review.

---

## Executive Verdict

**Verdict: Accept.**

| Component | Audit Outcome | Summary |
|---|---|---|
| Uniform divergent gauge $\omega_B(N) \to \infty$ (§3, Forward & Reverse uniformity + diagonalization) | **Airtight — no gap found** | Every attempted attack (varying $x_m$, rational limits $x_n \to p/q$, Liouville orbits, fixed proper subspaces of Schlickewei, quantifier order $N_0(x)$ vs. orbit-independent $F_l, H_l$, prime-power orientations, vanishing sums, cutoff terms) was tested and repelled. The exact quantifier $\exists \omega_B \to \infty\; \forall x \notin \mathbb{Q}$ stands unconditionally (with Bilu Thm 2.3 as stated external input), refuting arbitrary-slow divergence in both setwise-coprime ($\lim$) and independent-pair ($\limsup$) regimes. |
| Zero-external-input constructions & exact three-tier gauge split (§2, §3 line 74, §4.4) | **Airtight** | Shared-prime trough series $M_B(N_j) = O(1/\log N_j)$, exact trough-gauge iff $\limsup \eta(N)(\log N)^2 = +\infty$ (necessity via $G_d(N) \to \infty$), explicit initial-burst construction ($\gg_B (\log N_j)^{3/2}$ bare changes in every base while $M_B(N_j) = O((\log N_j)^{-1/2})$), and common-power all-$N \ge 2$ shift witness all check out cleanly. |
| Elementary audit of `W1-C1 §§3–5` & Wave III Lean blueprint (§4, §5) | **Airtight — accurate** | All elementary inequalities, Bugeaud (2012) eq. (5.3) counterexample & repair, reflected indices, and constants match `W1-C1 §§3–5`. All 8 Lean blueprint items match existing declarations in `Phase62MultiBaseDiscrepancy.lean`, `Phase56ClassicalRecurrence.lean`, `SharpTranslation.lean`, and `Basic.lean`, and the $N^\epsilon q^i$ geometric schedule + tail-splitting simplifications are mathematically verified. |
| Yaroshevskaya DataCite / OpenAlex metadata & priority caveats (§6) | **Verified verbatim** | Live public API checks against DataCite and OpenAlex match every DOI, title, creator, timestamp, `referenced_works: []`, absent abstract, and OpenAlex 404 exactly. Evidence labels and priority caveats are scrupulous. |
| Independent verifier replay & AST audit (§7) | **Pass — bit-exact** | Both `python -I -B` and `python -I -B -O` exit `0`, empty stderr, byte-identical 202-byte stdout (`8f3287a680b8e22126b52bb2089c085e496e877dbcdc43a9802495e5d18e503d`, `PASS 7886 checks`), exact script & masked-note SHA-256 parity, pure LF, zero floats/asserts/`try`/`eval`/`exec`/inexact divisions, and all checks are non-vacuous. |

**Findings count:** `0` Critical, `0` Major, `0` Minor, `4` Nit.

---

## 1. Ultra-Skeptical Audit of the Uniform Divergent Gauge $\omega_B(N)$ (§3)

The central claim of §3 is strong and initially counterintuitive: **a single nondecreasing gauge $\omega_B\colon \mathbb{N} \to [1, \infty)$ depending only on $B$, with $\omega_B(N) \to \infty$ and $\omega_B(N) \le \max(1, \sqrt{\log N})$ ($N \ge 2$), satisfies $\lim_{N\to\infty} M_B(N)/\omega_B(N) = +\infty$ for every irrational $x$ when $\gcd(B) = 1$, and $\limsup_{N\to\infty} M_B(N)/\omega_B(N) = +\infty$ for every irrational $x$ whenever $B$ contains a multiplicatively independent pair.**

Every potential point of failure was attacked in detail:

### 1.1 Quantifier order and immunity to rational-limit attacks ($x_n \to p/q$)
- The asserted quantifier order is:
  $$\exists \omega_B \to \infty\;\; \forall x \in \mathbb{R}\setminus\mathbb{Q}\;\; \forall L \ge 1\;\; \exists N_0(x, L)\;\; \forall N \ge N_0(x, L),\quad M_B(N; x) \ge L\,\omega_B(N)$$
  (with $\exists^\infty N$ in place of $\forall N \ge N_0$ in the independent-pair $\limsup$ theorem).
- Attempting to break this by taking a sequence of irrationals $x_n \to 0$ (or to any point of $L_1^{-1}\mathbb{Z}$) fails because $N_0(x_n, L)$ is allowed to depend on $x_n$ — as §3.2 line 107 explicitly notes, no uniform starting horizon across all irrationals is claimed. Once $x \notin \mathbb{Q}$ is fixed, $\delta(x) = \operatorname{dist}(x, L_1^{-1}\mathbb{Z}) > 0$ is fixed, so the starting scale $U_0(x)$ (and horizon $N_0(x)$ with $(\log N_0(x))^2 \ge U_0(x)$) depends **only on $x$ and $B$, not on the packing quota $J$ or level $l$**.

### 1.2 Uniform Forward Sequential Lemma (§3.1, lines 80, 83–85, 93)
We checked whether allowing the orbit $x_m$ to vary freely with $m$ breaks any step of compactness, Schlickewei's Subspace Theorem, or proper-subspace elimination:
1. **Compactness & group coalescing (line 83):** Assuming a bad sequence $(x_m, T_m, s_m)$ with $< J$ selectable changes in $[T_m, 5T_m]$ (same-base spacing $\ge s_m = o(T_m)$), an inclusion-maximal selection has $< J$ centers whose $s_m$-neighborhoods cover all marks in $[T_m, 5T_m]$ (only within-base constraints apply). Passing to a subsequence with fixed center counts per base and convergent rescaled centers in $[1, 5]$, then coalescing equal same-base limits, yields finitely many nonempty groups $G_g^{(m)}$ of width $o(T_m)$ with distinct same-base limits positively separated ($\gg T_m$). Choosing $\alpha \in (1, 2)$ avoiding all limits and setting $U_m = \alpha T_m \in [T_m, 2T_m]$ ensures that for all large $m$, every mark in $(U_m, 5T_m]$ (matching the exact telescoping indices $\lfloor U_m/\log d \rfloor < k \le \lfloor 5T_m/\log d \rfloor$) lies in a fixed finite list of nonempty groups with limiting scales $\tau_g \in (\alpha, 5]$.
2. **Independence of Schlickewei's forms and finite subspace union from $x_m$ (lines 85, 93):**
   - By hypothesis, at each $U_m$ some independent pair $(b_m, c_m)$ has $P_{b_m}(U_m; x_m) \ne P_{c_m}(U_m; x_m)$; passing to a subsequence fixes one independent pair $(b, c)$.
   - With $L_0 = \operatorname{lcm}(b-1, c-1)$, $z_0^{(m)} = L_0(P_b(U_m; x_m) - P_c(U_m; x_m)) \ne 0$ has denominator dividing $b^{\lfloor U_m/\log b \rfloor} c^{\lfloor U_m/\log c \rfloor} \le e^{2U_m} = e^{2\alpha T_m}$, giving $|z_0^{(m)}| \ge e^{-2U_m} > 2L_0 e^{-5T_m}$ eventually ($\alpha < 2$). Hence at least one group above $U_m$ exists, fixing dimension $m_{\mathrm{dim}} = M + 1 \ge 2$ on the subsequence.
   - Each group $g$ contributes $z_g^{(m)} = A_g^{(m)} d^{-k_g^{(m)}}$ ($k_g^{(m)} = \max G_g^{(m)}$), where $A_g^{(m)} \in \mathbb{Z} \setminus \{0\}$ (its last digit difference survives mod $d$ before multiplying by $L_0/(d-1) \in \mathbb{Z}_{>0}$) and $|A_g^{(m)}| \le L_0 d \cdot e^{o(T_m)} = e^{o(T_m)}$.
   - Crucially, $\mathcal{S} = \{\infty\} \cup \{p \mid bc\}$, dimension $M+1$, the determinant-$1$ coordinate/sum linear forms (replacing coordinate $0$ by the sum at $\infty$), and the exponent $\epsilon = \xi/(2C_0) = 1/20$ depend **exclusively on $(b, c, M)$ and not on $x_m$**.
   - Clearing denominators by $\Delta_m = b^{\lfloor 5T_m/\log b \rfloor} c^{\lfloor 5T_m/\log c \rfloor}$ preserves the $\mathcal{S}$-product by the product formula, yields $Z^{(m)} \in \mathbb{Z}^{M+1} \setminus \{0\}$ with $\|Z^{(m)}\|_\infty \le L_0 e^{10T_m} = e^{10T_m + O(1)}$ (as $|z_0^{(m)}|, |z_g^{(m)}| \le L_0$), and $\Pi(Z^{(m)}) \le 2L_0 e^{(-5 + 2\alpha)T_m + o(T_m)} \le e^{-T_m}$ eventually (including when $z_0^{(m)} + \sum z_g^{(m)} = 0$, where $\Pi = 0$).
   - By Bilu Theorem 2.3 (integer-vector form, valid for non-primitive vectors), all large $Z^{(m)}$ lie in a **fixed finite union** of proper rational subspaces of $\mathbb{Q}^{M+1}$. Pigeonhole gives ONE fixed nonzero rational linear relation $c_0 z_0^{(m)} + \sum_g c_g z_g^{(m)} = 0$ on an infinite subsequence.
3. **Subspace elimination across varying $x_m$:**
   - Because $z_0^{(m)} \ne 0$, some $c_g \ne 0$ ($g \ge 1$). Choosing $g^*$ maximizing $\tau_g$ among nonzero coefficients, with base $d$ and prime $p$ satisfying $w_d(p) > w_f(p)$:
     - $\log |c_{g^*} z_{g^*}^{(m)}|_p = (\tau_{g^*} w_d(p) + o(1)) T_m$ (using $0 \le v_p(A_{g^*}^{(m)})\log p \le \log |A_{g^*}^{(m)}| = o(T_m)$ and fixed $c_{g^*} \ne 0$);
     - Any other same-base group $g$ has $\tau_g < \tau_{g^*}$ strictly (equal limits coalesced);
     - Any other-base group $g$ has $\tau_g w_f(p) \le \tau_{g^*} w_f(p) < \tau_{g^*} w_d(p)$;
     - For $z_0^{(m)} = L_0 P_b(U_m) - L_0 P_c(U_m)$, the ultrametric / $\operatorname{lcm}$ denominator bound gives $\log |c_0 z_0^{(m)}|_p \le U_m \max(w_b(p), w_c(p)) + O(1) = \alpha w_d(p) T_m + O(1) < \tau_{g^*} w_d(p) T_m + o(T_m)$.
   - None of these inequalities uses convergence of $x_m$ or a fixed prefix; the ultrametric contradiction kills the fixed relation identically.

### 1.3 Uniform Reverse Sequential Lemma (§3.1, lines 81, 87–94)
We performed the same attack on the Reverse Lemma with varying true length-$n_m$ prefixes $(a^{(m)}, R^{(m)}, n_m)$:
- Algebraic identity $r = (a - d_0) + \sum_{j=1}^{n-1}(d_{j-1} - d_j) d^j + d_{n-1} d^n$ ($d_j = a_{n-j}$) expands back identically to $a + (d-1)\sum_{i=0}^{n-1} d_i d^i = (d-1)R + a$, and $d_{j-1} \ne d_j \iff a_{n-j+1} \ne a_{n-j}$, i.e., original change $k = n - j$.
- Since $D = 4\rho \ge 4 > 2$ and $DT_m \le n_m \min(1, \sigma)/2$, we have $H_m = \lfloor DT_m \rfloor \le n_m/2 < n_m$ and $H_m + 1 \le \sigma n_m$ eventually, giving $p^{e(H_m+1)} \mid (z_0^{(m)} + \sum_g z_g^{(m)})$.
- $z_0^{(m)} \equiv a^{(m)} - d_0^{(m)} \equiv r^{(m)} \not\equiv 0 \pmod d$ gives $z_0^{(m)} \ne 0$, and $|z_0^{(m)}| < d^{U_m + 1} < d^{4T_m} < p^{e(H_m+1)}$, forcing $M \ge 1$ groups above $U_m = \alpha T_m$.
- Each group $g$ has $z_g^{(m)} = A_g^{(m)} d^{j_g^{(m)}}$ at its first exponent $j_g^{(m)} = \min G_g^{(m)}$, with $A_g^{(m)} \equiv d_{j_g-1} - d_{j_g} \not\equiv 0 \pmod d \implies 1 \le |A_g^{(m)}| \le e^{o(T_m)}$.
- With $\mathcal{S} = \{\infty\} \cup \{q \mid d\}$ and special place $p$ (all fixed independently of the varying prefix), $\Pi(Z^{(m)}) \le d^{U_m + 1} p^{-e(H_m+1)} \prod_g |A_g^{(m)}| \le \exp((\alpha - 4)(\log d)T_m + o(T_m)) \le \exp((-2\log d)T_m + o(T_m))$ and $\|Z^{(m)}\|_\infty \le d^{DT_m + 1}$, so Bilu Theorem 2.3 with $\epsilon = 1/D$ forces a fixed nonzero rational relation on an infinite subsequence.
- Because all groups share the single base $d$ with strictly distinct limiting scales $\tau_g \in (\alpha, D]$, the unique maximal-$\tau_g$ term with nonzero coefficient dominates $c_0 z_0^{(m)}$ and all earlier groups exponentially in ordinary absolute value, independent of the varying prefixes.

### 1.4 Uniform Diagonalization at a Common Horizon (§3.2, lines 95–107)
- **Forward threshold $F_l = F(B, l)$:** Contrapositive of the uniform Forward Lemma gives $N_*(B, J)$ independent of $x$ and $j$ beyond which every window $[T_j, 5T_j]$ ($T_j = 6^j(\log N)^2$, $5T_j \le N\min_{d\in B}\log d$, $s = 2\log N$, so $s/T_j \le 2/\log N \to 0$) satisfying the distinctness premise yields $\ge J$ selectable changes. Selecting **exactly** $J$ changes per window keeps $J_d \le r J = O_{B,J}(\log N)$, so $J_d K_d = O_{B,J}((\log N)^2)$ is strictly below both packing cutoffs $N d^{-K_d-2} \ge (\log N)^3$ and $\lfloor N/2 \rfloor$ uniformly in $x$ once $N \ge F_l(B, l)$. Inter-window gaps $\ge (\log N)^2 > 2\log N > K_d \log d$ and indices lie in $[K_d, N]$. Hence $W_B(N) \ge (1 - o_{B,J}(1)) J / \log 6$ uniformly in $x$, yielding $M_B(N) \ge l^2$ for all $N \ge F_l$.
- **Reverse threshold $H_l$:** For a fixed independent pair $(b, c) \subseteq B$, each admissible orientation $(d, f)$ ($\rho_d > 1$) fixes $(d, p, e, \sigma_d, \rho_d, D_d)$ independently of $x$. Contrapositive of the uniform Reverse Lemma with $T_j = (D+1)^j(\log N)^2$, $DT_j \le N\min(1, \sigma_d)/2$, $s = 2\log N/\log d$ gives $N_{\mathrm{rev}}(d, f, J)$ independent of $x$. Reflection $k = N - j'$ preserves gaps ($\ge 2\log N/\log d > K_d$ within windows, $\ge (\log N)^2 > K_d$ across windows) and lands all marks in $[N/2, N-1] \subset [K_d, N]$, with $\log N/\log(D+1) - O(\log\log N)$ windows. Selecting exactly $J$ hits per window gives $(\log d) R_d(N) \ge (1 - o_{d,f,J}(1)) J/\log(D+1)$ uniformly in $x$, giving an orbit-independent $H_l$ for $M_{(b,c)}(N) \ge l^2$.
- **Gauge assembly (lines 103–107):** With increasing integers $Q_l \ge \max(F_l, H_l, \lceil e^{l^2} \rceil, 2)$ and $\omega_B(N) = \max(1, \max\{l \ge 1 : Q_l \le N\})$, $\omega_B$ is nondecreasing, depends only on $B$, diverges to $+\infty$, and satisfies $\omega_B(N) \le \max(1, \sqrt{\log N})$ for $N \ge 2$ (if $\omega_B(N) = l \ge 2$, then $e^{l^2} \le Q_l \le N \implies l \le \sqrt{\log N}$).
  - For setwise coprime $B$ (or eventual distinctness of $(b, c)$): once $N \ge \max(N_0(x), Q_L)$, setting $l = \omega_B(N) \ge L$ gives $N \ge Q_l \ge F_l$, hence $M_B(N)/\omega_B(N) \ge l^2/l = l \ge L$.
  - For coincident approximants of $(b, c)$: along a fixed-orientation subsequence with $n_k = n_d(S_k) \to \infty$, once $n_k \ge \max(Q_L, \lceil v_p(f-1)/(e\sigma_d) \rceil)$, setting $l = \omega_B(n_k) \ge L$ gives $n_k \ge Q_l \ge H_l$, hence $M_B(n_k)/\omega_B(n_k) \ge M_{(b,c)}(n_k)/\omega_B(n_k) \ge l \ge L$.
- **All-$N \ge 2$ common-power shift (line 74):** Shifting $x_0 = \sum_{j \ge 1} a^{-2^{2^j}}$ to $x_M = a^{-M} x_0$ only decreases the count of ones in $[1, s(N+K)]$, preserving a shift-uniform large-$N$ envelope $E_B(N) \to 0$ (hence $\le \psi(N)$ for all $N > N_1$), while taking $M$ large forces all orbit points at the finitely many horizons $2 \le N \le N_1$ arbitrarily close to $0$, giving $M_B(N; x_M) \le \psi(N)$ for **all** $N \ge 2$. Verified airtight.

---

## 2. Audit of Zero-External-Input Constructions and Elementary Results (§2, §4)

1. **Shared-prime trough series & exact trough-gauge criterion (§2.1, lines 28–40):**
   - For common prime $p$ and $d \le p^C$, $x = \sum_{j \ge 1} p^{-h_j}$ ($h_1 = 4, h_{j+1} = 2^{h_j}$) is irrational by unbounded zero gaps; at $N_j = \lfloor h_{j+1}/(2C) \rfloor$, $d^n q_j \in \mathbb{Z}$ and $0 < d^n(x - q_j) < 2 p^{-h_{j+1}/2} < 1$ for $h_j \le n < N_j$, giving $G_d(N_j) \le h_j + 2 N_j p^{-h_{j+1}/2}$ and $M_B(N_j) = O(1/\log N_j)$.
   - Exact gauge iff (for common-prime $B$): sufficiency recursively picks $N_j > \max(h_j, N_{j-1}, 2)$ with $\eta(N_j)(\log N_j)^2 \ge j(h_j + 1)$ and $h_{j+1} > h_j + j$ with $2 N_j p^{C N_j - h_{j+1}} < 1$, giving $u_{d,n} \in (0, 1/N_j)$ for $h_j \le n < N_j$, $G_d(N_j) \le h_j + 1$, and $M_B(N_j)/\eta(N_j) \le 1/j \to 0$ (and $\le 1$ for all $j \ge 1$). Necessity holds even in a single base: for any irrational $x$ and any $K \ge 1$, taking one change $k \ge K$ in (1) yields $G_d(N) \ge K$ for all $N \ge \max(k, K d^{K+2}, 2K)$, hence $G_d(N) \to +\infty$, ruling out $M_B(N) \le \eta(N)$ infinitely often whenever $\eta(N)(\log N)^2$ is bounded.
   - Combined with §3 and §4.4, the **three-tier gauge characterization** (common-power: all-horizon $M_B \to 0$ and all-$N \ge 2$ attainment of every positive diverging $\psi$; common-prime with independent pair: cofinal troughs for any $\eta$ with $\limsup \eta(\log N)^2 = \infty$ yet universal peak obstruction $\limsup M_B/\omega_B = \infty$; setwise coprime: universal all-horizon obstruction $\lim M_B/\omega_B = \infty$) is completely exact.

2. **Simultaneous initial bursts with many bare changes (§2.2, lines 42–60):**
   - Starting in $I_0 = [1/4, 3/4]$ with $h = m^3$, $N = 2^{m^2}$, $L = \lfloor h/(2C) \rfloor$:
     - Fraction of length-$L$ base-$d$ words with $\le (L-1)/4$ changes is
       $$\frac{1}{d^L}\sum_{0 \le k \le (L-1)/4} d \binom{L-1}{k}(d-1)^k \le \frac{2^{(L-1)/4}}{d^{L-1}}\sum_{k=0}^{L-1}\binom{L-1}{k}\left(\frac{d-1}{2}\right)^k = 2^{(L-1)/4}\left(\frac{d+1}{2d}\right)^{L-1} \le \left(2^{1/4}\frac{3}{4}\right)^{L-1},$$
       with $(2^{1/4}\cdot 3/4)^4 = 162/256 < 1$.
     - Each length-$L$ half-open cylinder contains at most $p^h d^{-L} + 1$ grid points $u/p^h \in [0, 1)$, so the bad grid fraction per base is at most $(2^{1/4}\cdot 3/4)^{L-1} + d^L/p^h \le (2^{1/4}\cdot 3/4)^{L-1} + p^{-h/2}$. Summing over finite $B$ leaves good grid points in $\operatorname{int}(I_{j-1})$ for large $m$ (with $3 \le L \le h < N$).
     - Choosing $\epsilon = \min((\sup I_{j-1} - q)/2, (2 d_*^{N+h})^{-1})$ makes $I_j = [q, q + \epsilon] \subset \operatorname{int}(I_{j-1})$ strictly nested with $\epsilon_j \to 0$, and because $d^{N+h} q \in \mathbb{Z}$ and $0 \le d^{N+h}(y - q) \le 1/2 < 1$, every $y \in I_j$ (hence the unique limit $x$) preserves all $N_j + h_j$ initial greedy base-$d$ digits of $q$ (zero after place $h_j$) with no left-endpoint carry-borrow issue.
     - Unbounded change counts plus arbitrarily long zero runs rule out eventual periodicity, proving $x \notin \mathbb{Q}$.
     - At $N_j = 2^{m_j^2}$: $h_j = (\log N_j/\log 2)^{3/2}$, all changes through $N_j$ lie in $[1, h_j]$, every base has $\ge (L_j - 1)/4 \gg_B (\log N_j)^{3/2}$ bare changes, yet for $h_j \le n < N_j$ the shift $u_{d,n} \in [0, d^{-h_j})$ yields $G_d(N_j) \le h_j + N_j d^{-h_j} \le h_j + 1$ (since $N_j d^{-h_j} \le 2^{m_j^2 - m_j^3} < 1$), so $M_B(N_j) = O((\log N_j)^{-1/2})$. Completely rigorous.

3. **Elementary proof audit & constants (§4, lines 109–175):**
   - Verified every formula and constant against `W1-C1 §§3–5`: clearance $\|(d-1)u_{d,k-1}\| \ge d^{-2}$, packed mass (1)–(2), telescoping (3)–(4), Bugeaud (2012) eq. (5.3) counterexample on $(6, 12)$ ($C = 5$, $r = 5P$, $v_2(r) = v_3(r) = 0$, true base-$12$ numerator $11\cdot 2^n P$ with $v_2 = n$), orientation repair, reversed-prefix contradiction $|X| \le (d-1)d^J < d^{J+2} < p^{\min(v_p(r_d), e(H+1))}$, index reconciliation ($k = n - j - 1$ vs. §3's $k = n - j$), $(6, 12)$ bound $1/(\log 72 \cdot \log 2)$, and common-power dependent witness $x = \sum_{j \ge 1} a^{-2^{2^j}}$. All links (including `w1-c2-lean-multibase-sol.md#hail-verification-receipt` and `w1-hail-engine-sol.md#multibase-digit-changes-and-discrepancy-envelopes`) resolve cleanly.

---

## 3. Wave III Lean Blueprint (§5) & Yaroshevskaya Metadata Audit (§6)

### 3.1 Lean blueprint verification (§5, lines 177–188)
Cross-checked against `W1-C1 §§3–5` and the existing Lean codebase:
- Confirmed all cited existing declarations verbatim: `normalizedGap`, `maxGap`, `radix_gap_mass_of_packed_hits`, and `private theorem fraction_separation` in [Phase62MultiBaseDiscrepancy.lean](file:///C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase62MultiBaseDiscrepancy.lean); `private theorem radix_short_arc_disp` and `private theorem no_adjacent_arc_count` in [Phase56ClassicalRecurrence.lean](file:///C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase56ClassicalRecurrence.lean) (accessed via `import all` at line 7 of `Phase62MultiBaseDiscrepancy.lean`); `interval_eq_arc_excess` and `sampleDisc_le_of` in [SharpTranslation.lean](file:///C:/Users/chaos/MathematicsResearch/NormalityChecker/SharpTranslation.lean); and `shift` in [Basic.lean](file:///C:/Users/chaos/MathematicsResearch/NormalityChecker/Basic.lean).
- **Item 2 exponent refinement:** Using $r < K \implies r + 1 \le K \implies d^r d \le d^K$ sharpens the arc-length denominator from $d^{K+1}$ (as coded in `Phase62MultiBaseDiscrepancy.lean`) to $d^K$, matching $\min(N\tau/d^K, (N-1)/2, K|H|)$ and $N d^{-K-2}$ at $\tau = d^{-2}$, while explicitly flagging $k \ge K + 1$ for $i = k - 1 \ge K$.
- **Item 5 reversed indices:** Zero-indexed digits $A_m = a_{m+1}$ give $d_j = A_{n-1-j} = a_{n-j}$ and $d_j \ne d_{j+1} \iff A_{n-1-j} \ne A_{n-2-j} \iff A_{k-1} \ne A_k$ for $k = n - j - 1$, with zero off-by-one errors.
- **Item 6 $N^\epsilon q^i$ geometric schedule:** Independently checked both branches. With $K_d = \lfloor \beta \log N / \log d \rfloor_+$ ($0 < \beta < 1$), $N d^{-K_d-2} \ge N^{1-\beta}/d^2$. Forward starts $S_i = N^\epsilon q^i$ ($q > 2$) have gap $S_{i+1} - (2S_i + L_*) \ge (q - 2)N^\epsilon - L_*$; reverse starts $J_i = \lceil N^\epsilon q^i \rceil$ ($q > t > \rho_d$) have exact ceiling gap $J_{i+1} - \lfloor t(J_i + 2) \rfloor > q N^\epsilon q^i - t(N^\epsilon q^i + 3) \ge (q - t)N^\epsilon - 3t$. Taking $i < L_N = \lfloor \log(\gamma N^{1-\epsilon})/\log q \rfloor_+$ gives $L_N/\log N \to (1 - \epsilon)/\log q$, power-dominating cutoffs over $K_d L_N = O((\log N)^2)$, and sharp limits $1/\log 2$ and $1/\log \rho_d$ as $\beta \uparrow 1, \epsilon \downarrow 0, q \downarrow 2$ (or $q \downarrow \rho_d$) without any $\log\log N$ error tracking.
- **Items 7–8:** Extended-real `limsup` bridge via `∃ᶠ N` and tail-splitting common-power converse (avoiding a separate radix-expansion API, with strictness at $a = 2$ from irrationality / omitted digits) are both mathematically exact.

### 3.2 Yaroshevskaya DataCite / OpenAlex verification (§6, lines 190–196)
Queried public JSON APIs directly on 2026-12-12:
- `https://api.datacite.org/dois/10.13140/rg.2.2.14607.21924`: HTTP 200 — creator `Irina Yaroshevskaya`, title `Digit Changes in Several Coprime Bases: Above and at the Critical Ratio`, registered `2026-12-03T16:59:45.000Z`, `descriptions: []`.
- `https://api.openalex.org/works/W7242512896`: HTTP 200 — DOI `10.13140/rg.2.2.14607.21924`, `publication_date: 2026-12-03`, `referenced_works: []`, `abstract_inverted_index: None`, `oa_url: None`, `any_repository_has_fulltext: False`.
- `https://api.datacite.org/dois/10.13140/rg.2.2.35110.15686`: HTTP 200 — creator `Irina Yaroshevskaya`, title `Digit Changes at the Critical Ratio`, registered `2026-12-11T03:11:56.000Z`, `descriptions: []`.
- `https://api.openalex.org/works/https://doi.org/10.13140/rg.2.2.35110.15686`: HTTP 404.
- Every single bibliographic claim in §6 matches live metadata verbatim. The priority caveats appropriately credit Yaroshevskaya's apparent bare-count overlap, cite [r1-c1-multibase-limsup-review-neon.md](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/r1-c1-multibase-limsup-review-neon.md#L115), show via §2.2 why bare counts cannot imply extreme discrepancy divergence, and state explicitly that full-text comparison and global priority remain open.

---

## 4. Independent Verifier Replay & AST Audit (§7)

Executed on Windows AMD64 (CPython 3.13.13) at HEAD `6663f54f8de77da456fd3286c0196fef18a9fc7b`:

```powershell
python -I -B scripts/phase62_w2_ex_multibase_c_sol.py
python -I -B -O scripts/phase62_w2_ex_multibase_c_sol.py
```

| Check | Observed Result | Note Parity |
|---|---|---|
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` | Exact match |
| Stdout bytes & SHA-256 (both modes) | `202` bytes, byte-identical / `8f3287a680b8e22126b52bb2089c085e496e877dbcdc43a9802495e5d18e503d` | Exact match |
| Stderr bytes & SHA-256 (both modes) | `0` bytes / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact match |
| Script size, SHA-256, line endings | `10,953` bytes / `e42da6947e781f03fc644929dd7a1e153c089ccdb46fb12c1203da091fcd669d`, `0` CR, final LF, no BOM | Exact match |
| Masked note SHA-256 (64 ASCII zeros) | `2a0afa5c6376b4eaa83196fcb4738ece3b97949c5a4840cb456c3473433c102d` (unique occurrence) | Exact match |
| Raw note size, SHA-256, line endings | `38,058` bytes / `6dbc9aaaa1d9b0e68422a39a9fbbe40e5d64439cb19479d09204ba66a78e2993`, `0` CR, final LF, no BOM | Exact match |
| Checks summary | `reverse: 5 fixtures, 186 reflected windows` / `packing: 625 arc samples, 1360 cylinders, 72 orbit-width checks` / `common-prime: 18 base/interval burst fixtures` / `dependent: 36 grouping fixtures` / `PASS 7886 checks` | Exact match |

**Independent AST & logic audit of [phase62_w2_ex_multibase_c_sol.py](file:///C:/Users/chaos/MathematicsResearch/scripts/phase62_w2_ex_multibase_c_sol.py):**
- Imports restricted to `ast`, `fractions.Fraction`, `itertools.product`, `math.comb`, `pathlib.Path`, `sys`.
- Zero `float`/`complex` literals, zero `ast.Assert`, zero `ast.Try` (no silent skips), zero `ast.Div` (no inexact division), zero `eval`/`exec`/`compile`/dynamic attribute lookups/network/random calls.
- Logic verified for all five audit routines: `log_floor_power` maintains exact binary-search invariant $b^{\mathrm{lower}} \le \mathrm{target} < b^{\mathrm{upper}}$; `cdf_gap` handles tied samples and boundary values accurately (cross-checked against `circular_gap` on all $5^4 = 625$ grids); `audit_repair` verifies certified tail enclosures for $6^{-n}$ and terminating $12^{-n}$ fixtures plus 186 reflected windows; `audit_bursts` checks right-neighborhood digit stability and interval-wide mass bounds on all 18 fixtures plus the finite combinatorial inequality at length 9; `audit_dependent` certifies infinite-tail stability against the omitted $a^{-65536}$ tail and exact grouped supports on all 36 fixtures.

---

## 5. Classified Findings

### Critical
*None.*

### Major
*None.*

### Minor
*None.*

### Nit
- **[n1] Explicit scope reminder in the §2.1 trough-gauge equivalence ([w2-ex-multibase-c-sol.md:36](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w2-ex-multibase-c-sol.md#L36)):**
  Line 36 ("More generally let $\eta(N) > 0$ be any gauge. There is an irrational with $\liminf M_B(N)/\eta(N) = 0$ if and only if $\limsup_{N\to\infty} \eta(N)(\log N)^2 = +\infty$") inherits §2.1's standing common-prime assumption from line 30. Restating "For such a common-prime family $B$" at the start of line 36 prevents the sentence from being quoted out of context for setwise coprime families (where §3 rules out $\liminf M_B/\omega_B = 0$).
- **[n2] Empty admissible-orientation set for prime-power independent pairs & pair vs. family notation ([w2-ex-multibase-c-sol.md:101-103](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w2-ex-multibase-c-sol.md#L101-L103)):**
  If the selected independent pair $(b, c)$ consists of powers of two distinct primes (e.g., $(4, 9)$), both orientations have $\rho_d = 1$ so neither is admissible (because $\gcd(b, c) = 1$ forces eventual distinctness and the reverse branch never occurs). Briefly noting that the empty maximum for $H_l$ defaults to $0$ (or omitting $H_l$ whenever $\gcd(b, c) = 1$), and distinguishing $W_{(b,c)}, M_{(b,c)}$ on line 101 from larger $B$ on line 107, would remove any edge-case ambiguity.
- **[n3] Deduplication of repeated bases for $W_B$ ([w2-ex-multibase-c-sol.md:8](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w2-ex-multibase-c-sol.md#L8)):**
  Line 8 states that repetitions in $B$ can be removed when taking $M_B$. Noting that deduplicating $B$ also only decreases $W_B$ while preserving $\gcd(B)$ and independent pairs makes "same-base spacing" in §3.1–§3.2 completely unambiguous for repeated-radix inputs.
- **[n4] Redundant $s \to \infty$ hypothesis and prime-power exclusion inside §3.1 ([w2-ex-multibase-c-sol.md:80-81](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w2-ex-multibase-c-sol.md#L80-L81)):**
  Both sequential lemmas only use $s > 0$ with $s/T \to 0$ (requiring $s \to \infty$ is harmless for §3.2 but slightly stronger than needed), and noting inline in item 2 (as done in §4.3 line 156) that $r \not\equiv 0 \pmod d$ precludes $d = p^e$ for large $n$ makes the non-vacuous condition $\rho > 1$ self-contained in §3.1.
