# Referee Audit R1-C1-MultiBaseLimsup-Neon

- **Target note:** [w1-c1-multibase-limsup-astra.md](file:///C:/Users/chaos/MathematicsResearch/notes/phase62/w1-c1-multibase-limsup-astra.md) (SHA-256 `4630aa73d585548ba0e26d773be2c4e329d34aadb1af43d2377c73950a0e543b`, 33,652 bytes, 0 CR bytes)
- **Target verifier:** [phase62_w1_c1_multibase_limsup_astra.py](file:///C:/Users/chaos/MathematicsResearch/scripts/phase62_w1_c1_multibase_limsup_astra.py) (SHA-256 `08f6b1fa8c362b0433ac127da7a96dc7ccd4d36d99d654c9bd35eda9d2d65e7f`, 12,917 bytes, 0 CR bytes)
- **Reviewer:** Gemini 4 Neon (XHigh) — cross-provider referee audit on branch `research/phase-62-classical-digit-distribution`
- **Date:** 2026-12-12
- **Disclaimer:** Cross-provider AI review is not independent human peer review.

---

## Executive Verdict

**Verdict: Accept with minor fixes.**

| Component | Audit Outcome | Summary |
|---|---|---|
| Elementary `limsup` equivalence & explicit constants (§§3–5, zero external inputs) | **Stands — airtight** | All inequalities, rounding boundaries, reversed-prefix indices, `(6, 12)` bound `1/(log 72 * log 2)`, common-horizon passages, setwise/independent tuple extensions, and both converses check out without error. |
| Bugeaud (2012) §5 eq. (5.3) audit finding & repair (§2, §4.2) | **Verified — genuine & airtight** | Independently confirmed against both author and published PDFs of Bugeaud (2012). The `(6, 12)` counterexample genuinely refutes Bugeaud's inference `v_{p_i}(r) >= c n` in the equal-prime-support paragraph, and Astra's true-scale/true-length repair is complete. |
| Schlickewei Subspace Theorem divergence theorem (§§6–7, all irrationals) | **Stands — airtight** | No mathematical gap found. Every hypothesis of Bilu (2008) Theorem 2.3 is satisfied; the compactness/cluster-coalescing step genuinely produces `s`-separated changes feeding (1)–(2); and both degenerate-subspace eliminations (`p`-adic ultrametric with lcm bound in Forward Lemma; Archimedean dominance in Reverse Lemma) hold for **all** irrationals including Liouville numbers. |
| Priority audit vs. Bugeaud (2012) and recent literature (§2, §8) | **Bugeaud (2012) accurate; Major 2026 preprint overlap flagged for §8** | Credit to Bugeaud (2012) and Bugeaud–Kim (2017) is exact. However, an independent search located unpeer-reviewed **December 2026 ResearchGate preprints by Irina Yaroshevskaya** (notably DOI `10.13140/rg.2.2.14607.21924`, 2026-12-03, missed by OpenAlex forward-citation queries because its `referenced_works` list is empty) already claiming Subspace-Theorem superlogarithmic bare digit-change bounds in pairwise coprime bases. Section 8 must be updated to check and clearly distinguish Astra's separated-cluster discrepancy bounds, setwise-coprime handling, non-coprime Reverse Lemma, and Bugeaud (5.3) repair before any submission. |
| Verifier replay & AST audit (§9) | **Pass — bit-exact** | Both `python -I -B` and `python -I -B -O` exit `0` with empty stderr and identical 755-byte stdout (`d86544ff6abf60a18eaf2ec2e55cd94761d18fb23233fa171ef0a241392ce54e`, `PASS 296474 checks`). Pure LF; zero floats, asserts, `try/except`, `eval`/`exec`, randomness, or I/O. |

**Findings count:** `0` Critical, `1` Major (literature/priority positioning in §8), `2` Minor, `3` Nit.

---

## 1. Audit of the Elementary `limsup` Equivalence (§§3–5, Zero External Inputs)

Every step and edge case in §§3–5 was re-derived from scratch and verified:

1. **Fixed-point clearance & disjoint packing (§3, lines 124–185):**
   - For a digit change at $k \ge 1$ ($a_k \ne a_{k+1}$), $u_{k-1} = \{d^{k-1} x\} = 0.a_k a_{k+1}\ldots$ lies outside the interior of the $a_k a_k$ cylinder. The distances from the fixed point $f_a = a/(d-1)$ to the lower and upper edges of the $aa$ cylinder are $a/((d-1)d^2)$ and $(d-1-a)/((d-1)d^2)$, with only the inward edge crossable at $a = 0, d-1$, while every other fixed point $m/(d-1)$ ($m \ne a$) lies at distance $\ge 1/(d(d-1)) > 1/((d-1)d^2)$ from $[a/d, (a+1)/d)$. Thus $\|(d-1) u_{k-1}\| \ge d^{-2}$ (exact, including $d = 2$ and boundary cases).
   - For any interval $[a, c) \subseteq [0, 1)$, its absolute discrepancy equals the positive excess of either $[a, c)$ or its circular complement, so $N(1 - |\text{freq} - (c-a)|)$ equals $\#\{n < N : u_n \notin A\} + N\ell$ for a half-open circular arc $A$ of length $\ell$.
   - When $\ell < d^{-K-2} \le 1/8$: if no consecutive pair $u_m, u_{m+1}$ lies in $A$, pairing $\{0,1\}, \{2,3\}, \dots, \{2\lfloor N/2 \rfloor - 2, 2\lfloor N/2 \rfloor - 1\}$ yields $\ge \lfloor N/2 \rfloor$ points outside $A$. Otherwise, pick $u_m, u_{m+1} \in A$; for any $u_j \in A$, $\|(d-1)u_j\| \le (d-1)\|u_j - u_m\| + \|u_{m+1} - u_m\| \le d\ell$. For $j \in [k-K, k-1]$, $0 \le k-1-j \le K-1$ gives $\|(d-1)u_{k-1}\| \le d^{K-1}\cdot d\ell = d^K \ell < d^{-2}$, contradiction.
   - Because $K \le k \le N$ and selected changes satisfy $k_2 - k_1 \ge K$, the blocks $[k-K, k-1]$ are pairwise disjoint subsets of $\{0, \dots, N-1\}$ of size $K$. Taking the infimum over all $[a, c)$ proves (1) without assuming attainment of the supremum.
   - Setting $K_d = \lfloor \log_d(N/(\log N)^3) \rfloor - 2$ gives $N d^{-K_d - 2} \ge (\log N)^3$ and $K_d \log d = \log N - 3\log\log N + O_d(1)$, proving (2) whenever $\sum_i J_i = O(\log N)$ (or after thinning larger sets to any fixed multiple of $\log N$).
   - The alternating binary burst example (lines 179–184) legitimately shows that $\lceil \log N \rceil$ clustered changes can coexist with $G_2(N) = O(\log N)$, proving that mutual separation is indispensable.

2. **Telescoping approximants & explicit constant (§4, lines 188–225):**
   - Replacing $x$ by $\{x\} \in (0, 1)$ preserves $u_n = \{d^n x\}$ for all $n \ge 0$ (including negative $x$).
   - Formula (3): $(d-1)P_d(S) = a_1 + \sum_{1 \le k \le m_d} (a_{k+1} - a_k) d^{-k}$ and $|x - P_d(S)| \le d^{-m_d - 1} < e^{-S}$ hold identically, including when $a_{m_d + 1} = d - 1$ (carry absorbed by summing the geometric tail).
   - Formula (4): $r_d = (d-1)R + a \equiv a - a_n \not\equiv 0 \pmod d$ is exact.
   - For multiplicatively independent $b, c$, $w_b \ne w_c$ as probability vectors on primes, so each orientation $(d, f)$ has an advantaged prime $p_d$ with $w_d(p_d) > w_f(p_d) \ge 0$ and $\rho_d = 1/w_d(p_d) \ge 1$. With $A = \max(2, \rho_b, \rho_c)$, $\limsup W_{(b,c)} \ge 1/\log A$ implies $\limsup M_{(b,c)} \ge c(b,c) = 1/((\log b + \log c)\log A)$.
   - For $(6, 12)$: $w_6(3) = \log 3/\log 6 > 1/2$ ($3^2 > 6$) and $w_{12}(2) = \log 4/\log 12 > 1/2$ ($4^2 > 12$), giving $\rho_6, \rho_{12} < 2$, hence $A = 2$ and $c(6, 12) = 1/(\log 72 \cdot \log 2)$ (lines 310–312). Verified.

3. **Distinct approximants & common horizon (§4.1, lines 227–263):**
   - Rounding at endpoints is exact: $m_d(S) + 1 \le k \le m_d(2S + H) \iff S < k \log d \le 2S + H$.
   - Denominator lower bound $|P_b(S) - P_c(S)| \ge e^{-2S}/((b-1)(c-1))$ vs. (3) at $2S + H$ with $H = \log(2(b-1)(c-1))$ gives a strict contradiction if neither base changes in $(S, 2S + H]$.
   - Recursion $S_1 = (\log N)^2$, $S_{j+1} = 2S_j + H + (\log N)^2$, stopping at $2S_J + H \le N\min(\log b, \log c)$, guarantees $K_d < k \le N$ in both bases (one common horizon $N$), same-base gaps $> (\log N)^2/\log d > K_d$, and $J = \log N/\log 2 - O(\log\log N)$, yielding $\liminf W_{(b,c)} \ge 1/\log 2$.
   - Setwise coprime tuple extension (lines 245–251): $\gcd_i((b_i - 1) b_i^{n_i}) \mid L := \operatorname{lcm}_i(b_i - 1)$ because every prime misses some $b_i$; hence all $P_{b_i}(S)$ cannot coincide for $e^{-S} < \operatorname{dist}(x, L^{-1}\mathbb{Z})$, yielding $\liminf W_B \ge 1/\log 2$ even for $(6, 10, 15)$.

4. **Coincident approximants & Bugeaud (2012) §5 repair (§4.2, lines 265–313):**
   - **Audit finding on Bugeaud (2012) eq. (5.3) (lines 101–120):** Independently verified against Bugeaud (*Rev. Mat. Iberoam.* 28 (2012), p. 944, and `BasesdiffDEF1.pdf`, p. 15). Bugeaud fixes $(b, b')$, defines $h$ by $h + 1 \le \lambda(2N - n + C - 1) < h + 2$, and asserts from $r(b')^h(b'-1) = r' b^n(b-1)$ that in the equal-prime-support case there is $i \in \{1, 2\}$ with $v_{p_i}(r) \ge cn$. On $(b, b') = (6, 12)$ with $x = \sum_{i \ge 1} 6^{-32\cdot 10^{i-1}}$, $n = n_i$, $N = 2n$, we have $C = 5$, $h = \lfloor \lambda(3n+4)\rfloor - 1 \ge n$, $r = 5P$ with $P \equiv 1 \pmod 6$, and $r' = 11 P \cdot 12^h / 6^n \in \mathbb{Z}$. Both $v_2(r) = 0$ and $v_3(r) = 0$ vanish identically, while the true terminating base-$12$ length is $n$ (not the padded $h$, which would make the reversed prefix begin with trailing zeros and break nonvanishing). The counterexample and diagnosis are 100% solid.
   - **Astra's repair:** Choosing $d \in \{b, c\}$ with larger **true** scale $n\log d \ge m\log f$ (and passing to a fixed orientation on a subsequence) gives $v_p(r_d) \ge e n - m v_p(f) - v_p(f-1) \ge e n(1 - w_f(p)/w_d(p)) - v_p(f-1) \ge e\sigma n$ eventually, with $r_d \not\equiv 0 \pmod d$ (so $d = p^e$ is impossible).
   - **Reversed prefix & indices:** For $R = \sum_{j=0}^{n-1} d_j d^j$ ($d_j = a_{n-j}$), if $d_J = \dots = d_H$ ($1 \le J$, $H = \lfloor t(J+2) \rfloor < n$), then $X := a + (d-1)\sum_{i=0}^{J-1} d_i d^i - d_J d^J$ satisfies $X \equiv a - d_0 \not\equiv 0 \pmod d$, $|X| \le (d-1)d^J < d^{J+1} < d^{J+2}$, and $p^{\min(v_p(r_d), e(H+1))} \mid X$, contradicting $e(H+1)\log p > et(J+2)\log p > (J+2)\log d$ and $v_p(r_d)\log p \ge e\sigma n\log p > (J+2)\log d$. The resulting change $d_j \ne d_{j+1}$ ($J \le j < H$) maps exactly to $a_{n-j-1} \ne a_{n-j}$, i.e., original change $k = n - j - 1 \in [n-H, n-J-1]$.
   - **Common horizon $N = n$:** Keeping $J_i + 2 \le n\min(1/(2t), \sigma/(2\rho_d))$ ensures $H_i \le n/2 < n$, strict valuation inequality $(J_i + 2)\log d \le \frac{1}{2} e\sigma n\log p < e\sigma n\log p$, reflected changes in $[n/2, n-1] \subset [K_d(n), n]$, mutual gaps $\ge \lceil (\log n)^2 \rceil + 1 > K_d(n)$, and $\log n/\log t - O_t(\log\log n)$ base-$d$ selections. Using $R_f(n) \ge 0$ at the single horizon $N = n$ yields $\limsup W_{(b,c)} \ge \limsup (\log d) R_d \ge 1/\log \rho_d$ as $t \downarrow \rho_d$. Extending to any finite tuple $B$ containing $(b, c)$ follows immediately from $M_B \ge M_{(b,c)}$.

5. **Converse constructions (§5, lines 314–351):**
   - Pairwise multiplicative dependence $\iff b_i = a^{s_i}$ for a common primitive integer $a \ge 2$: exact.
   - For $x = \sum_{j \ge 1} a^{-2^{2^j}}$: unbounded digit gaps establish irrationality; grouping $s$ base-$a$ digits gives the exact canonical base-$a^s$ expansion (infinitely many zero blocks rule out carries/all-$(d-1)$ tails); for $K = \lceil \log_d N \rceil$, the first $N$ shifts $u_0, \dots, u_{N-1}$ read grouped digits $1, \dots, N + K - 1$ (covered by $1, \dots, N + K$); each nonzero grouped digit $j$ spoils starts $n \in [j-K, j-1] \cap [0, N-1]$ (at most $K$ starts, including $n = 0$); unspoiled starts lie strictly in $[0, d^{-K})$; hence $G_d(N) \le KV + N d^{-K} \le KV + 1 = O_s(\log N \log\log N)$, forcing $M_B(N) \to 0$.
   - Common-prime collapse $x = \sum p^{-h_j}$ ($h_1 = 4, h_{j+1} = 2^{h_j}$) at $N_j = \lfloor h_{j+1}\log p/(2\log B_*) \rfloor$: exact, yielding $G_{b_i}(N_j) \le h_j + 2 N_j p^{-h_{j+1}/2}$ and $M_B(N_j) \to 0$.

---

## 2. Adversarial Audit of the Schlickewei Subspace Theorem Divergence Proof (§§6–7)

Every effort was made to break §§6–7 (testing against Liouville numbers, clustered changes, shared primes, ties of limiting scales, vanishing sums, non-primitive integer vectors, and boundary positions). **The proof withstands every attack.**

1. **Verification of Bilu (2008) Theorem 2.3 (lines 354–377):**
   - Checked verbatim against [Y. Bilu, *The many faces of the Subspace Theorem*, arXiv:0907.2098, p. 4](https://arxiv.org/pdf/0907.2098#page=4) (Theorem 2.3).
   - Non-primitive integer vectors $Z \in \mathbb{Z}^m \setminus \{0\}$ are explicitly covered: if $Z = k Y$ ($k \in \mathbb{Z}_{>0}$, $Y$ primitive), then $\prod_{v \in \mathcal{S}} |k|_v = \prod_{p \notin \mathcal{S}} |k|_p^{-1} \ge 1$ and $\|kY\|_\infty^{-\epsilon} \le \|Y\|_\infty^{-\epsilon}$, so $Y$ (and hence $Z$) lies in the same finite family of proper rational subspaces.
   - At every place $v \in \mathcal{S}$, the $m \ge 2$ linear forms have integer coefficients and determinant $1$ (identity matrix at $v \ne v_0$; upper-triangular with top row $(1, \dots, 1)$ and diagonal $1$'s at the special place $v_0$), so linear independence holds at every place.
   - Scaling check: if $\Pi(Z) \le \exp(-\eta T + o(T))$ and $\|Z\|_\infty \le \exp(CT + O(1))$ with $\eta, C > 0$, then with $\epsilon = \eta/(2C) > 0$, $\|Z\|_\infty^{-\epsilon} \ge \exp(-\frac{\eta}{2}T - O(1)) > \Pi(Z)$ for all large $T$ (including when $\|Z\|_\infty$ is small, since $\|Z\|_\infty \ge 1$).

2. **Compactness and group-coalescing step (lines 379–393):**
   - If the maximum joint selection across $B$ with same-base spacing $\ge s = o(T)$ in $[T, DT]$ ($D > 2$) has size $< J$, an inclusion-maximal selection covers every mark in each base within radius $s$ (since adding a mark checks only same-base spacing).
   - Passing to a subsequence with fixed center counts and convergent rescaled center positions $\gamma_{i,\ell} \in [1, D]$, then coalescing equal limits in the same base, produces boundedly many nonempty same-base groups $G_g$, each of width $o(T)$, with distinct same-base groups separated by $\gg T$ (hence disjoint for large $T$).
   - Choosing $\alpha \in (1, 2) \subset (1, D)$ outside the finite set of limiting positions ensures no group straddles $U = \alpha T$ eventually, boundary limits $\tau_g = 1$ fall strictly below $U$, and boundary limits $\tau_g = D$ fall strictly above $U$ and inside $(U, DT]$.

3. **Forward Lemma (lines 395–469) — hypothesis, exponent, and subspace elimination check:**
   - **Dimension & forms:** After fixing an independent pair $(b, c)$ with $P_b(U) \ne P_c(U)$ on a further subsequence, $z_0 = L(P_b(U) - P_c(U)) \ne 0$ has denominator dividing $b^{\lfloor U/\log b \rfloor} c^{\lfloor U/\log c \rfloor} \le e^{2U}$, so $|z_0| \ge e^{-2U} = e^{-2\alpha T} > 2L e^{-5T}$ eventually ($\alpha < 2$). Hence at least one group above $U$ exists, so $m \ge 2$ is fixed.
   - **Cluster amplitudes $A_g$:** For each group $g$ of base $d \in \{b, c\}$ above $U$ with last change $k_g = \max g$, $A_g = \pm \frac{L}{d-1}\sum_{j \in g} (a_{j+1}-a_j) d^{k_g - j}$ is an integer. Modulo $d$, the inner sum is $a_{k_g + 1} - a_{k_g} \not\equiv 0 \pmod d$, so $A_g \ne 0$ ALWAYS (even with arbitrarily many changes inside $g$). Since the group width is $o(T)$, $|A_g| \le \frac{L}{d-1} d^{k_g - j_{\min} + 1} = e^{o(T)}$.
   - **Telescoping & $S$-product:** Equation (5) holds with exact rounding ($m_d(U) < j \le m_d(5T) \iff U < j \log d \le 5T$). For $\mathcal{S} = \{\infty\} \cup \{p \mid bc\}$, replacing the first coordinate by the sum at $\infty$:
     - $|z_0 + \sum_g z_g|_\infty < 2L e^{-5T}$ (still valid if $z_0 + \sum_g z_g = 0$; see Nit 3 below).
     - $\prod_{p \in \mathcal{S}_f} |z_0|_p \le \operatorname{denom}(z_0) \le e^{2U}$.
     - For each $g$, $\prod_{v \in \mathcal{S}} |z_g|_v = \prod_{v \in \mathcal{S}} |A_g|_v \cdot 1 \le |A_g| = e^{o(T)}$.
     - Total product: $\Pi(z) \le 2L \exp((-5 + 2\alpha)T + o(T)) \le \exp(-T + o(T))$ since $\alpha < 2$.
   - **Clearing denominators & height:** Multiplying by $\Delta = b^{\lfloor 5T/\log b \rfloor} c^{\lfloor 5T/\log c \rfloor} \le e^{10T}$ leaves $\Pi(Z) = \Pi(z)$ unchanged (since $\operatorname{supp}(\Delta) \subseteq \mathcal{S}_f$), makes $Z \in \mathbb{Z}^m \setminus \{0\}$, and gives $\|Z\|_\infty \le L e^{10T} = e^{10T + O(1)}$ (as $|z_0| \le L$ and $|z_g| \le \frac{L}{d-1}\sum_{j \ge 1}(d-1)d^{-j} \le L$). Thus $\eta = 1$, $C = 10$, $\epsilon = 1/20$ works unconditionally.
   - **Degenerate subspace elimination (no Liouville loophole!):** Suppose $c_0 z_0 + \sum_g c_g z_g = 0$ with fixed $(c_0, (c_g)) \in \mathbb{Q}^m \setminus \{0\}$.
     - Some $c_g \ne 0$ since $z_0 \ne 0$.
     - Pick $g^*$ with $c_{g^*} \ne 0$ maximizing $\tau_g = \lim k_g \log d_g / T > \alpha$. Let $d$ be its base, $f$ the other base, and choose $p$ with $w_d(p) > w_f(p)$ (so $v_p(d) \ge 1$).
     - At $p$: because $A_{g^*} \in \mathbb{Z} \setminus \{0\}$, $0 \le v_p(A_{g^*})\log p \le \log|A_{g^*}| = o(T)$, so $\log|c_{g^*} z_{g^*}|_p = \tau_{g^*} w_d(p) T + o(T)$.
     - Any other same-base group $g$ has $\tau_g < \tau_{g^*}$ strictly (equal same-base limits were coalesced), so $\log|c_g z_g|_p \le \tau_g w_d(p) T + o(T) < \log|c_{g^*} z_{g^*}|_p$.
     - Any other-base group $g$ (even at a tie $\tau_g = \tau_{g^*}$) has $\log|c_g z_g|_p \le \tau_{g^*} w_f(p) T + o(T) < \tau_{g^*} w_d(p) T + o(T)$.
     - For $z_0 = L P_b(U) - L P_c(U)$, the ultrametric inequality (lcm denominator!) gives $\log|c_0 z_0|_p \le U\max(w_b(p), w_c(p)) + O(1) = \alpha w_d(p) T + O(1) < \tau_{g^*} w_d(p) T + o(T)$.
     - By the ultrametric inequality, one unique summand has strictly largest $p$-adic norm, contradicting the vanishing sum.
     - Crucially, **$x$ never enters the linear forms** (only linking $P_b(5T)$ and $P_c(5T)$ via the triangle inequality), so the proof is genuinely immune to Liouville numbers.

4. **Reverse Lemma (lines 470–513) — hypothesis, exponent, and subspace elimination check:**
   - Identity (6), $r_d = (a - d_0) + \sum_{j=1}^{n-1} (d_{j-1} - d_j) d^j + d_{n-1} d^n$, expands back to $a + (d-1)\sum_{j=0}^{n-1} d_j d^j$ identically; nonzero differences at $j$ correspond exactly to base-$d$ digit changes at $k = n - j$.
   - Since $D = 4\rho \ge 4 > 2$ and $DT \le n\min(1, \sigma)/2$, we have $H = \lfloor DT \rfloor \le n/2 < n$ and $H + 1 \le \frac{1}{2}\sigma n + 1 \le \sigma n$ eventually, so $p^{e(H+1)} \mid (z_0 + \sum_g z_g)$.
   - $z_0 \equiv a - d_0 \not\equiv 0 \pmod d$ (so $z_0 \ne 0$) and $|z_0| < d^{U+1}$. Each retained group $g$ above $U$ has $z_g = A_g d^{j_g}$ ($j_g = \min g$), where $A_g \equiv d_{j_g - 1} - d_{j_g} \not\equiv 0 \pmod d$, so $1 \le |A_g| \le e^{o(T)}$.
   - Since $p^{e(H+1)} > d^{4T} > d^{U+1} > |z_0|$, at least one retained group exists ($m \ge 2$).
   - With $\mathcal{S} = \{\infty\} \cup \{q \mid d\}$ and special place $p$: $\Pi(Z) \le d^{U+1} p^{-e(H+1)} \prod_g |A_g| \le \exp((\alpha - 4)(\log d)T + o(T)) \le \exp((-2\log d)T + o(T))$, while $\|Z\|_\infty \le d^{DT+1} = \exp((D\log d)T + O(1))$, so $\epsilon = 1/D > 0$ applies.
   - **Degenerate subspace elimination:** In a fixed nonzero rational relation $c_0 z_0 + \sum_g c_g z_g = 0$, some $c_g \ne 0$ (since $z_0 \ne 0$). Because all groups share the single base $d$ and have strictly distinct limiting positions $\tau_g \in (\alpha, D]$, there is a **unique** group $g^*$ maximizing $\tau_g$ among nonzero terms. Since $|A_{g^*}| \ge 1$, $|c_{g^*} z_{g^*}|_\infty \ge \exp(\tau_{g^*}(\log d)T + o(T))$ exponentially dominates $|c_0 z_0|_\infty \le \exp(\alpha(\log d)T + O(1))$ and every other $|c_g z_g|_\infty = \exp(\tau_g(\log d)T + o(T))$, impossible.

5. **Passage to the limit (§7, lines 514–563):**
   - For $\gcd_i b_i = 1$: the multiplicative-independence graph on $B$ is complete multipartite with $\ge 2$ parts (else a common primitive base divides every $b_i$), hence connected; thus at every large $U$ at least one independent pair has distinct approximants.
   - Windows $[T, 5T]$ with $T = 6^j (\log N)^2$ ($5T \le N\min_i \log b_i$) and spacing $s = 2\log N$ satisfy $s/T \le 2/\log N \to 0$, inter-window gaps $\ge (\log N)^2 > 2\log N > K_d \log d$, indices in $(K_d, N]$, and $\log N/\log 6 - O(\log\log N)$ windows. Selecting exactly $J$ changes per window gives $\sum_i J_i = O_J(\log N)$, so (2) yields $\liminf W_B \ge J/\log 6$ for every $J \ge 1$, hence $W_B \to +\infty$ and $M_B \to +\infty$.
   - For any independent pair in the coincident branch: windows $[T, DT]$ with $T = (D+1)^j (\log n)^2$ ($DT \le n\min(1, \sigma)/2$) and $s = 2\log n/\log d$ satisfy $s/T \to 0$, inter-window gaps $\ge (\log n)^2 > s > K_d(n)$, reflected changes $k = n - j' \in [n/2, n-1]$, and $\log n/\log(D+1) - O(\log\log n)$ windows, yielding $(\log d) R_d(n) \ge J/\log(D+1) - o(1)$ for every $J \ge 1$, hence $\limsup M_B = +\infty$.
   - Sanity check on the common-prime Liouville example $x = \sum 2^{-h_j}$ in $(6, 12)$ confirms the mechanism: $\liminf M_{(6,12)} = 0$ at $N_j \approx h_{j+1}\log 2/(2\log 12)$, while at $N = n_6 = h_j$ the base-$6$ numerator $5 O \cdot 3^{h_j}$ satisfies the Reverse Lemma with $v_3 = h_j$, forcing $R_6(h_j) \to +\infty$.

---

## 3. Primary-Text Priority Audit: Bugeaud (2012) and Related Literature

1. **Bugeaud (2012) primary text verified:**
   - Downloaded in-memory and verified SHA-256 parity with Astra's hashes for both the author PDF (`BasesdiffDEF1.pdf`, `c41466b77811293cb0cb8b929ea3de3d4b4db878bdbd45d7b78119814ed65642`) and the published EMS PDF (*Rev. Mat. Iberoam.* **28** (2012), no. 4, 931–946, `25a78d7c80b0c48107fa254b8ee31177ccc3a181a3803bc81c0341fc46a3cc25`).
   - Confirmed verbatim that Theorem 2.3 (author PDF Theorem 3) and §5 are **purely elementary**, proving only $\mathrm{DC}(n,\xi,b)+\mathrm{DC}(n,\xi,b') \ge c\log n$ with no numerical constant and no Subspace Theorem. Theorems 2.1, 2.2, and 2.4 address entropy via Schmidt games, an explicit rich number, and simple normality in dependent bases via Eggleston's theorem — none give superlogarithmic digit-change bounds.
   - Astra's attribution to Bugeaud (2012) (§2) and Bugeaud–Kim (2017) (§8, *Ann. Inst. Fourier* **67**, no. 5, 2225–2235, Theorem 1.3 on factor complexity) is completely accurate.

2. **Related smooth-integer literature (context for Reverse Lemma):**
   - Bugeaud (2018), *On the digital representation of integers with bounded prime factors* (*Osaka J. Math.* **55**, 315–324, `arXiv:1609.07926`) and Bugeaud–Kaneko (2018), *On the digital representation of smooth numbers* (*Math. Proc. Camb. Phil. Soc.* **164**, 539–549, `arXiv:1704.00432`) apply Schmidt's Subspace Theorem and Matveev/Yu linear forms in logarithms to count nonzero base-$b$ digits of smooth *integers* (fixed prime support), not real irrational expansions or discrepancy; they are worthwhile context for the Reverse Lemma but do not establish Astra's real-orbit theorems.

3. **MAJOR PRIORITY FINDING — December 2026 ResearchGate preprints by Irina Yaroshevskaya:**
   - Independent searches outside OpenAlex's forward citation graph of `W2007777736` surfaced very recent unpeer-reviewed ResearchGate preprints by **Irina Yaroshevskaya**:
     - *Digit Changes in Several Coprime Bases: Above and at the Critical Ratio* (2026-12-03, DOI `10.13140/rg.2.2.14607.21924`; its OpenAlex record has `referenced_works: []`, explaining why Astra's forward-citation query missed it).
     - *Digit Changes at the Critical Ratio* (Dec 2026, ResearchGate) and *Witness Heights for Two Prime-Square Metrics and Digit Changes in Two Bases* (2026-11-29, DOI `10.13140/rg.2.2.30381.73443`).
   - According to the published ResearchGate abstracts (full PDFs not retrieved here):
     - `10.13140/rg.2.2.14607.21924` already claims via the Subspace Theorem that for $s$ **pairwise coprime** bases $p_1, \dots, p_s$, for every $R > s/(s-1)$ and every fixed $K$, all sufficiently late intervals $(Y, RY]$ on the $k\ln\ell$ scale contain $> K$ **bare** digit changes (which implies $\sum \mathrm{DC}_{p_i}(n)/\log n \to +\infty$ for pairwise coprime bases).
     - *Digit Changes at the Critical Ratio* also investigates the golden-ratio / $x^s = x + 1$ thresholds (with effective Matveev and Győry–Yu refinements) and extensions to bases that are not pairwise coprime via the Subspace Theorem.
   - **What appears to remain distinct in Astra's W1-C1 (subject to full-text verification of Yaroshevskaya's preprints):**
     1. **$s$-separated cluster-coalescing Subspace argument $\implies$ extreme discrepancy divergence** $R_d(N) = N(1 - D_N(x; d))/(\log N)^2 \to +\infty$ (not just bare digit-change counts).
     2. **Merely setwise coprime tuples** (e.g., $(6, 10, 15)$ via multipartite connectivity and the ultrametric lcm denominator bound) for $W_B \to +\infty$.
     3. **The Reverse Lemma for non-coprime independent pairs** (e.g., $(6, 12)$) proving $\limsup W_B = +\infty$, together with the **explicit audit finding & repair of Bugeaud (2012) eq. (5.3)**.
     4. **Exact if-and-only-if discrepancy equivalences** with both elementary discrepancy converses ($M_B \to 0$ and $\liminf M_B = 0$).

---

## 4. Independent Verifier Replay & AST Audit (§9)

Executed on Windows AMD64 from the project root:

```powershell
python -I -B scripts/phase62_w1_c1_multibase_limsup_astra.py
python -I -B -O scripts/phase62_w1_c1_multibase_limsup_astra.py
```

| Check | Result |
|---|---|
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` |
| Stderr bytes & SHA-256 (both runs) | `0` bytes / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Stdout bytes & SHA-256 (both runs) | `755` bytes, byte-identical / `d86544ff6abf60a18eaf2ec2e55cd94761d18fb23233fa171ef0a241392ce54e` (exact match to §9) |
| Script SHA-256 & line endings | `08f6b1fa8c362b0433ac127da7a96dc7ccd4d36d99d654c9bd35eda9d2d65e7f` (exact match), `0` CR bytes |
| Note line endings | `0` CR bytes |
| Total checks | `PASS 296474 checks` (`Fibonacci intersections: 4,4,4,4,0,0,0,0`) |
| AST audit | Imports restricted to `Counter`, `Fraction`, `product`, `gcd`, `isqrt`, `lcm`, `sys`. Zero `float` literals, zero `assert`, zero `try/except`, zero `eval`/`exec`/`random`/file/network calls. All 7 `/` divisions (lines 298–312) act on `Fraction` arguments and return exact `Fraction`s. |

Mathematical check of `gap(points, den)` (lines 119–123): for sorted $x_i = t_i/\text{den} \in [0, 1)$, $\min_i (i/N - x_i) \le 0 = F_N(0) - 0$ and $\max_i ((i+1)/N - x_i) > 0 = F_N(1) - 1$, so $N D_N = 1 + \max_i(i/N - x_i) - \min_i(i/N - x_i) = (\max(\text{levels}) + \text{den} - \min(\text{levels}))/\text{den}$, even with tied samples — independently cross-checked on all $5^4 = 625$ ordered grids on lines 139–143.

---

## 5. Classified Findings

### Critical
*None.*

### Major
- **[M1] §8 priority / novelty positioning (`w1-c1-multibase-limsup-astra.md`, lines 565–586):**
  The bounded priority search missed Irina Yaroshevskaya's December 2026 ResearchGate preprints (*Digit Changes in Several Coprime Bases: Above and at the Critical Ratio*, 2026-12-03, DOI `10.13140/rg.2.2.14607.21924`; *Digit Changes at the Critical Ratio*, Dec 2026), which already claim Subspace-Theorem superlogarithmic bare digit-change lower bounds on fixed-ratio windows $(Y, RY]$ in pairwise coprime bases (and study $x^s = x + 1$ and non-pairwise-coprime bases). Before any submission or public novelty claim, retrieve and inspect the full texts of these preprints, cite them in §8 (and optionally Bugeaud 2018 / Bugeaud–Kaneko 2018 for smooth-integer context), and narrow any novelty claim for the bare digit-change corollary in pairwise coprime bases while highlighting Astra's distinct contributions (separated clusters $\to$ extreme discrepancy $R_d(N)$, merely setwise coprime tuples, non-coprime Reverse Lemma for $\limsup$, discrepancy converses, and Bugeaud 2012 eq. (5.3) audit & repair).

### Minor
- **[m1] Repeated bases in $B$ vs. "same-base spacing" (`w1-c1-multibase-limsup-astra.md`, lines 26, 400, 528):**
  Line 26 allows repetitions in $B = (b_1, \dots, b_r)$, whereas the Forward Lemma (line 400) refers to "same-base spacing at least $s$". Clarify that $B$ may be deduplicated without loss of generality (leaving $\gcd_i b_i$, $M_B$, and the independent pairs unchanged, while only decreasing $W_B$) so that "same-base" cannot be misread as allowing duplicate counting of identical bases across indices.
- **[m2] Reverse Lemma prime-power exclusion (`w1-c1-multibase-limsup-astra.md`, lines 472–474):**
  In the Reverse Lemma statement, explicitly note (as done in §4.2 line 280) that (4) ($r_d \not\equiv 0 \pmod d$) precludes $d = p^e$ for large $n$ (so $\rho > 1$ whenever the hypothesis is non-vacuous).

### Nit
- **[n1] Explicit one-line justification of $\|Z\|_\infty \le e^{10T+O(1)}$ and $|z_0| > 2L e^{-5T}$ (`w1-c1-multibase-limsup-astra.md`, lines 427–428, 444–445):**
  Spelling out $|z_0| \ge e^{-2U} = e^{-2\alpha T} > 2L e^{-5T}$ ($\alpha < 2$) and $|z_g| \le \frac{L}{d-1}\sum_{j \ge 1}(d-1)d^{-j} \le L$ makes both bounds immediate without mental reconstruction.
- **[n2] Redundant $s \to \infty$ hypothesis (`w1-c1-multibase-limsup-astra.md`, lines 399, 403, 476):**
  The compactness proof only uses $s > 0$ and $s = o(T)$; requiring $s \to \infty$ is harmless for §7 but strictly stronger than needed.
- **[n3] Vanishing sum $z_0 + \sum_g z_g = 0$ at $5T$ (`w1-c1-multibase-limsup-astra.md`, lines 423–425, 431–446):**
  For a setwise coprime tuple (e.g. $(6, 10, 15)$), $P_b(U) \ne P_c(U)$ does not forbid $P_b(5T) = P_c(5T)$ (so $z_0 + \sum_g z_g = 0$). The proof already handles this seamlessly — $\Pi(Z) = 0 \le \|Z\|_\infty^{-\epsilon}$ and $z_0 + \sum_g z_g = 0$ is directly a proper rational subspace killed by the same ultrametric argument — and adding a brief parenthetical remark would preempt any referee hesitation.
