# Higher-Degree Algebraic Digit-Frequency Theory and Generalized Automatic, Morphic, Kempner–Mahler and 2-Regular Discrepancy Laws

**Phase 43, Wave I — Campaign III, Tracks E & F (`W1-EF-AutomataDiscrepancy-Gemini`)**

**Companion exact zero-float verifier:** [`scripts/phase43_automata_discrepancy_gemini.py`](../../scripts/phase43_automata_discrepancy_gemini.py) (`34,766` reported exact `int`/`Fraction` checks in default run; `35,448` exact checks under `--full-200k`; embedded zero-float AST audit `PASS` with 9 negative controls rejected).

> **Epistemic caveat.** **Cross-provider AI review is not independent human peer review.** Every result in this note carries an explicit, strictly separated evidence label (`Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). Finite certificates verify only the stated finite modular tables, finite cylinder trees, finite polynomial identities, and finite prefix enclosures; all asymptotic, universal, and infinite-family claims rest on the written proofs below. All historical and priority attributions are provisional pending independent human peer review and comprehensive bibliographic search.

---

## Research Header

1. **Exact mathematical targets.**
   - **Track E (E1–E5):** Extend `GF-272`'s quadratic multi-clock algebraic digit-frequency theory to arbitrary **higher-degree** and **mixed-degree** polynomial exponents $Q_i(n) = A_i n^{r_i} + B_i n^{r_i - 1} + \cdots + C_i$ ($r_i \ge 2$); characterize attainable non-multiquadratic algebraic frequency fields, minimal clock counts, and nonconstant-word rationality; advance fixed-function $\phi(-1/2)/d$ finite-order classifications beyond $d \le 50,000$ (resolving `GF-272`'s open problem on composite higher-order witnesses!) and all-degree polynomial Euler operator classifications $P(D)E/d$, $P(D)E^3/d$; and specify engine-ready exact algorithmic decision procedures for Track T (`arithmetic_engine`).
   - **Track F (F1–F5):** Generalize `GF-279`'s Finite-Depth Extremal-Endpoint Principle into an algorithmic decision procedure and prove exact closed-form discrepancies for **Period-Doubling** $\delta_b$, **Mephisto Waltz** $M_b$, **Tribonacci** $\Theta_b$, **Baum–Sweet** $B_b$, and expanded/separated **Sturmian plateau** slopes ($\sqrt{2}-1$ vs $\sqrt{3}-1$); generalize `GF-280`'s rational-scaling commutator dichotomy via a **Universal Fiber-Holonomy Equidistribution Principle** yielding complete parity/cancellation dichotomies for **Rudin–Shapiro** $\rho_b/d$, **Period-Doubling** $\delta_b/d$, and **Mephisto Waltz** $Y_b^{\mathrm{MW}}/d$; extend Phase 42's two-clock binary Kempner–Mahler arbitrary-order construction to **all radices $b \ge 2$** and establish **prime-power primitive-root lifting** $K_{b,c}/p^e$; and extend `GF-277` to **signed, weighted, and undilated Stern clocks** as well as the complete all-modulus classification and digit laws of **Gould's sequence** $g(n) = 2^{s_2(n)}$.
2. **Established inputs.** `GF-272` (quadratic multi-clock algorithm, fixed-argument $\phi(-1/2)/d$ peeling and $d \le 50,000$ scan, falling-factorial Euler operator decision at $d = 3$), `GF-277` (Stern partial-sum all-modulus density law and polynomial-gap digit laws), `GF-278` (Kempner–Mahler polygon theorem, prime dichotomy, two-clock binary arbitrary-order construction), `GF-279` (Finite-Depth Extremal-Endpoint Principle and exact discrepancies of $\tau_b, Y_b, \rho_b, P_b, \Phi_b$), and `GF-280` (Fermat-order rational-scaling dichotomy for $Y_b/d, \tau_b/d$ and $\mathbb{Z}[\omega]$ resolution of $P_2/3$).
3. **Decisive obstructions overcome.**
   - *Higher-degree merging vs splitting:* For $r \ge 3$, completing the $r$-th power leaves nonconstant subleading polynomials of degree $\le r - 2$ whose differences diverge ($\to \infty$) yet remain $o(m^{r-1})$; naive quadratic merging fails and must be replaced by **Subleading Polynomial Splitting** (all sub-clusters contribute to the modular head increment, while only the lexicographically minimal surviving sub-cluster sets the density-one outgoing tail sign).
   - *Linear independence of higher roots:* Real $r$-th roots need not generate Galois extensions over $\mathbb{Q}$, and cyclotomic fields $\mathbb{Q}(\zeta_r)$ can intersect real radical fields quadratically ($\sqrt{2} \in \mathbb{Q}(\zeta_8)$); using standard Kummer theory and cyclotomic ramification inputs, we prove Besicovitch linear independence of real $r$-th roots and unramified Kummer linear disjointness over $\mathbb{Q}(\zeta_r)$ for exact degree $r^k$.
   - *Non-bijective base automata in automatic scaling:* Unlike Thue–Morse (where $F_0, F_1$ are global bijections), Rudin–Shapiro's base automaton is 2-to-1; lifting fiberwise bijections with a lifted seed loop over a $2$-regular base automaton yields a $2$-regular ambient graph whose reachable component is closed under all edge-fiber inverses, and padding forward transport paths to multiples of the squaring-cycle length gives block-diagonal invertible transport of the exact holonomy commutators (determinants $-8x(x^2-1)$ and $\pm 16$).
4. **Evidence classification.**
   - **Paper proof:** Theorems E1.1, E1.2, E2.1, E2.2, E3.1, E3.2 (infinite family & half-period theory), E4.1, E4.2, F1.1–F1.5, F2.1–F2.4, F4.1, F4.2, F5.1, F5.2.
   - **Finite certificate:** All exact zero-float verifications in [`scripts/phase43_automata_discrepancy_gemini.py`](../../scripts/phase43_automata_discrepancy_gemini.py), including the exact order-2 witness $d = 164{,}365 = 5 \times 71 \times 463$ and exhaustive $d \le 200{,}000$ scan, the Euler operator scans at $d \in \{3, 5, 9, 15\}$, all finite cylinder-endpoint trees ($b = 2, 3, 4$) and full depth-40 Sturmian rotation-cut refinements, exhaustive BFS Schreier-graph uniformity checks, exact dyadic prefix enclosures, and direct long-division prefix matches.
   - **External input:** Standard Kummer radical-subgroup correspondence and cyclotomic unramifiedness ($p \nmid r$ unramified in $\mathbb{Q}(\zeta_r)$) in Theorems E1.1 and E2.2(3); Bertrand's postulate (used only for Eisenstein irreducibility of $X^r - r!$ in Theorem E2.2(2)); classical transcendence theorems (Mahler 1929; Ferenczi–Mauduit 1997; Adamczewski–Bugeaud 2007, Thms. 1.1 & 1.3; Büchi–Bruyère in Allouche–Shallit 2003 §14.4) used strictly for transcendence commentary; Bourke–Hitchcock–Vinodchandran (2005, Thm. 5.10) for $\operatorname{Dim}_{FS} = 0$; Reznick (2008) for the non-uniformity of $s(m) \bmod p$ in the collapsed weighted Stern case. All limiting word-frequency, normality-order, and exact discrepancy theorems themselves are self-contained (subject to those standard inputs in E1.1).
   - **Conditional:** None.
   - **Open:** Exact normality orders $\ge 3$ for undilated $\phi(-1/2)/d$ across all $d$; intrinsic digit laws for $E(1/2)^2$ and $E(1/2)^4$; Lebesgue measure and Hausdorff dimension of the binary Sturmian $1/2$-plateau $\mathcal{P}_2$; exact closed-form rational scaling of $\Phi_b/d$ (non-uniform Fibonacci substitution) and $P_b/d$ for general composite $d > 3$; undilated Stern $\frac{1}{d}\sum s(n) b^{-n^k}$ when $\mathrm{ord}_d(b) \nmid 4$ (and odd $k$ when $\mathrm{ord}_d(b) = 4$).

---

# PART I — TRACK E: Higher-Degree Algebraic Digit-Frequency Theory & Fixed-Function Theta / Euler Operators

## 1. Universal Mixed-Degree Multi-Clock Algebraic Digit-Frequency Theory (Track E1)

We extend `GF-272` from quadratic exponents $Q_i(n) = A_i n^2 + B_i n + C_i$ to arbitrary finite rational combinations of **higher-degree** and **mixed-degree** integer-valued polynomial exponents $Q_i(n) = A_i n^{r_i} + B_i n^{r_i-1} + \cdots + C_i$ with degrees $r_i \ge 2$ and leading coefficients $A_i \in \mathbb{Q}_{>0}$.

### Theorem E1.1 (Self-Contained Linear Independence of Real $r$-th Roots — `Paper proof` with standard cyclotomic/Kummer inputs; historical attribution: [Besicovitch (1940)](https://doi.org/10.1112/jlms/s1-15.1.3) / Boreico 2008)

Let $p_1, \dots, p_s$ be distinct primes and $r \ge 2$ an integer, and write $p_j^{1/r} > 0$ for the positive real $r$-th root. Then
$$
\bigl[\mathbb{Q}\bigl(p_1^{1/r}, \dots, p_s^{1/r}\bigr) : \mathbb{Q}\bigr] = r^s.
$$
Consequently, for any positive rational numbers $a_1, \dots, a_G \in \mathbb{Q}_{>0}$ lying in distinct rational $r$-th power classes (i.e., $a_i / a_j \notin (\mathbb{Q}^\times)^r$ for $i \ne j$), the real $r$-th roots $a_1^{-1/r}, \dots, a_G^{-1/r}$ are $\mathbb{Q}$-linearly independent.

**Proof.** We prove the degree identity for all $r \ge 1$ by induction on $s \ge 0$. The base case $s = 0$ is trivial, and for $s = 1$ the polynomial $X^r - p_1$ is Eisenstein at $p_1$, hence irreducible over $\mathbb{Q}$ with $[\mathbb{Q}(p_1^{1/r}) : \mathbb{Q}] = r$. Now fix $s \ge 2$, distinct primes $p_1, \dots, p_{s-1}, p$, and $r \ge 2$; put $K := \mathbb{Q}(p_1^{1/r}, \dots, p_{s-1}^{1/r}) \subset \mathbb{R}$. By the induction hypothesis, $[K : \mathbb{Q}] = r^{s-1}$, so it suffices to show $X^r - p$ is irreducible over $K$.

*Step 1 (Real Capelli reduction).* Suppose $f(X) \in K[X]$ is a monic factor of $X^r - p$ of degree $1 \le d < r$. Its complex roots are $\zeta_1 p^{1/r}, \dots, \zeta_d p^{1/r}$ with $\zeta_i^r = 1$. Its constant term satisfies $(-1)^d f(0) = (\prod_{i=1}^d \zeta_i) p^{d/r} \in K \subset \mathbb{R}$. Since $p^{d/r} > 0$, the root of unity $\prod_{i=1}^d \zeta_i$ must be real ($\pm 1$), hence $p^{d/r} = |f(0)| \in K$. Setting $g := \gcd(d, r) < r$, Bézout's identity $g = ud + vr$ yields $p^{g/r} = (p^{d/r})^u p^v \in K$. Choosing any prime $q \mid (r/g)$ and raising to the integer power $r/(gq)$ gives $p^{1/q} \in K$.

*Step 2 (Exclusion of every odd prime $q \mid r$).* Suppose $p^{1/q} \in K$ with $q \mid r$ odd. Set $L := \mathbb{Q}(\zeta_r)$ and $M := L(p_1^{1/r}, \dots, p_{s-1}^{1/r})$. Since $K \subset M$ and $(p^{1/q})^r = p^{r/q} \in L^\times$, the standard Kummer radical-subgroup correspondence over $L \ni \zeta_r$ (`External input`: Kummer theory) implies $p^{r/q} \in \langle p_1, \dots, p_{s-1} \rangle (L^\times)^r$, so there exist integers $e_1, \dots, e_{s-1}$ and $\alpha \in L^\times$ with
$$
p^{1/q} = \alpha \prod_{j=1}^{s-1} p_j^{e_j / r}.
$$
Because $p^{1/q} > 0$ and each $p_j^{e_j/r} > 0$, we have $\alpha \in L \cap \mathbb{R}_{>0}$. Since $L/\mathbb{Q}$ is abelian, $\mathbb{Q}(\alpha)/\mathbb{Q}$ is Galois and contained in $\mathbb{R}$, while $\alpha^r = p^{r/q}\prod_{j=1}^{s-1} p_j^{-e_j} \in \mathbb{Q}$. Every Galois conjugate $\sigma(\alpha)$ of $\alpha$ is therefore a real $r$-th root of $\alpha^r$, forcing $\sigma(\alpha) = \pm \alpha$, hence $\sigma(\alpha^2) = \alpha^2$ for all $\sigma$ and $u := \alpha^2 \in \mathbb{Q}_{>0}$. Squaring and raising to the $r$-th power gives $p^{2r/q} = u^r \prod_{j=1}^{s-1} p_j^{2e_j}$. Comparing $p$-adic valuations in $\mathbb{Q}$ yields $2r/q = r v_p(u)$, so $2/q = v_p(u) \in \mathbb{Z}$, impossible for odd prime $q$.

*Step 3 (Exclusion of $q = 2$, $s \ge 2$).* Suppose $2 \mid r$ and $\sqrt{p} \in K$. Write $r = 2^a m$ with $m$ odd and $a \ge 1$, and define $F_k := \mathbb{Q}(p_1^{1/(2^k m)}, \dots, p_{s-1}^{1/(2^k m)}) \subset \mathbb{R}$ for $0 \le k \le a$ (so $F_a = K$). By the induction hypothesis on $s - 1 \ge 1$ primes applied to every exponent $2^k m$, we have $[F_k : \mathbb{Q}] = (2^k m)^{s-1}$, hence $[F_{k+1} : F_k] = 2^{s-1}$ for all $0 \le k < a$. Thus each step $F_{k+1}/F_k$ is a multiquadratic Galois extension generated by $\sqrt{\gamma_{k,j}}$ ($\gamma_{k,j} := p_j^{1/(2^k m)} \in F_k$) with independent sign-flip automorphisms $\mathrm{Gal}(F_{k+1}/F_k) \cong (\mathbb{Z}/2\mathbb{Z})^{s-1}$.

For any $k \ge 2$, suppose $\sqrt{p} \in F_k$. Every $\sigma \in \mathrm{Gal}(F_k/F_{k-1})$ sends $\sqrt{p} \mapsto \pm \sqrt{p}$, so $\sqrt{p}$ lies in a single simultaneous eigenspace of $\mathrm{Gal}(F_k/F_{k-1})$: there exist $c \in F_{k-1}^\times$ and $J \subseteq \{1, \dots, s-1\}$ with $\sqrt{p} = c \prod_{j \in J} \sqrt{\gamma_{k-1, j}}$, i.e. $p = c^2 \prod_{j \in J} \gamma_{k-1, j}$. If $J \ne \emptyset$, pick $j_0 \in J$; since $k - 1 \ge 1$, there exists $\tau \in \mathrm{Gal}(F_{k-1}/F_{k-2})$ flipping $\gamma_{k-1, j_0} \mapsto -\gamma_{k-1, j_0}$ and fixing $\gamma_{k-1, j}$ ($j \ne j_0$). Applying $\tau$ gives $p = \tau(c)^2 (-\prod_{j \in J} \gamma_{k-1, j})$, hence $(\tau(c)/c)^2 = -1$, contradicting $\tau(c), c \in F_{k-1} \subset \mathbb{R}$. Thus $J = \emptyset$ and $\sqrt{p} \in F_{k-1}$.

By downward induction from $k = a$ to $k = 1$, $\sqrt{p} \in F_1$. The same eigenspace decomposition on $F_1/F_0$ yields $p = c^2 \prod_{j \in J} p_j^{1/m}$ with $c \in F_0$. Taking the field norm $N_{F_0/\mathbb{Q}}$ (using $[F_0:\mathbb{Q}] = m^{s-1}$ odd and, since $s \ge 2$, $N_{F_0/\mathbb{Q}}(p_j^{1/m}) = p_j^{m^{s-2}}$) gives
$$
p^{m^{s-1}} = \bigl(N_{F_0/\mathbb{Q}}(c)\bigr)^2 \prod_{j \in J} p_j^{m^{s-2}},
$$
whose $p$-adic valuation is odd ($m^{s-1}$) on the left and even ($2 v_p(N_{F_0/\mathbb{Q}}(c))$) on the right, contradiction.

Finally, write each $a_g^{-1} = u_g^r \prod_{j=1}^s p_j^{e_{g,j}}$ with $u_g \in \mathbb{Q}_{>0}$ and $0 \le e_{g,j} < r$. Distinct rational $r$-th power classes give distinct basis monomials $\prod_{j=1}^s p_j^{e_{g,j}/r}$ in the $r^s$-dimensional $\mathbb{Q}$-vector space $\mathbb{Q}(p_1^{1/r}, \dots, p_s^{1/r})$, proving $\mathbb{Q}$-linear independence of $a_1^{-1/r}, \dots, a_G^{-1/r}$. $\square$

---

### Theorem E1.2 (Universal Mixed-Degree Multi-Clock Algebraic Digit-Frequency Theorem — `Paper proof`)

Let $b \ge 2$ be an integer. Take finitely many eventually strictly increasing integer-valued polynomials
$$
Q_i(n) = A_i n^{r_i} + B_i n^{r_i - 1} + \cdots + C_i \qquad (1 \le i \le m,\; r_i \ge 2,\; A_i \in \mathbb{Q}_{>0})
$$
with explicitly given rational quasipolynomial coefficients $c_i(n)$ of bounded common denominator, finitely many specified initial exceptions, and a rational constant term and overall denominator. Clear **every** denominator (including the denominator of any rational constant term, since an unabsorbed rational $c_0$ such as $c_0 = 1/7$ at $d = 1, b = 2$ shifts cylinder cuts and invalidates the $d + 1$ support bound for $d$) and absorb radix-prime factors into a finite base-$b$ shift (divisible by any requested stride) to write
$$
Y = \frac{1}{d}\!\left(A_0 + \sum_{i=1}^m \sum_{n \ge n_0} c_i(n) b^{-Q_i(n)}\right), \qquad A_0 \in \mathbb{Z},\quad \gcd(b, d) = 1.
$$
Let $r_{\min} := \min \{r_i : i \text{ survives exact merging and per-residue cancellation}\}$ be the minimum surviving degree computed **after** cancellation (if all streams cancel identically past the finite cutoff, $Y$ is rational and its word frequencies equal those of the periodic base-$b$ orbit of the total finite head modulo $d$). Then:

1. **Universal Existence and Field Containment:** Every fixed overlapping base-$b$ word frequency (and every frequency along any fixed arithmetic progression of shifts $t = t_0 + hu$) of $Y$ **exists** and is **finitely computable** by exact field arithmetic in the **lowest-degree pure-radical field alone**:
   $$
   K_{\min} := \mathbb{Q}\!\left((A_i / A_j)^{1/r_{\min}} : \deg Q_i = \deg Q_j = r_{\min}\right) \subset \mathbb{R}.
   $$
   No higher-degree radical $(A_i/A_j)^{1/r_\ell}$ ($r_\ell > r_{\min}$) ever enters any word frequency.
2. **Order-by-Order Decidability:** Exact base-$b$ normality of any fixed order $k$ is finitely decidable by exact equality tests on $r_{\min}$-th-power-free radical coordinates, and at coprime denominator $d$ (after absorbing the rational constant term into $A_0 / d$) at most $d + 1$ words of any length $L$ have positive frequency.

**Proof.** We establish the five exact structural steps generalizing `GF-272` §2, highlighting the two genuinely new higher-degree phenomena (**Subleading Polynomial Splitting** and **Cross-Degree Scale-Hierarchy Convolution**).

*Step 1 (Degree partition, $r$-th power alignment, per-residue merging, and Subleading Polynomial Splitting).* Partition indices first by exact degree $r \in \{r_1, \dots, r_s\}$ ($2 \le r_1 < \dots < r_s$), and within each degree $r$ by the rational $r$-th power class of $A_i$. In a single $(r, \text{class})$, write $A_i = \rho s_i^r$ with $\rho \in \mathbb{Z}_{\ge 1}$ $r$-th-power-free and $s_i \in \mathbb{Q}_{>0}$. Clearing denominators $L$ across all $s_i$ and $s_i B_i / (r A_i)$ sets the common integer phase variable $m = L s_i (n + B_i / (r A_i))$, on which every polynomial in the class takes the depressed form
$$
Q_i(n) = a m^r + P_i(m) + \gamma_i, \qquad a := \frac{\rho}{L^r},\quad P_i(m) := \sum_{k=1}^{r-2} \beta_{i, k} m^k,\quad \gamma_i \in \mathbb{Q}.
$$
Take a common residue period $P_{\mathrm{res}}$ in the integer argument $m$ divisible by all activity strides $L s_i$, all coefficient-quasipolynomial periods, and (for each stream) the period induced by polynomial denominators and the target moduli $d$ and $o := \mathrm{ord}_d(b)$. For each residue class $m \bmod P_{\mathrm{res}}$:
- Restrict to the streams **active on that residue class**, and group them by identical nonconstant subleading polynomial $P^{(u)}(m)$ (for $r = 2$, $P_i \equiv 0$ identically as in `GF-272`; for **$r \ge 3$**, distinct polynomials in the same $r$-th power class can carry distinct nonconstant $P^{(u)}(m)$).
- Within each $(m \bmod P_{\mathrm{res}}, P^{(u)})$ cluster, pairwise offsets $\gamma_i - \gamma_j$ are fixed integers; merge them exactly at $\gamma^{(u)} = \max_i \gamma_i$ into a single combined term at $e^{(u)}(m) = a m^r + P^{(u)}(m) + \gamma^{(u)}$ with merged polynomial coefficient $C^{(u)}(m) = \sum_i c_i(n_i(m)) b^{\gamma^{(u)} - \gamma_i}$, and test $C^{(u)}(m)$ for **identical vanishing** on that residue class, dropping identically zero clusters.
- Choose an effective cutoff $m_{\mathrm{base}}$ (aligned to a multiple of $P_{\mathrm{res}}$) strictly beyond every initial threshold $L s_i(n_{0,i} + B_i/(r A_i))$, every real root of every surviving coefficient polynomial $C^{(u)}(m)$, and every real root of every pairwise difference $P^{(u)}(m) - P^{(v)}(m)$ (via Cauchy's rational root bound).
- **Pre-cutoff finite head preservation:** Accumulate **all** terms with $m < m_{\mathrm{base}}$ into the finite head $A_0 \bmod d$ **before** discarding any group—even if every residue class of that group cancels identically for $m \ge m_{\mathrm{base}}$ (for instance, opposite cubic streams starting at $n_0 = 1$ and $n_0 = 2$ leave a nonzero finite head $b^{-1}$ whose modular residue shifts the surviving clock heads!).
- Discard groups with no surviving residue class for $m \ge m_{\mathrm{base}}$; if **no** group survives, $Y$ equals a rational number $A_{\mathrm{tot}}/d$ and the theorem reduces to the periodic base-$b$ orbit of $A_{\mathrm{tot}} \bmod d$. Otherwise set $r_{\min}$ to the minimum degree among **surviving** groups.
- For each surviving residue class $m \ge m_{\mathrm{base}}$, the surviving clusters are strictly ordered lexicographically by leading nonzero coefficient of $P^{(u)}(m)$ (from $k = r - 2$ down to $k = 1$), so $e^{(1)}(m) < e^{(2)}(m) < \dots < e^{(s)}(m)$. Because consecutive gaps satisfy $e^{(s)}(m) - e^{(1)}(m) = O(m^{r-2})$ and $\sum_{m \le M} (e^{(s)}(m) - e^{(1)}(m)) = O(M^{r-1}) = O(T^{1 - 1/r}) = o(T)$, the inner band $[e^{(1)}(m), e^{(s)}(m))$ has **asymptotic density zero**. On the density-one complement $[e^{(s)}(m), e^{(1)}(m'))$ (where $m' > m$ is the next active index in the group):
  - all $s$ surviving sub-clusters at $m$ have already occurred, so the modular head increment across $m$ is the **sum** $\sum_{u=1}^s C^{(u)}(m) b^{-e^{(u)}(m)} \bmod d$ (not merged across distinct $u$);
  - the next future event is $e^{(1)}(m')$, whose gap to $e^{(2)}(m')$ diverges at rate $\Theta((m')^d) \ge \Theta(m') = \Theta(t^{1/r}) \gg \log t$, so **only the minimal surviving sub-cluster $e^{(1)}(m')$** determines the eventual tail sign facing the gap.

*Step 2 (Exact closing periods).* With $o := \mathrm{ord}_d(b)$ ($o = 1$ at $d = 1$), the active flags, signs, polynomial residues mod $d$, and exponents $e^{(u)}(m) \bmod o$ repeat with forcing period $P$ (a multiple of $P_{\mathrm{res}}$); if the net head drift modulo $d$ across $P$ steps is $C$, then $T := P d / \gcd(d, C)$ closes both the row data and the head residue modulo $d$. Each surviving group $(r, g)$ thus yields a finite periodic list of active intervals of integer widths $\Delta_{r, g}$ (summing to $T_{r, g}$), heads $H_{r, g} \bmod d$, and outgoing signs $\sigma_{r, g} \in \{+1, -1\}$.

*Step 3 (Cross-degree joint equidistribution on the full product torus).* Associate to each surviving group $(r_\ell, g)$ the phase coordinate $x_{\ell, g}(t) := (t / a_{\ell, g})^{1/r_\ell} \bmod T_{\ell, g}$. We prove that along any fixed arithmetic progression $t = t_0 + h u$, the full phase vector across **all** surviving degrees $r_1 < \dots < r_s$ and all groups is jointly uniformly distributed on $\prod_{\ell, g} (\mathbb{R} / T_{\ell, g}\mathbb{Z})$. Consider any nontrivial character $\exp(2\pi i \phi(t))$ where
$$
\phi(t) := \sum_{\ell=1}^s \lambda_\ell t^{1/r_\ell}, \qquad \lambda_\ell := \sum_{g \in G_\ell} \frac{k_{\ell, g}}{T_{\ell, g} a_{\ell, g}^{1/r_\ell}}.
$$
Since not all integer frequencies $k_{\ell, g}$ vanish, Theorem E1.1 guarantees that for every degree $\ell$ carrying a nonzero frequency tuple, $\lambda_\ell \ne 0$. Let $\ell_0 \in \{1, \dots, s\}$ be the **smallest** index with $\lambda_{\ell_0} \ne 0$ (corresponding to the largest exponent $1/r_{\ell_0}$). Then as $t \to \infty$,
$$
\phi'(t) = \begin{cases}
\dfrac{\lambda_{\ell_0}}{r_{\ell_0}} t^{1/r_{\ell_0} - 1}\!\left(1 + O\bigl(t^{1/r_{\ell_0 + 1} - 1/r_{\ell_0}}\bigr)\right) & (\ell_0 < s), \\[8pt]
\dfrac{\lambda_s}{r_s} t^{1/r_s - 1} & (\ell_0 = s),
\end{cases}
\qquad \phi''(t) = O\bigl(t^{1/r_{\ell_0} - 2}\bigr),
$$
so $\phi'(t)$ is eventually nonzero and monotone. Comparing the discrete sum $\sum_{u = u_*}^N e^{2\pi i \phi(t_0 + hu)}$ with the integral $\int_{u_*}^N e^{2\pi i \phi(t_0 + hu)}\,du$ gives discretization error $O(1 + \int_{u_*}^N |\phi'(t_0 + hu)|\,du) = O_\phi(N^{1/r_{\ell_0}})$. Writing $e^{2\pi i \phi} = \frac{1}{2\pi i h \phi'} \frac{d}{du} e^{2\pi i \phi}$ and integrating by parts once bounds the integral by
$$
O_\phi\!\left(\frac{1}{|\phi'(t_0 + hN)|} + \int_{u_*}^N \frac{|\phi''(t_0 + hu)|}{\phi'(t_0 + hu)^2}\,du\right) = O_\phi\bigl(N^{1 - 1/r_{\ell_0}}\bigr).
$$
Since $r_{\ell_0} \ge 2$, both $N^{1/r_{\ell_0}}$ and $N^{1 - 1/r_{\ell_0}}$ are $o(N)$. Weyl's criterion establishes joint Haar equidistribution across all degrees and groups simultaneously.

*Step 4 (Scale-hierarchy dominance and waiting-time polyhedral volumes).* For any higher-degree group ($r_\ell > r_{\min}$), the number of events up to shift $T$ is $O(T^{1/r_\ell})$. Around each such event, the window of shifts where that event is closer than the next degree-$r_{\min}$ event (or within distance $O(T^{1 - 1/r_{\min}})$ of it) has length $O(T^{1 - 1/r_{\min}})$. The total count of such shifts up to $T$ is therefore
$$
O\bigl(T^{1/r_\ell} \cdot T^{1 - 1/r_{\min}}\bigr) = O\bigl(T^{1 - (1/r_{\min} - 1/r_\ell)}\bigr) = o(T).
$$
Consequently, on a density-one set of shifts, **no higher-degree clock ($r_\ell > r_{\min}$) ever wins the next-event sign race**. Each higher-degree group $(r_\ell, g)$ contributes exclusively its **purely rational** closing-cycle head law $\mu_{\ell, g}(h) = \sum_{H = h} \Delta / T \in \mathbb{Q}$ on $\mathbb{Z}/d\mathbb{Z}$, convolved independently with the total finite initial head (including pre-cutoff heads of any cancelled groups) and with the degree-$r_{\min}$ box head.

Within a degree-$r_{\min}$ phase box (interval widths $\Delta_g$, remaining phase distances $\delta_g \in (0, \Delta_g)$), the digit distance to group $g$'s next minimal sub-cluster event $e_g^{(1)}$ is
$$
e_g^{(1)} - t = a_g \left(\left(\frac{t}{a_g}\right)^{1/r_{\min}} + \delta_g\right)^{r_{\min}} - t + O\bigl(t^{1 - 2/r_{\min}}\bigr) = r_{\min}\, t^{1 - 1/r_{\min}}\, a_g^{1/r_{\min}} \delta_g + O\bigl(t^{1 - 2/r_{\min}}\bigr).
$$
Because $t^{1 - 2/r_{\min}} = o(t^{1 - 1/r_{\min}})$, away from $\varepsilon$-strips around box faces and ties $a_g^{1/r_{\min}} \delta_g = a_h^{1/r_{\min}} \delta_h$ (whose Haar measure and hence upper density vanish as $\varepsilon \downarrow 0$ by Step 3), the winning group minimizes $W_g u_g$ where $u_g = \delta_g / \Delta_g \sim \mathrm{Unif}(0, 1)$ independently and $W_g := a_g^{1/r_{\min}} \Delta_g$. With $w := \min_g W_g$ (selected purely rationally by comparing $W_g^{r_{\min}} = a_g \Delta_g^{r_{\min}} \in \mathbb{Q}_{>0}$), the exact conditional winning probability of group $i$ depends only on ratios $w / W_j$ and equals
$$
\pi_i = \frac{w}{W_i} \int_0^1 \prod_{j \ne i} \left(1 - \frac{w}{W_j} z\right)\,dz \in K_{\min}.
$$
Outside the $\varepsilon$-strips and the $o(T)$ higher-degree racing windows, the winning event $e_{i^*}^{(1)}(m')$ lies at distance $\gg_\varepsilon t^{1 - 1/r_{\min}}$ from $t$ and is separated from every **competing group** by $\gg_\varepsilon t^{1 - 1/r_{\min}}$; within the winning group itself, any same-phase runner-up sub-cluster $e_{i^*}^{(2)}(m')$ (as in $n^r, n^r + n$) is separated from $e_{i^*}^{(1)}(m')$ by at least $\Theta(t^{1/r_{\min}})$. Since $\Theta(t^{1/r_{\min}}) \gg \log t$ while all coefficients grow at most polynomially in $m' = \Theta(t^{1/r_{\min}})$, the relative contribution of all subsequent events (both same-phase and later) vanishes uniformly against the first surviving nonzero coefficient, isolating the carry at both zero and interior sites.

*Step 5 (Word reading).* For each clock class $t \bmod o$, each degree-$r_{\min}$ box, and each convolved higher-degree/initial head residue $h_{\mathrm{hi}}$, let $v = b^t (H_{\min} + h_{\mathrm{hi}}) \bmod d$. If $v \ne 0$, the interior site $v/d$ stays a fixed positive distance from all $b^{-L}$-cylinder cuts (since $\gcd(b, d) = 1$), so the entire rational weight lands on the word $\lfloor b^L v / d \rfloor$. If $v = 0$, the winning probabilities $\pi_i$ with $\sigma_i = +1$ deposit mass at $0^L$ and those with $\sigma_i = -1$ deposit mass at $(b-1)^L$. Letting $\varepsilon \downarrow 0$ completes the proof. $\square$

---

## 2. Attainable Algebraic Degrees, Minimal Clock Counts, and Nonconstant-Word Rationality (Track E2)

### Theorem E2.1 (Structural Rationality and Single-Class Collapse — `Paper proof`)

Under the hypotheses of Theorem E1.2:
1. Every word outside the two extreme constant words $w \notin \{0^L, (b-1)^L\}$ (including interior repeated digits $c^L$ for $1 \le c \le b - 2$) has **purely rational** frequency $f_w(Y; b) \in \mathbb{Q}$. Only $0^L$ and $(b-1)^L$ can lie in $K_{\min} \setminus \mathbb{Q}$.
2. If the lowest surviving degree $r_{\min}$ contains **at most one** rational $r_{\min}$-th power class of leading coefficients (even if higher degrees $r > r_{\min}$ contain arbitrarily many independent radical classes!), then **every** word frequency of $Y$ is **rational** ($K_{\min} = \mathbb{Q}$).
3. To realize any irrational algebraic digit frequency of degree $D \ge 2$ via polynomial clocks, the **minimal clock count is $2$** (a single clock has only one $r_{\min}$-th power class, hence purely rational frequencies).

**Proof.** Immediate from Theorem E1.2: interior sites $v/d$ ($1 \le v < d$) receive only rational box/convolution weights $\prod \Delta / T \in \mathbb{Q}$, while only $v = 0$ invokes the waiting probabilities $\pi_i \in K_{\min}$, which deposit mass exclusively on $0^L$ and $(b-1)^L$. When $r_{\min}$ has only one $r_{\min}$-th power class, $K_{\min} = \mathbb{Q}$. $\square$

### Theorem E2.2 (Realization of Every Integer Algebraic Degree $D \ge 2$ and Power Spectra $r^k$ — `Paper proof` + `Finite certificate`)

Write $S_a^{(r)}(q) := \sum_{n \ge 1} q^{a n^r}$ for integers $a \ge 1, r \ge 2$, evaluated at $q = 1/b$ ($b \ge 2$). (Degree $D = 1$, i.e. rational frequencies, is realized elementarily by any single clock $S_1^{(r)}(1/b)$.)
1. **Every integer algebraic degree $D \ge 2$ at minimal clock count $2$:** For every integer $r \ge 2$ and every base $b \ge 2$, the two-clock series $Y_r := -S_1^{(r)}(1/b) + S_2^{(r)}(1/b)$ has exact maximal-digit frequency (and exact frequency of $(b-1)^L$ for all $L \ge 1$)
   $$
   f_{(b-1)^L}(Y_r;\; b) = 1 - \frac{1}{2 \cdot 2^{1/r}} = 1 - 2^{-(1 + 1/r)},
   $$
   whose minimal polynomial is a scalar multiple of $2^{r+1}(1 - x)^r - 1 = 0$, of **exact algebraic degree $r$** over $\mathbb{Q}$. In particular, at $r = 3$, $-S_1^{(3)}(1/2) + S_2^{(3)}(1/2)$ attains the **cubic** (non-multiquadratic!) binary $1$-frequency $1 - \frac{1}{4}\sqrt[3]{4}$, breaking `GF-272`'s multiquadratic $2^k$-degree ceiling.
2. **Classical $r$-simplex figurate family (`External input`: Bertrand's postulate for irreducibility):** For every $r \ge 2$ and $b \ge 2$, the difference of $r$-simplex figurate and $r$-th-power series
   $$
   F_r(1/b) := \sum_{n=1}^\infty b^{-\binom{n + r - 1}{r}} - \sum_{n=1}^\infty b^{-n^r}
   $$
   has exact frequency $f_{(b-1)^L}(F_r(1/b); b) = \frac{1}{2 (r!)^{1/r}}$ of **exact algebraic degree $r$** (at $r = 3$, tetrahedral minus cubic gives $\frac{1}{2\sqrt[3]{6}}$).
3. **Unbounded non-multiquadratic power degrees $r^k$ (prime-power degrees $p^k$ when $r = p$ is prime):** For any integer $r \ge 2$ and any $k \ge 1$ distinct primes $p_1, \dots, p_k$ with $p_j \nmid r$, the $(k + 1)$-clock series $-S_1^{(r)}(1/b) + \sum_{j=1}^k S_{p_j}^{(r)}(1/b)$ has exact maximal-digit frequency
   $$
   W_{r; p_1, \dots, p_k} := \int_0^1 \prod_{j=1}^k \left(1 - p_j^{-1/r} z\right)\,dz = \sum_{J \subseteq \{1, \dots, k\}} \frac{(-1)^{|J|}}{|J| + 1} \prod_{j \in J} p_j^{-1/r}
   $$
   of **exact algebraic degree $r^k$** over $\mathbb{Q}$ (generating the full pure-radical field $\mathbb{Q}(p_1^{1/r}, \dots, p_k^{1/r})$).

**Proof.**
*(1)* By Theorem E1.2 at $d = 1$, $W_1 = 1 < 2^{1/r} = W_2$, so $\pi_1 = \int_0^1 (1 - 2^{-1/r} z)\,dz = 1 - \frac{1}{2} 2^{-1/r}$. Since $X^r - 2$ is irreducible over $\mathbb{Q}$ by Eisenstein at $2$ and $2^{1/r} = \frac{1}{2(1 - f)}$, we have $[\mathbb{Q}(f) : \mathbb{Q}] = r$.

*(2)* Since $\binom{n+r-1}{r} = \frac{1}{r!} n^r + \dots$, we have $W_1 = (r!)^{-1/r} < 1 = W_2$, so the negative stream wins with probability $\frac{W_1}{W_2}\int_0^1 (1 - z)\,dz = \frac{1}{2(r!)^{1/r}}$. By Bertrand's postulate, there exists a prime $p \in (r/2, r]$ (including $p = 2$ at $r = 2$), which satisfies $v_p(r!) = 1$; Eisenstein at $p$ implies $X^r - r!$ is irreducible over $\mathbb{Q}$, giving exact degree $r$.

*(3)* Put $K := \mathbb{Q}(p_1^{1/r}, \dots, p_k^{1/r})$ and $L := \mathbb{Q}(\zeta_r)$. By standard cyclotomic ramification theory (`External input`), because $p_j \nmid r$, every prime $p_j$ is **unramified** in $L$: for any prime ideal $\mathfrak{P} \subset \mathcal{O}_L$ lying above $p_{j_0}$, $v_{\mathfrak{P}}(p_{j_0}) = 1$. Hence $\prod_{j=1}^k p_j^{e_j} = \alpha^r$ ($\alpha \in L^\times$, $0 \le e_j < r$) forces $r \mid e_{j_0}$ for every $j_0$, so $e_1 = \dots = e_k = 0$. By Kummer theory over $L$ (`External input`), $[KL : L] = r^k = [K : \mathbb{Q}]$, meaning $K$ and $L$ are linearly disjoint over $\mathbb{Q}$ and the $r^k$ monomials $\prod_{j=1}^k p_j^{-e_j/r}$ ($0 \le e_j < r$) are **$L$-linearly independent**. Every $\mathbf{a} = (a_1, \dots, a_k) \in (\mathbb{Z}/r\mathbb{Z})^k$ induces an embedding $\sigma_{\mathbf{a}} : K \hookrightarrow KL$ sending $p_j^{-1/r} \mapsto \zeta_r^{a_j} p_j^{-1/r}$. If $\sigma_{\mathbf{a}}(W) = W$, equating the singleton coefficient of $p_j^{-1/r}$ via $L$-linear independence yields $-\frac{1}{2}\zeta_r^{a_j} = -\frac{1}{2}$, hence $a_j \equiv 0 \pmod r$ for all $j$. Thus all $r^k$ conjugates of $W$ are distinct, proving $[\mathbb{Q}(W) : \mathbb{Q}] = r^k$. $\square$

**Worked exact examples (`Paper proof` + `Finite certificate` in `verify_track_e1_e2_higher_degree`, 1,608 checks):**
- *Cubic with denominator $d = 3$:* For $\frac{1}{3}(-S_1^{(3)}(1/2) + S_2^{(3)}(1/2))$, the positive $2n^3$ clock increments by $1 \pmod 3$ in every row, so its head is uniform independently of the sign race, yielding
  $$
  f_{00} = \frac{\sqrt[3]{4}}{12}, \qquad f_{01} = f_{10} = \frac{1}{3}, \qquad f_{11} = \frac{1}{3} - \frac{\sqrt[3]{4}}{12}
  $$
  (rational nonconstant words, cubic irrational constant words).
- *Degree $3^2 = 9$ non-multiquadratic:* For $-S_1^{(3)} + S_2^{(3)} + S_5^{(3)}$, $f_1 = 1 - \frac{1}{2} 2^{-1/3} - \frac{1}{2} 5^{-1/3} + \frac{1}{3} 10^{-1/3}$ (exact degree $9$).
- *Mixed-degree rational head convolution:* Comparing $Y_{\mathrm{quad}} = \frac{1}{3}(-S_1^{(2)} + 3 S_2^{(2)})$ against $Y_{\mathrm{mix}} = \frac{1}{3}(-S_1^{(2)} + 3 S_2^{(2)} + S_2^{(3)})$: adding the cubic clock $S_2^{(3)}$ shifts $\Pr(H = 0)$ from $\frac{1}{2}$ to $\frac{1}{3}$, moving $f_{01} = f_{10}$ from $\frac{1}{4}$ to $\frac{1}{3}$ and $f_{11}$ from $\frac{1}{2} - \frac{\sqrt{2}}{8}$ to $\frac{1}{3} - \frac{\sqrt{2}}{12}$ while remaining strictly inside $\mathbb{Q}(\sqrt{2})$ (zero cube-root contamination).
- *Subleading polynomial splitting:* For $Y_{\mathrm{split}} = \frac{1}{3}\sum_{n \ge 1}(2^{-n^3} - 2^{-(n^3 + n)})$, both streams share leading term $n^3$, yet modulo $3$ their difference adds $+1$ for odd $n$ and $0$ for even $n$ (head cycle $1, 1, 2, 2, 0, 0$) with positive density-one tail sign from $n^3$, yielding exact rational 2-bit frequencies $(1/3, 1/3, 1/3, 0)$ (corroborated across 405 guarded exact binary prefix shifts on a 512-bit dyadic enclosure).
- *Cancelled-head and all-cancelled regression checks:* For $\frac{1}{3}(\sum_{n \ge 1} 2^{-n^3} - \sum_{n \ge 2} 2^{-n^3} + \sum_{n \ge 1} 2^{-n^2})$, the opposite cubics cancel for $n \ge 2$ while leaving the finite head $2^{-1} \equiv 2 \pmod 3$, shifting the squared clock's heads $\{2, 0\}$ to $\{1, 2\}$ and yielding exact 2-bit law $(0, 1/2, 1/2, 0)$ (certified both algebraically and on 512 exact binary bits). Opposite quadratic clocks plus $-S_1^{(3)} + S_2^{(3)}$ recompute $r_{\min} = 3$ after cancellation, and all-cancelled streams return the exact rational periodic orbit.

---

## 3. Fixed-Function $\phi(-1/2)/d$ Breakthrough and All-Degree Polynomial Euler Operators (Tracks E3 & E4)

### Theorem E3.1 (Half-Period Forcing, Sharpened Order-$k$ Valuation Floor, and Universal Exponent-Cap Peeling — `Paper proof`)

Consider the undilated Jacobi theta quotient $\phi(-1/2)/d$ for odd $d \ge 1$, where $o := \mathrm{ord}_d(2)$ and increments are $u_n = 2(-1)^n 2^{-n^2} \bmod d$.
1. **Half-period forcing & sharpened valuation bound:** Whenever $4 \mid o$, $P_{\mathrm{half}} := o/2$ is the **least** increment period ($u_{n + o/2} \equiv u_n \pmod d$ for all $n \in \mathbb{Z}$, while comparing the period equation at consecutive indices forces $o \mid 2P$). Combining `GF-272` §1's odd- and twice-odd-order exclusions ($4 \mid o$) with the $2$-adic valuation $2 v_2(o) - 1$ of the closed site table (since an odd drift repetition adds no factor of $2$), any irreducible peeled core $d'$ realizing binary normality order $k \ge 2$ satisfies
   $$
   v_2(\mathrm{ord}_{d'}(2)) \ge \max\!\left(2,\; \left\lceil \frac{k + 1}{2} \right\rceil\right).
   $$
   In particular, **no denominator with $v_2(\mathrm{ord}_d(2)) = 2$** (including every composite built from $\{5, 13, 29, 37, 41, 53, 61, \dots\}$ and arbitrary odd-order primes) can ever attain binary normality order $4$.
2. **Acyclic DAG peeling & Universal Exponent-Cap Peeling:** Let $p \ge 5$ be an even-order prime with $p^a \parallel d$ ($a \ge 1$), let $o_{p^a} = \mathrm{ord}_{p^a}(2)$, let $o' = \mathrm{ord}_{d/p^a}(2)$, and let $w_p := v_p(2^{\mathrm{ord}_p(2)} - 1) \ge 1$ be the Wieferich valuation of $p$. Whenever
   $$
   v_p(o_{p^a}) \ge v_p(o') \qquad \bigl(\text{equivalently, } a \ge w_p + v_p(o') \text{ with } a \ge 2 \text{ or } v_p(o') = 0\bigr),
   $$
   the block-repetition count of $L_{a-1} := \mathrm{ord}_p(2) p^{a-1}$ over $\mathrm{lcm}(L_{a-1}, P_{\mathrm{other}})$ is coprime to $p$, so the drift $C$ has exact valuation $v_p(C) = a - 1$, and drift reduction strictly peels $p^a \to p^{a-1}$ (descending to $\gcd(d, C)$) while preserving exact normality order at every order $k \ge 1$. In particular:
   - Every prime $p \ge 5$ of even order having no directed path to an odd-order prime in the order-divisibility DAG ($p \to q$ iff $p \mid \mathrm{ord}_{q^{e_q}}(2)$) peels completely.
   - Every non-Wieferich even-order prime $p \ge 5$ ($w_p = 1$) peels down to exponent at most $v_p(o')$, where the exponent cap depends on the remaining primes in the denominator.
   - **Order-preserving insertion criterion:** An insertion $d_0 \mapsto M d_0$ preserves exact normality order whenever successive eligible peels under this criterion reduce $M d_0$ back to the given core $d_0$. *(Warning against unrestricted insertions: inserting a prime that becomes blocked by an existing factor of $d_0$ can strictly increase the normality order! Indeed, $d_0 = 71 \cdot 463 = 32{,}873$ has odd order $1{,}155$ and exact binary order $1$, whereas inserting the blocked prime $p = 5$ — since $5 \mid \mathrm{ord}_{71}(2) = 35$ — jumps to $5 d_0 = 164{,}365$ of exact binary order $2$ in Theorem E3.2.)*

**Proof.**
*(1)* Write $o = 4m$. Then $o/2 = 2m$ is even, so $(-1)^{n + 2m} = (-1)^n$, and $(n + 2m)^2 = n^2 + 4mn + 4m^2 \equiv n^2 \pmod{4m}$, giving $u_{n + o/2} \equiv u_n \pmod d$. Conversely, if $u_{n + P} \equiv u_n \pmod d$ for all $n$, comparing the relation at $n$ and $n + 1$ forces $2^{2P} \equiv 1 \pmod d$, so $o \mid 2P$ and $P_{\mathrm{half}} = o/2$ is minimal. Since $4 \mid o$ is already forced for order $k \ge 2$ (`GF-272` §1) and closing by an odd divisor of $d$ preserves $v_2(P_{\mathrm{half}}) = v_2(o) - 1$, the table size $P_{\mathrm{half}} \cdot o \cdot (\text{odd})$ has exact $2$-adic valuation $2 v_2(o) - 1$; uniform $2^k$-bin division requires $2 v_2(o) - 1 \ge k$, giving $v_2(o) \ge \max(2, \lceil (k+1)/2 \rceil)$.

*(2)* At $p^a$, `GF-272` §1 proved that the local drift over $L_{a-1} = \mathrm{ord}_p(2) p^{a-1}$ rows has exact $p$-adic valuation $a - 1$. Over the common period $P_{\mathrm{blk}} := \mathrm{lcm}(L_{a-1}, P_{\mathrm{other}})$, the repetition count of the $L_{a-1}$-block has $p$-adic valuation $\max(0, v_p(o') - (a - 1))$ (whereas $\max(0, v_p(o') - v_p(o_{p^a}))$ is the repetition valuation of the actual local order $o_{p^a} = \mathrm{ord}_p(2) p^{\max(0, a - w_p)}$). Because $w_p \ge 1$ implies $v_p(o_{p^a}) \le a - 1$, the sufficient hypothesis $v_p(o_{p^a}) \ge v_p(o')$ forces $a - 1 \ge v_p(o')$, so **both** repetition valuations vanish! Thus $v_p(C) = a - 1$, descending to $\gcd(d, C) \mid (d/p)$. Drift reduction averages all lifts uniformly, carries the zero-row orientation through each lift, and multiplies residues by the lift count (permuting the dyadic grid classes), preserving every exact normality order $k \ge 1$ identically. $\square$

### Theorem E3.2 (Resolution of `GF-272`'s Open Problem: Minimal Order-2 Denominator $d = 164{,}365$ and Infinite Order-2 Family for Undilated $\phi(-1/2)/d$ — `Paper proof` + `Finite certificate`)

For the fixed undilated Jacobi theta quotient $\phi(-1/2)/d$:
1. **Exact minimal order-2 denominator (`Finite certificate` + `Paper proof`):** Across **all** positive integers $1 \le d \le 200{,}000$ (quadrupling `GF-272`'s $50,000$ scan via all $1{,}265$ unpeelable odd cores with $4 \mid \mathrm{ord}_d(2)$: $338$ reduced by drift, $927$ irreducible; even denominators reduce to their odd parts by a finite binary shift), there is a **unique** denominator attaining binary normality order $\ge 2$, namely
   $$
   d_{\min}(2) = 164{,}365 = 5 \times 71 \times 463.
   $$
   Here $\mathrm{ord}_5(2) = 4$, $\mathrm{ord}_{71}(2) = 35$, $\mathrm{ord}_{463}(2) = 231$, $o = \mathrm{ord}_{164365}(2) = 4{,}620$, $P_{\mathrm{half}} = 2{,}310$, half-period drift $C_{\mathrm{half}} \equiv 0 \pmod{164{,}365}$, and on the complete oriented site table of size $P_{\mathrm{half}} \cdot o = 10{,}672{,}200$:
   - Every 1-bit word (`0`, `1`) has exact count $5{,}336{,}100 / 10{,}672{,}200 = \mathbf{1/2}$;
   - Every 2-bit word (`00`, `01`, `10`, `11`) has exact count **$2{,}668{,}050 / 10{,}672{,}200 = \mathbf{1/4}$**;
   - The 3-bit words have exact counts $1{,}334{,}385 / 10{,}672{,}200 = 29{,}653 / 237{,}160$ (`000, 010, 101, 111`) and $1{,}333{,}665 / 10{,}672{,}200 = 29{,}637 / 237{,}160$ (`001, 011, 100, 110`), strictly unequal to $1/8$.
   Thus $\phi(-1/2) / 164{,}365$ has **exact binary normality order $2$**, and $164{,}365$ is the exact smallest positive integer denominator of order $\ge 2$ for undilated $\phi(-1/2)/d$.

   *Verifier half-table symmetry shortcut:* In `phi_scan_unpeelable_exact`, the closed half-period satisfies the exact reflection identity $H_{P_{\mathrm{half}} - 1 - n} \equiv -H_n \pmod d$ (from $H_{-1-n} = -H_n$ and closure $H_{n + P_{\mathrm{half}}} \equiv H_n$). Negating a nonzero head $h \mapsto -h \bmod d$ complements every bit in its doubling cycle (preserving its cyclic `01` count), yields simple normality ($f_0 = f_1 = 1/2$) automatically, and forces cyclic `01` and `10` counts to agree (hence `00` and `11` also equal $1/2 - f_{01}$). Thus testing whether twice the `01` count over the first half $0 \le n < P_{\mathrm{half}}/2$ equals $\frac{1}{4} P_{\mathrm{half}} o$ is an exact necessary and sufficient test for binary order $\ge 2$.
2. **Unconditional infinite family of exact order-2 denominators (`Paper proof` + `Finite certificate`):** For **every** integer $b \ge 0$, **every** integer $a \ge 1$, and **every** integer $M \ge 1$ supported entirely on even-order primes $p \ge 13$ (such as $13, 17, 19, 29, 37, 41, \dots$), the fixed undilated quotient
   $$
   \frac{\phi(-1/2)}{2^b \cdot 5^a \cdot 71 \cdot 463 \cdot M}
   $$
   has **exact binary normality order $2$**.

**Proof of (2).** Powers of $2$ shift the binary expansion finitely. While $M > 1$, let $p_{\max}$ be the largest prime dividing $M$; then $p_{\max} \ge 13$ is an even-order prime that cannot divide the local order of any smaller prime $q < p_{\max}$ (including its prime-power factors), nor can it divide $\mathrm{ord}_5(2) = 4$, $\mathrm{ord}_{71}(2) = 35$, or $\mathrm{ord}_{463}(2) = 231$ (whose prime factors lie in $\{2, 3, 5, 7, 11\}$). Hence $p_{\max}$ peels off completely by Theorem E3.1(2); iterating peels all of $M$, leaving $5^a \cdot 71 \cdot 463$. Since $w_5 = v_5(2^4 - 1) = 1$ and $v_5(\mathrm{lcm}(35, 231)) = 1$, for every $a \ge 2$ we have $a \ge w_5 + 1 = 2$, so Theorem E3.1(2) peels $5^a \to 5^{a-1} \to \dots \to 5$, reducing to $164{,}365$. Because successive eligible peels reduce every member back to the verified order-2 core $164{,}365$, every member of the infinite family has exact binary normality order $2$. $\square$

---

### Theorem E4.1 & E4.2 (Universal Zero-Row and Odd-Order Obstructions + All-Degree Euler Operator Classifications — `Paper proof` + `Finite certificate`)

Let $b \ge 2$, $d \ge 3$ with $\gcd(b, d) = 1$, $o := \mathrm{ord}_d(b)$, and $P \in \mathbb{Z}[x]$ be **any** nonzero integer polynomial (of arbitrary degree).
1. **Universal Zero-Row Obstruction (Theorem E4.1 — `Paper proof`):** The modular head cycle of period $L = 2\,\mathrm{lcm}(d, o)$ closes identically modulo $d$ for both $P(D) E(1/b) / d$ and $P(D) E(1/b)^3 / d$ (including even $d$ when $b$ is odd). Moreover, the row immediately after $e_-(L)$ (for $E$) and the row immediately after $T_{L-1}$ (for $E^3$) **always** have head $H \equiv 0 \pmod d$, giving the zero row strictly positive asymptotic weight (at least $1/(3L)$ for $E$ and $1/L$ for $E^3$).
   - *Purely analytic corollary at $b = 2, d = 5$:* Every nonzero head $H \in \{1, 2, 3, 4\}$ has exact `01`-transition frequency $1/4$ on its 4-cycle $\{1, 2, 4, 3\}$, whereas the guaranteed zero row $H = 0$ (of positive asymptotic weight) contributes zero `01`-transitions. Consequently, **for every nonzero integer polynomial $P \in \mathbb{Z}[x]$ of arbitrary degree**,
     $$
     f_{01}\!\left(\frac{P(D)E(1/2)}{5};\; 2\right) < \frac{1}{4}, \qquad f_{01}\!\left(\frac{P(D)E(1/2)^3}{5};\; 2\right) < \frac{1}{4},
     $$
     excluding binary order $\ge 2$ analytically without finite enumeration.
2. **Odd-Order Obstruction (Theorem E4.2 — `Paper proof`):** For every odd $d \ge 3$ with $\mathrm{ord}_d(2)$ odd ($d = 7, 23, 31, 47, 71, 73, 89, 127, \dots$), the table sizes $3 L o$ (for $E$) and $L o$ (for $E^3$) satisfy $v_2(3Lo) = v_2(Lo) = 1$, so **no** nonzero integer polynomial $P(D)$ of any degree can achieve binary normality order $\ge 2$ for $P(D) E(1/2) / d$ or $P(D) E(1/2)^3 / d$.
3. **All-Degree Exhaustive Classifications at $d \in \{3, 5, 9, 15\}$ (`Finite certificate` + `Paper proof`):** Because the monic polynomial $\prod_{r=0}^{d-1}(x - r)$ vanishes on every residue modulo $d$ (reducing every integer polynomial function mod $d$ to degree $\le d - 1$, equivalently spanned by the falling-factorial basis through $J$ with $d \mid J!$), and both eventual signs $\pm$ are realized by adding $\pm d x^K$ for large $K$, exhaustive enumeration over all distinct restriction vectors on the active pentagonal/triangular residues certifies **zero** order-2 binary operators for both $P(D)E(1/2)/d$ and $P(D)E(1/2)^3/d$ at every $d \in \{3, 5, 9, 15\}$ (every row asserted identically in `verify_track_e3_e4_theta_euler`):

| $d$ | Series | Distinct poly vectors on active residues | Distinct 2-bit laws | Order-1 vector/sign hits | Order-2 hits | Min zero-row mass |
|---:|---|---:|---:|---:|---:|---:|
| $3$ | $P(D)E/3$ | $27$ | $15$ | $18$ | **$0$** | $1/9$ |
| $3$ | $P(D)E^3/3$ | $9$ | $3$ | $6$ | **$0$** | $1/6$ |
| $5$ | $P(D)E/5$ | $125$ | $43$ | $2$ | **$0$** | $1/20$ |
| $5$ | $P(D)E^3/5$ | $125$ | $11$ | $10$ | **$0$** | $1/20$ |
| $9$ | $P(D)E/9$ | $19{,}683$ | $111$ | $1{,}458$ | **$0$** | $1/54$ |
| $9$ | $P(D)E^3/9$ | $243$ | $23$ | $30$ | **$0$** | $1/18$ |
| $15$ | $P(D)E/15$ | $3{,}375$ | $299$ | $66$ | **$0$** | $1/180$ |
| $15$ | $P(D)E^3/15$ | $1{,}125$ | $23$ | $30$ | **$0$** | $1/60$ |

**Proof of Theorem E4.1.** We first prove modular closure over $L = 2\,\mathrm{lcm}(d, o)$ by CRT across prime-power divisors of $d$.
- *Odd prime power $q \parallel d$:* Set $M := \mathrm{lcm}(q, \mathrm{ord}_q(b))$ (note $2M \mid L$). For any branch $e(n) \in \{e_-(n), e_+(n), T_n\}$, shifting $n \mapsto n + M$ changes $e(n)$ by $M \cdot (3M + 6n \pm 1)/2$ (for $e_\pm$) or $M \cdot (M + 2n + 1)/2$ (for $T_n$). Since $q$ is odd and $q \mid M$, we always have $e(n + M) \equiv e(n) \pmod q$ (and $2(n+M)+1 \equiv 2n+1 \pmod q$ for $E^3$), so the polynomial factor is unchanged mod $q$. If $M$ is odd, the exponent shift is a multiple of $M$ (hence of $\mathrm{ord}_q(b)$), while $(-1)^{n+M} = -(-1)^n$ flips the sign; if $M$ is even, then $v_2(M) = v_2(\mathrm{ord}_q(b))$ (since $q$ is odd), so the exponent shifts by an odd multiple of $M/2$ (an odd multiple of $\mathrm{ord}_q(b)/2$), giving $b^{-(e(n+M)-e(n))} \equiv -1 \pmod q$ (as $(\mathbb{Z}/q\mathbb{Z})^\times$ is cyclic) while $(-1)^{n+M} = (-1)^n$. In both parities, $u(n + M) \equiv -u(n) \pmod q$, so the sum over $2M$ (hence over $L$) vanishes mod $q$.
- *Even prime power $2^a \parallel d$ ($a \ge 1$, $b$ odd):* Note $2^{a+1} \mid L$. We prove by induction on $a \ge 1$ that each branch sums to $0 \pmod{2^a}$ over $2^{a+1}$ rows. At $a = 1$, all signs, radix weights, and $2n+1$ factors are $\equiv 1 \pmod 2$, and for $n = 1, 2, 3, 4$, each of $e_-(n), e_+(n), T_n$ takes $0 \bmod 2$ twice and $1 \bmod 2$ twice, so $\sum_{n=1}^4 P(e(n)) \equiv 2P(0) + 2P(1) \equiv 0 \pmod 2$. At $a \ge 2$, shifting $n \mapsto n + 2^a$ fixes $(-1)^n$, fixes $(2n+1) \bmod 2^a$, shifts $e(n)$ by $2^{a-1} \pmod{2^a}$ (fixing $b^{-e(n)} \bmod 2^a$ since $\mathrm{ord}_{2^a}(b) \mid 2^{a-1}$), and changes $P(e(n))$ to $P(e(n)) + 2^{a-1} P'(e(n)) \pmod{2^a}$. Hence
  $$
  \sum_{n=1}^{2^{a+1}} u(n) \equiv 2 \sum_{n=1}^{2^a} u(n) + 2^{a-1} \sum_{n=1}^{2^a} P'(e(n)) \equiv 0 \pmod{2^a}
  $$
  by the induction hypothesis at $a - 1$ and the mod-$2$ parity balance of $e(n)$ over $2^a \ge 4$ rows.

By CRT, the net drift over $L$ vanishes modulo $d$, proving closure. Now for $E$, $L = 2\,\mathrm{lcm}(d, o)$ is even and divisible by both $d$ and $o$, so $e_+(L) = L(3L+1)/2 \equiv 0 \pmod{\mathrm{lcm}(d, o)}$ and $(-1)^L = +1$, yielding the modular increment $u_+(L) \equiv P(0) \pmod d$. Because $L$ closes the head back to $H_{\mathrm{after}}(e_+(L)) \equiv H_0 = P(0) \pmod d$, subtracting $u_+(L)$ gives $H_{\mathrm{after}}(e_-(L)) \equiv P(0) - P(0) \equiv 0 \pmod d$. Identically for $E^3$, $T_L = L(L+1)/2 \equiv 0 \pmod{\mathrm{lcm}(d, o)}$ and $(-1)^L(2L+1) \equiv 1 \pmod d$ give $u_L \equiv P(0) \pmod d$, hence $H_{L-1} \equiv H_L - u_L \equiv 0 \pmod d$. $\square$

> **Status of $E(1/2)^2$ and $E(1/2)^4$ (`Open`).** While `GF-272` §5 established coefficient-space odd-part tightness for $E^2$ and $\log\mathrm{odd}(a_4(n))/\log n \to 1/2$ for $E^4$ from external CM inputs, neither simple normality nor any unconditional digit-frequency law for $E(1/2)^2$ or $E(1/2)^4$ follows without controlling signed gap-weighted averages and density-one carry isolation; both remain explicitly **`Open`**.

---

## 4. Engine-Ready Exact Algorithmic Specifications for Track T (`arithmetic_engine`) (Track E5)

All five decision procedures below are deterministic, 100% zero-float (`int` / `Fraction` / sparse pure-radical tuples), and directly adoptable as Track T `arithmetic_engine` actions:

1. **`mixed_degree_word_law(streams, base, denom, word_len, finite_head=0)`**
   - *Input:* Finite list of integer-valued polynomial streams `(poly, periodic_coeff, n0)` of degrees $r_i \ge 2$ with $A_i > 0$, radix $b \ge 2$, coprime denominator $d \ge 1$, word length $L \ge 1$, integer `finite_head`. *(Restricted reference-verifier interface: the implementation in `scripts/phase43_automata_discrepancy_gemini.py` accepts periodic integer coefficient lists, averages over all $o = \mathrm{ord}_d(b)$ rotations without stride restrictions, and expects quasipolynomials, finite exception tables, and denominator clearing to be preprocessed before calling the core routine; its companion prefix certifier `certify_binary_prefix_enclosure` assumes strictly increasing exponents from $n_0$.)*
   - *Procedure:* (i) Partition by degree $r$ and $r$-th-power-free radical of $A_i$; (ii) align $m = L s_i (n + B_i/(r A_i))$ and choose cutoff $m_{\mathrm{base}}$ past all starts and Cauchy pairwise root bounds; (iii) apply **Subleading Polynomial Splitting** per active residue (merge equal nonconstant subleading polynomials $P(m)$ at max constant offset $\gamma$, drop identically vanishing clusters, sum modular head increments across surviving clusters, select outgoing sign from lexicographically minimal surviving $P^{(1)}(m')$); (iv) **accumulate all pre-cutoff finite heads ($m < m_{\mathrm{base}}$) before skipping any identically cancelled group**; (v) if every group cancels identically, return `(None, rational_periodic_orbit_probs)`; otherwise compute $r_{\min}$ **after** cancellation; (vi) close heads over $T = P d / \gcd(d, C)$, convolve rational head laws of all surviving degrees $r > r_{\min}$ with the total finite head, integrate exact waiting probabilities $\pi_i \in K_{\min}$ on zero-head degree-$r_{\min}$ boxes, and read $L$-word bins.
   - *Output:* Exact radical vector `(r_min, [PureRadicalElem for w in 0..b^L-1])` (or `(None, [Fraction, ...])` when all streams cancel) plus exact normality-order verdict.
2. **`phi_undilated_order_test(d, max_k=3)`**
   - *Input:* Positive integer $d \ge 1$, length cap `max_k`.
   - *Procedure:* Strip powers of $2$; apply Theorem E3.1 DAG + exponent-cap peeling until irreducible core $d'$ is reached; if $v_2(\mathrm{ord}_{d'}(2)) \le 1$, return exact order `1`; otherwise compute half-period $P_{\mathrm{half}} = o/2$ drift $C_{\mathrm{half}}$ and iterate drift reduction if $\gcd(d', C_{\mathrm{half}}) < d'$. Distinguish the fast order-2 short-circuit (testing the single `01` count on $0 \le n < P_{\mathrm{half}}/2$ via reflection symmetry $H_{-1-n} = -H_n$) from a full order-$k$ classification (evaluating exact bin counts up to $\min(\text{max\_k}, 2 v_2(o) - 1)$). If `max_k` is strictly below the valuation ceiling $2 v_2(o) - 1$ and every tested length passes, report only a certified **lower bound** $\kappa(d) \ge \text{max\_k}$ rather than an exact order.
   - *Output:* Reduced core $d'$, exact binary normality order $\kappa(d)$ (or lower bound if capped below $2 v_2(o) - 1$), and exact word-count tables.
3. **`euler_poly_operator_classify(d, kind, target_order=2)`**
   - *Input:* Odd $d \ge 3$, `kind in {"E", "E3"}`.
   - *Procedure:* Apply Theorem E4.2 (if $\mathrm{ord}_d(2)$ odd, return `0` immediately) and Theorem E4.1 (at $d = 5$, return `0` immediately); otherwise compute minimal $J$ with $d \mid J!$, collapse falling-factorial residue tables onto active pentagonal/triangular residues mod $d$, and exhaustively evaluate all $2 \times (\text{distinct tables})$ operators.
   - *Output:* Exact count of distinct active-residue vectors, distinct 2-bit laws, order-1/order-2 witnesses, and minimum zero-row weight.
4. **`subshift_extremal_discrepancy(subshift_spec, base)`** (from Track F1 below)
   - *Input:* Primitive substitution / Sturmian slope specification with exact preimage-contraction frequency solver in $\mathbb{Q}$ or an explicit number field $\mathbb{Q}(\alpha)$, plus radix $b \ge 2$.
   - *Procedure:* Compute exact cylinder frequencies $m(L) = \min_{u \in \mathcal{L}_L} \mu([u])$ until $m(L) \ge b^{-(L-1)}$ is certified for all $L > L_0$ via preimage length contraction (with $r(L) > L_0$ past the threshold $L_*$); build exact depth-$L_0$ cylinder hulls $[a_w, b_w]$ with outward-rounded rational intervals at adaptive refinement depth $L_{\mathrm{ref}}$. Because interval refinement alone cannot certify exact endpoint ties, return either the strictly certified unique extremizers $(a_{w_*}, b_{w^*})$ or the exact finite $\max/\min$ expression $\max_{w \in \mathcal{L}_{L_0}} g(b_w) - \min_{w \in \mathcal{L}_{L_0}} g(a_w)$ together with certified outward error bounds.
   - *Output:* Certified $L_0$, symbolic extremizers (or finite $\max/\min$ expression when tied), and exact closed-form / directed-interval enclosure of $D_\infty(x; b)$.
5. **`automatic_holonomy_equidistribution(automaton_spec, base, d)`** (from Track F2 below)
   - *Input:* $k$-uniform automatic polynomial recurrence matrix $M(x) \in M_r(\mathbb{Z}[x])$, $k$-regular base automaton $S$ with lifted seed loop, radix $b$, coprime $d$.
   - *Procedure:* Test $\gcd(\det M(c_j), d) = 1$ on the $k$-th power cycle of $b \bmod d$; if invertible, construct holonomy commutator translations at $s_0$, verify surjectivity onto the projected coordinates at every prime $p \mid d$, and check transport to every reachable base state via a linear map with an invertible block on the projected coordinates; if singular at a prime $p \mid d$, test $k^K$-block product cancellation or periodic collapse.
   - *Output:* Certified `UNIFORM_TILING` ($D_\infty(x/d; b) = D_\infty(x; b)/d$), `COLLAPSE_DETECTED` (with explicit collapse witness), or **`INCONCLUSIVE`** when neither surjectivity/transport nor collapse has been proved.

---

# PART II — TRACK F: Generalized Extremal-Endpoint Principle, Automatic Scaling Dichotomies, Kempner–Mahler & 2-Regular Extensions

## 5. Algorithmic Extremal-Endpoint Principle and Five New Classical Automatic/Morphic Discrepancy Theorems (Track F1)

### Theorem F1.1 (Algorithmic Finite-Depth Extremal-Endpoint Criterion & Degenerate Atomic Boundary — `Paper proof` + `Finite certificate`)

Let $(X, S, \mu)$ be a uniquely ergodic subshift over $\{0, \dots, b - 1\}$ with injective radix map $\pi$ and atomless pushforward $\nu = \pi_* \mu$. Suppose cylinder frequencies satisfy a preimage contraction inequality: there exist constants $\lambda > 1$, $c > 1$, $C \ge 0$, and $L_1 \ge 1$ such that every legal word $u \in \mathcal{L}_L(X)$ ($L \ge L_1$) satisfies
$$
\mu([u]) \ge \lambda^{-1} \min_{v \in \mathcal{L}_{r(L)}(X)} \mu([v]), \qquad r(L) := \left\lfloor \frac{L + C}{c} \right\rfloor \le L - 1.
$$
Then $m(L) := \min_{u \in \mathcal{L}_L(X)} \mu([u])$ obeys $m(L) \ge b^{-(L-1)}$ for every $L > L_0$, where $L_0$ is effectively computable from any finite threshold $L_* \ge L_1$ satisfying:
- $m(L) \ge b^{-(L-1)}$ on $L_0 < L \le L_*$,
- $r(L) > L_0$ for all $L > L_*$ (so the strong induction step always lands inside the already-covered range; equivalently, seed any remaining small preimage lengths directly), and
- $b^{L - r(L)} \ge \lambda$ for all $L > L_*$.
Indeed, for $L > L_*$, strong induction gives $m(L) \ge \lambda^{-1} m(r(L)) \ge \lambda^{-1} b^{-(r(L) - 1)} = (b^{L - r(L)} / \lambda) b^{-(L - 1)} \ge b^{-(L - 1)}$. Consequently, `GF-279` Theorem 1.2 (for atomless pushforward $\nu$) reduces $D_\infty(x; b)$ to the finite depth-$L_0$ endpoint optimization $\max_{w \in \mathcal{L}_{L_0}} g(b_w) - \min_{w \in \mathcal{L}_{L_0}} g(a_w)$.

*Degenerate non-primitive boundary — **Baum–Sweet constant $B_b := \sum_{n=0}^\infty \mathrm{bs}(n) b^{-(n+1)}$**:* For the non-primitive $2$-automatic Baum–Sweet sequence ($\mathrm{bs}(0) = 1$, and $\mathrm{bs}(n) = 1$ iff the binary expansion of $n$ contains no odd-length block of zeros), every $m$-bit integer in $[2^{m-1}, 2^m)$ ($m \ge 1$) with $\mathrm{bs}(n) = 1$ has a unique tiling of its trailing $m - 1$ bits by `1` (length $1$) and `00` (length $2$)—bijective because each maximal zero run has a unique decomposition into pairs—yielding $F_m$ integers; summing over $0 \le n < 2^k$ gives
$$
\#\bigl\{0 \le n < 2^k : \mathrm{bs}(n) = 1\bigr\} = 1 + \sum_{m=1}^k F_m = F_{k+2} = O(\phi^k) = o(2^k)
$$
(certified for $1 \le k \le 15$ in `verify_track_f1_extremal_discrepancies`). By dyadic comparison ($2^{k-1} \le N < 2^k$), the density of `1`s vanishes along arbitrary prefixes $N \to \infty$. Therefore, for every fixed $J \ge 1$, almost every shift begins with $0^J$, so the empirical mass of the interval $[0, b^{-J}]$ converges to $1$ and forces $D_\infty(B_b; b) \ge 1 - b^{-J}$ for all $J \ge 1$ (violating atomlessness via the Dirac atom $\delta_0$). Letting $J \to \infty$ proves **$D_\infty(B_b; b) = 1$ for every base $b \ge 2$**. $\square$

---

### Theorem F1.2 (Exact Closed-Form Discrepancy of the Period-Doubling Constant $\delta_b$ — `Paper proof` + `Finite certificate`)

Let $d_n := v_2(n + 1) \bmod 2$ ($n \ge 0$) be the Period-Doubling sequence (fixed point of $\sigma_{\mathrm{PD}}(0) = 01, \sigma_{\mathrm{PD}}(1) = 00$), and let
$$
\delta_b := \sum_{n=0}^\infty d_n b^{-(n+1)} = \sum_{k=1}^\infty \frac{(-1)^{k-1}}{b^{2^k} - 1} \qquad (b \ge 2).
$$
1. **Exact cylinder floor:** $m(2) = \frac{1}{3}$, and for every $k \ge 1$ and $2^k < L \le 2^{k+1}$, $\min_{u \in \mathcal{L}_L(\mathrm{PD})} \mu_{\mathrm{PD}}([u]) = \frac{1}{3 \cdot 2^k}$. Hence Theorem F1.1 holds with **$L_0 = 3$ at $b = 2$** and **$L_0 = 1$ for every $b \ge 3$**.
2. **Exact $2$-adic extremizers:** In the lexicographic order on $X_{\mathrm{PD}}$,
   $$
   \max X_{\mathrm{PD}} = \mathbf{M} := \bigl(v_2(3n + 2) \bmod 2\bigr)_{n \ge 0}, \qquad \min X_{\mathrm{PD}} = \mathbf{m} := \bigl(v_2(3n + 1) \bmod 2\bigr)_{n \ge 0} = \sigma_{\mathrm{PD}}(\mathbf{M}).
   $$
3. **Exact transcendental discrepancy across all bases $b \ge 2$:** Writing $c_k := \frac{2^k - (-1)^k}{3}$ for the Jacobsthal numbers ($c_1 = 1, c_2 = 1, c_3 = 3, c_4 = 5, \dots$),
   $$
   D_\infty(\delta_b;\; b) = 1 - \bigl(\pi_b(\mathbf{M}) - \pi_b(\mathbf{m})\bigr) = 1 - \sum_{k=1}^\infty \frac{b^{c_{k+1} - \mathbf{1}_{2 \mid k}} - b^{c_k - \mathbf{1}_{2 \nmid k}}}{b^{2^k} - 1}.
   $$
   Certified enclosures: $D_\infty(\delta_2; 2) \in [0.407904180793,\; 0.407904180794]$ and $D_\infty(\delta_3; 3) \in [0.637957526148,\; 0.637957526149]$. Using [Adamczewski and Bugeaud (2007)](https://annals.math.princeton.edu/2007/165-2/p04) (`External input`) on the canonical radix-$b^4$ automatic expansion of $\pi_b(\mathbf{M}) - \pi_b(\mathbf{m})$, $D_\infty(\delta_b; b)$ is transcendental for every $b \ge 2$.

**Proof.**
*(1)* $\mathcal{L}_2(\mathrm{PD}) = \{\mathtt{00}, \mathtt{01}, \mathtt{10}\}$ each have frequency $\frac{1}{3}$ (`11` is forbidden). Every word $u \in \mathcal{L}_L(\mathrm{PD})$ of length $L \ge 3$ has unique alignment parity under $\sigma_{\mathrm{PD}}$: `1` occurs only at odd positions, while `000` can occur only in even alignment as $\sigma_{\mathrm{PD}}(1)\cdot 0 = \mathtt{00}|\mathtt{0}$ (since `11` is forbidden), also fixing parity. Any trailing incomplete block consists solely of the common first symbol `0` of both $\sigma_{\mathrm{PD}}(0)$ and $\sigma_{\mathrm{PD}}(1)$, so summing over both trailing parent letters drops that trailing symbol and reduces the preimage length to $r \le 2^k$ whenever $L \le 2^{k+1}$ (even alignment at $L = 2^{k+1}$ gives $r = 2^k$; odd alignment gives $1 + (2^{k+1}-2)/2 = 2^k$ after dropping the trailing `0`). Thus $m(L) \ge \frac{1}{2} m(2^k) = \frac{1}{3 \cdot 2^k}$ across $2^k < L \le 2^{k+1}$. For sharpness, take a minimum-frequency preimage $v$ of length $2^{k-1} + 1$ and remove the first symbol of $\sigma_{\mathrm{PD}}(v)$: the resulting word of length $2^k + 1$ has odd alignment whose first observed symbol fixes the first parent, attaining $\frac{1}{3 \cdot 2^k}$; monotonicity in $L$ supplies the entire band $2^k < L \le 2^{k+1}$. Checking $(\star)$: at $b = 2$, $L = 4$ gives $\frac{1}{6} > \frac{1}{8}$, $L = 5$ gives $\frac{1}{12} > \frac{1}{16}$, and for $k \ge 2$, $2^{2^k} > 3 \cdot 2^k$, giving $L_0 = 3$; at $b \ge 3$, $L = 2$ gives $\frac{1}{3} \ge b^{-1}$ and $L = 3$ gives $\frac{1}{6} > b^{-2}$, giving $L_0 = 1$.

*(2)* We use the strict **order-reversing** property of $\sigma_{\mathrm{PD}}$ ($\sigma_{\mathrm{PD}}(1) = 00 <_{\mathrm{lex}} 01 = \sigma_{\mathrm{PD}}(0)$). Let $M := \max X_{\mathrm{PD}}$ and $m := \min X_{\mathrm{PD}}$.
- Since `000` is legal and `0000` is forbidden, $m$ begins `0001`, which has `1` at position $3$ (odd), forcing even alignment $m = \sigma_{\mathrm{PD}}(\xi)$. Because $\sigma_{\mathrm{PD}}$ is strictly order-reversing, minimizing $\sigma_{\mathrm{PD}}(\xi)$ forces $\xi = M$, hence **$m = \sigma_{\mathrm{PD}}(M)$**.
- Symmetrically, $M$ begins with `1` (odd alignment), so $M = 1 \cdot \sigma_{\mathrm{PD}}(\zeta)$ where $0\zeta \in X_{\mathrm{PD}}$. Because $\sigma_{\mathrm{PD}}$ is strictly order-reversing, maximizing $1 \cdot \sigma_{\mathrm{PD}}(\zeta)$ minimizes $\zeta$ subject to $0\zeta \in X_{\mathrm{PD}}$. Since `0000` is forbidden while $S m \in X_{\mathrm{PD}}$ begins `001` with $0 \cdot Sm = m \in X_{\mathrm{PD}}$, the minimizer $\zeta$ begins `001`, so $0\zeta$ begins `0001` (even alignment) and hence $0\zeta = \sigma_{\mathrm{PD}}(\theta)$ with $\theta \in X_{\mathrm{PD}}$. Minimizing $\sigma_{\mathrm{PD}}(\theta)$ maximizes $\theta$, forcing $\theta = M$, $0\zeta = \sigma_{\mathrm{PD}}(M) = m$, and $\zeta = Sm$.
- Therefore **$M = 1 \cdot \sigma_{\mathrm{PD}}(S(\sigma_{\mathrm{PD}}(M)))$**. The map $\Phi(X) := 1 \cdot \sigma_{\mathrm{PD}}(S(\sigma_{\mathrm{PD}}(X)))$ sends any two sequences agreeing on a prefix of length $j \ge 1$ to images agreeing on a prefix of length $4j - 1 > j$, so $\Phi$ has a **unique** fixed point in $\{0, 1\}^{\mathbb{Z}_{\ge 0}}$. Direct substitution verifies that $\mathbf{M}_n = v_2(3n+2) \bmod 2$ and $\mathbf{m}_n = v_2(3n+1) \bmod 2$ satisfy $\sigma_{\mathrm{PD}}(\mathbf{M}) = \mathbf{m}$ (at $2n$, $0 = v_2(6n+1)\bmod 2$; at $2n+1$, $1 - \mathbf{M}_n = v_2(6n+4)\bmod 2$) and $1 \cdot \sigma_{\mathrm{PD}}(S\mathbf{m}) = \mathbf{M}$ (at $0$, $1 = v_2(2)\bmod 2$; at $2n+1$, $0 = v_2(6n+5)\bmod 2$; at $2n+2$, $1 - (S\mathbf{m})_n = v_2(6n+8)\bmod 2$). Thus $M = \mathbf{M}$ and $m = \mathbf{m}$.

*(3)* Expanding $v_2(N) \bmod 2 = \sum_{k=1}^\infty (-1)^{k-1} \mathbf{1}_{2^k \mid N}$ on $N = 3n + 2$ and $N = 3n + 1$: for odd $k$, $2^k \mid 3n + 2 \iff n \equiv (2^k - 2)/3 \pmod{2^k}$ and $2^k \mid 3n + 1 \iff n \equiv (2^{k+1} - 1)/3 \pmod{2^k}$; for even $k$, the congruences swap to $(2^{k+1} - 2)/3$ and $(2^k - 1)/3$. Summing the resulting geometric series in $b^{-2^k}$ yields the exact Jacobsthal Mahler series for $\pi_b(\mathbf{M}) - \pi_b(\mathbf{m})$. For $b \ge 3$ ($L_0 = 1$), the only two interior endpoints are $b_0$ and $a_1$: since $b_0 > \frac{1}{b^2}$ and $\pi_b(\mathbf{M}) < \frac{1}{b} + \frac{1}{b^3(b-1)}$, we have $g(b_0) = \frac{2}{3} - b_0 < 1 - \pi_b(\mathbf{M})$ (equivalently $\frac{1}{3} + b_0 > \frac{1}{3} + \frac{1}{b^2} > \frac{1}{b} + \frac{1}{b^3(b-1)} > \pi_b(\mathbf{M})$ for all $b \ge 3$), while $a_1 < \frac{1}{b} + \frac{1}{b^3(b-1)} < \frac{2}{3}$ gives $g(a_1) = \frac{2}{3} - a_1 > 0 > -\pi_b(\mathbf{m})$. Hence $D_\infty(\delta_b; b) = g(\pi_b(\mathbf{M})) - g(\pi_b(\mathbf{m})) = 1 - (\pi_b(\mathbf{M}) - \pi_b(\mathbf{m}))$ for every $b \ge 3$. At $b = 2$ ($L_0 = 3$), all 5 words of $\mathcal{L}_3(\mathrm{PD})$ are certified by exact outward-rounded cylinder bounds in `verify_track_f1_extremal_discrepancies`.

*Transcendence justification (`External input`: Adamczewski–Bugeaud 2007, Thm. 1.1):* Partitioning indices into blocks of length $4$ ($n = 4j + r$, $0 \le r \le 3$), the signed digit differences $(\mathbf{M}_n - \mathbf{m}_n)$ on block $j$ are identically $(1, -a_j, c_j, -1)$, where $a_j := v_2(3j + 1) \bmod 2 \in \{0, 1\}$ and $c_j := v_2(12j + 8) \bmod 2 \in \{0, 1\}$. Grouping into radix $B := b^4$ gives the digit $D_j := b^3 - a_j b^2 + c_j b - 1$, which satisfies $0 < b^3 - b^2 - 1 \le D_j \le b^3 + b - 1 < b^4$ for all $b \ge 2$ and uniquely recovers $(a_j, c_j)$. Thus $(D_j)_{j \ge 0}$ is the **canonical** radix-$b^4$ expansion of $\pi_b(\mathbf{M}) - \pi_b(\mathbf{m})$. Because $v_2(Aj + B) \bmod 2$ is $2$-automatic for fixed integers $A, B$, $(D_j)_{j \ge 0}$ is $2$-automatic. It is not eventually periodic: for any putative period $T \ge 1$, since $3$ is invertible modulo every power of $2$, there exist arbitrarily large $j$ with $v_2(3j + 1) = v_2(T) + 1$, for which $v_2(3(j + T) + 1) = v_2((3j + 1) + 3T) = v_2(T) \not\equiv v_2(3j + 1) \pmod 2$, giving $a_{j+T} \ne a_j$. Therefore $\pi_b(\mathbf{M}) - \pi_b(\mathbf{m})$ is an irrational automatic number in base $b^4$, hence transcendental, and so is $D_\infty(\delta_b; b) = 1 - (\pi_b(\mathbf{M}) - \pi_b(\mathbf{m}))$. $\square$

---

### Theorem F1.3 (Exact Order 2 and Closed-Form Mahler Discrepancy of the Mephisto Waltz Constant $M_b$ — `Paper proof` + `Finite certificate`)

Let $\mathbf{w} = \sigma_{\mathrm{MW}}^\infty(0)$ be the Mephisto Waltz fixed point of $\sigma_{\mathrm{MW}}(0) = 001, \sigma_{\mathrm{MW}}(1) = 110$, and $M_b := \sum_{n=0}^\infty w_n b^{-(n+1)}$ ($b \ge 2$).
1. **Exact binary normality order $2$ at $\operatorname{Dim}_{FS} = 0$:** All four $2$-bit words have exact frequency $\frac{1}{4}$ in $\mathbf{w}$, while length-$3$ words in lexical order have exact frequencies $(1, 2, 1, 2, 2, 1, 2, 1)/12$; hence $M_2$ has exact binary normality order $2$ and $\operatorname{Dim}_{FS}(M_2; 2) = 0$ (`External input`: [Bourke, Hitchcock and Vinodchandran (2005)](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf#page=1), via the upper aligned block-entropy characterization and linear word complexity).
2. **Exact cylinder floor:** For every $k \ge 1$ and $3^{k-1} + 1 < L \le 3^k + 1$, $\min_{u \in \mathcal{L}_L(\mathrm{MW})} \mu_{\mathrm{MW}}([u]) = \frac{1}{4 \cdot 3^k}$. Hence Theorem F1.1 holds with **$L_0 = 6$ at $b = 2$**, **$L_0 = 3$ at $b = 3$**, and **$L_0 = 2$ for every $b \ge 4$**.
3. **Exact self-similar extremizers & degree-1 Mahler discrepancy:** The lexicographic extrema of $X_{\mathrm{MW}}$ are $\min X_{\mathrm{MW}} = m_{\mathrm{MW}} := 0 \cdot \sigma_{\mathrm{MW}}(m_{\mathrm{MW}}) = \prod_{k=0}^\infty \sigma_{\mathrm{MW}}^k(0)$ and $\max X_{\mathrm{MW}} = \overline{m_{\mathrm{MW}}}$, and for **every** base $b \ge 2$,
   $$
   D_\infty(M_b;\; b) = \frac{b - 2}{b - 1} + 2 \pi_b(m_{\mathrm{MW}}) = \frac{b - 2}{b - 1} + 2 \sum_{k=0}^\infty \frac{1}{b^{3^k}(b^{3^{k+1}} - 1)} \prod_{j=0}^{k-1} \frac{b^{2 \cdot 3^j} + b^{3^j} - 1}{b^{3^j}}.
   $$
   Certified enclosures: $D_\infty(M_2; 2) \in [0.144080235479,\; 0.144080235480]$ and $D_\infty(M_3; 3) \in [0.525654825302,\; 0.525654825303]$.

**Proof.**
*(1)–(2)* From $\sigma_{\mathrm{MW}}(0) = 001$ and $\sigma_{\mathrm{MW}}(1) = 110$, solving $f(00) = \frac{1}{3}(f(0) + f(10)) = \frac{1}{3}(\frac{1}{2} + \frac{1}{2} - f(00))$ gives $f(00) = f(01) = f(10) = f(11) = \frac{1}{4}$. At length $3$, the triples `011` and `100` occur at two alignments modulo $3$; direct preimage summation gives the exact lexical triple law $(1, 2, 1, 2, 2, 1, 2, 1)/12$, serving as the length-$3$ base case ($m(3) = \frac{1}{12} = \frac{1}{4 \cdot 3}$). At length $4$, the twelve legal words partition into three **pairwise disjoint** alignment sets according to starting offset modulo $3$ (verified in `verify_track_f1_extremal_discrepancies`):
- offset $0$: `0010, 0011, 1100, 1101`;
- offset $1$: `0100, 0111, 1000, 1011`;
- offset $2$: `0001, 0110, 1001, 1110`.
Hence every legal word $u$ of length $L \ge 4$ has **unique** alignment modulo $3$, and every observed boundary fragment (length $1$ or $2$ at start or end) uniquely determines its parent letter (`001` vs `110` have distinct first letters and distinct last letters!), yielding a unique preimage $v$ of length $r \le \lfloor (L - 2)/3 \rfloor + 2$ with $\mu([u]) = \frac{1}{3}\mu([v])$. Induction on $k \ge 1$ across $3^{k-1} + 1 < L \le 3^k + 1$ gives $m(L) \ge \frac{1}{4 \cdot 3^k}$. For sharpness at $k \ge 2$, take a minimum-frequency preimage of length $3^{k-2} + 2$ and trim two symbols at each end of its image: the resulting word of length $3^{k-1} + 2 \ge 5$ fixes its alignment and preimage, attaining $\frac{1}{4 \cdot 3^k}$ (and monotonicity covers the band). Checking $(\star)$ gives $L_0 = 6$ ($b = 2$), $L_0 = 3$ ($b = 3$), and $L_0 = 2$ ($b \ge 4$).

*(3)* Consider the nonempty compact set $K_1 := \{u \in X_{\mathrm{MW}} : 1 u \in X_{\mathrm{MW}}\}$ and the strict contraction $\Psi(u) := 0 \cdot \sigma_{\mathrm{MW}}(u)$. Because $\sigma_{\mathrm{MW}}(1) = 110$ ends in `10`, whenever $1 u \in X_{\mathrm{MW}}$ we have $\sigma_{\mathrm{MW}}(1u) = 110 \cdot \sigma_{\mathrm{MW}}(u) \in X_{\mathrm{MW}}$, so $1 \cdot \Psi(u) \in X_{\mathrm{MW}}$ and $\Psi(K_1) \subseteq K_1$. Hence the unique fixed point $m_{\mathrm{MW}} = 0 \cdot \sigma_{\mathrm{MW}}(m_{\mathrm{MW}}) = \prod_{k=0}^\infty \sigma_{\mathrm{MW}}^k(0)$ lies in $K_1$ (establishing admissibility of $1 \cdot m_{\mathrm{MW}}$). Now $m := \min X_{\mathrm{MW}}$ begins `0001` (since `000` is legal and `0000` is forbidden), which lies in offset $2$, so $m = 0 \cdot \sigma_{\mathrm{MW}}(\omega)$ with $\omega \in K_1$; by strict order-preservation of $\sigma_{\mathrm{MW}}$, minimizing $\omega \in K_1$ gives $m \le_{\mathrm{lex}} \Psi(m) \implies m = \min K_1 = m_{\mathrm{MW}}$. Substituting $m_0 = 0, m_{3n+1} = m_n, m_{3n+2} = m_n, m_{3n+3} = 1 - m_n$ into $\pi_b(m_{\mathrm{MW}})$ yields the degree-$1$ Mahler functional equation
$$
\pi_b(m_{\mathrm{MW}}) = \frac{b^2 + b - 1}{b} \pi_{b^3}(m_{\mathrm{MW}}) + \frac{1}{b(b^3 - 1)},
$$
whose iteration produces the stated closed-form series. By bit-complement symmetry, $g(\pi_b(\overline{m_{\mathrm{MW}}})) - g(\pi_b(m_{\mathrm{MW}})) = \frac{b-2}{b-1} + 2\pi_b(m_{\mathrm{MW}})$. For all $b \ge 4$ ($L_0 = 2$), the three lower interior endpoints satisfy $F(a_w) > a_w$ directly from their first two digits and quarter masses: $a_{01} < \frac{1}{b^2} + \frac{1}{b^3(b-1)} \le \frac{13}{192} < \frac{1}{4} = F(a_{01})$, $a_{10} < \frac{1}{b} + \frac{1}{b^3(b-1)} < \frac{1}{2} = F(a_{10})$, and $a_{11} < \frac{1}{b} + \frac{1}{b^2} + \frac{1}{b^3(b-1)} < \frac{3}{4} = F(a_{11})$; complement symmetry immediately gives the three upper interior inequalities $1 - F(b_w) > x_{\max} - b_w$. For $b = 2$ ($L_0 = 6$) and $b = 3$ ($L_0 = 3$), all $L_0$-endpoints are certified in exact rational arithmetic in `verify_track_f1_extremal_discrepancies`. $\square$

---

### Theorem F1.4 (Two-Regime Phase Transition of the Tribonacci Word Constant $\Theta_b$ — `Paper proof` + `Finite certificate`)

Let $\mathbf{w}_{\mathrm{Trib}} = \sigma_{\mathrm{Trib}}^\infty(0)$ be the Tribonacci word ($\sigma_{\mathrm{Trib}}(0) = 01, \sigma_{\mathrm{Trib}}(1) = 02, \sigma_{\mathrm{Trib}}(2) = 0$), let $\psi \approx 1.839286755$ be the real Tribonacci root of $\psi^3 = \psi^2 + \psi + 1$, and for every integer base $b \ge 3$ let $\Theta_b := \sum_{n=0}^\infty (\mathbf{w}_{\mathrm{Trib}})_n b^{-(n+1)}$. Then:
1. **Exact cylinder floor ($L_0 = 3$ for all $b \ge 3$):** Every legal word $u \in \mathcal{L}_L(\mathrm{Trib})$ ($L \ge 5$) has preimage length $r$ satisfying $\lceil L/2 \rceil \le r \le \lfloor (4L + 11)/7 \rfloor$ under $\sigma_{\mathrm{Trib}}$, giving $\mu_{\mathrm{Trib}}([u]) \ge \psi^{-1} m(r) \ge 3^{-(L-1)}$ for every $L \ge 4$.
2. **Exact combinatorial extremizers:** $\min X_{\mathrm{Trib}} = 0 \cdot \mathbf{w}_{\mathrm{Trib}}$, $\max X_{\mathrm{Trib}} = 2 \cdot \mathbf{w}_{\mathrm{Trib}}$, and $\max(X_{\mathrm{Trib}} \cap [\mathtt{1}]) = \mathtt{102} \cdot \mathbf{w}_{\mathrm{Trib}}$.
3. **Exact two-regime discrepancy phase transition for every $b \ge 3$:**
   $$
   D_\infty(\Theta_b;\; b) = \begin{cases}
   (1 - \psi^{-3}) - \dfrac{1}{b} - \dfrac{2}{b^3} + \dfrac{b^2 - 1}{b^3} \Theta_b & (b \in \{3, 4, 5, 6\}), \\[10pt]
   1 - \dfrac{2}{b} & (b \ge 7).
   \end{cases}
   $$
   In particular, $D_\infty(\Theta_b; b)$ transitions sharply at $b = 7$ from a **hybrid cubic-algebraic + transcendental** value at $b \in \{3, 4, 5, 6\}$—with certified enclosures $[0.4725421685, 0.4725421686]$ ($b = 3$), $[0.5745744774, 0.5745744775]$ ($b = 4$), $[0.6315935495, 0.6315935496]$ ($b = 5$), and $[0.6681154052, 0.6681154053]$ ($b = 6$)—to the **exact rational** law $1 - \frac{2}{b}$ for all $b \ge 7$ (where the $\Theta_b/b$ terms in $x_{\max} = (2 + \Theta_b)/b$ and $x_{\min} = \Theta_b/b$ cancel identically).

**Proof.**
*(1)* In $\mathcal{L}(\mathrm{Trib})$, every `0` starts a $\sigma_{\mathrm{Trib}}$-block, giving unique decoding. Because every `2` arises from a `1` in the preimage and `11` is forbidden, between any two adjacent `1`s in the preimage there is always an intervening letter (`0` or `2`), whose image (`01` or `0`) together with `02` places at least three symbols before the next `2`; thus the minimum return distance of `2` is $4$, so any legal preimage $v$ of length $r$ contains at most $\lfloor (r+3)/4 \rfloor$ occurrences of `2` (the only letter of image length $1$). Trimming at most one symbol at each end yields $L \ge 2r - \lfloor (r+3)/4 \rfloor - 2$, i.e. $r \le \lfloor (4L + 11)/7 \rfloor$, while $|\sigma_{\mathrm{Trib}}(a)| \le 2$ gives $r \ge \lceil L/2 \rceil$. In `verify_track_f1_extremal_discrepancies`, exact $\mathbb{Q}(\psi)$ desubstitution certifies the length-$3$ frequencies $(\psi^{-4}, \psi^{-2}, \psi^{-3}, \psi^{-4}, \psi^{-5}, \psi^{-3}, \psi^{-3})$ on `001, 010, 020, 100, 101, 102, 201` and the exact floors $\psi^{-5}, \psi^{-6}, \psi^{-6}, \psi^{-6}, \psi^{-6}, \psi^{-7}, \psi^{-7}$ at lengths $4 \le L \le 10$, all strictly above $3^{-(L-1)}$. For all $L \ge 11$, $r \ge \lceil L/2 \rceil \ge 6$ places $r$ inside the induction range $[4, L - 1]$ with $L - r \ge 4$, so strong induction gives $m(L) \ge \psi^{-1} m(r) \ge \psi^{-1} 3^{-(r-1)} = (3^{L-r}/\psi) 3^{-(L-1)} > 3^{-(L-1)}$. Thus $L_0 = 3$ holds for every $b \ge 3$.

*(2)* Let $P_0 = \varepsilon$ and $P_{k+1} = \sigma_{\mathrm{Trib}}(P_k) \cdot 0$. Since $\sigma_{\mathrm{Trib}}(a) = 0 s_a$ with $|s_a| \le 1$, reversing $P_{k+1} = 0 s_{a_1} 0 \cdots 0 s_{a_m} 0$ preserves it identically, so every $P_k$ is a palindrome and $\mathcal{L}(X_{\mathrm{Trib}})$ is closed under reversal. We prove **without assuming the complexity formula** that the prefix $p_n$ of $\mathbf{w}_{\mathrm{Trib}}$ is the unique left-special factor of length $n$ and has all three left extensions:
- Every `1` and `2` is preceded solely by `0`, so any left-special word $u$ of length $n \ge 1$ must begin with `0` (the start of a $\sigma_{\mathrm{Trib}}$-block).
- Decode $u$ into full $\sigma_{\mathrm{Trib}}$-blocks, treating a final `0` (if any) as the common start of the next block, to obtain a strictly shorter preimage word $v$ ($|v| < n$ for $n \ge 2$) such that $u$ is a prefix of $\sigma_{\mathrm{Trib}}(v) \cdot 0$.
- Because the last letters of $\sigma_{\mathrm{Trib}}(0) = 01$, $\sigma_{\mathrm{Trib}}(1) = 02$, $\sigma_{\mathrm{Trib}}(2) = 0$ form a permutation $(1, 2, 0)$ of $\{0, 1, 2\}$, distinct left extensions of $u$ lift to distinct left extensions of $v$; hence $v$ is itself left-special.
- By induction on $n$ from the base case $u = \mathtt{0}$ (which is $p_1$ and admits all three left extensions `00, 10, 20`), $v$ is a prefix of $\mathbf{w}_{\mathrm{Trib}}$, so $u$ is a prefix of $\sigma_{\mathrm{Trib}}(v) \cdot 0$ and therefore equals $p_n$. Conversely, iterating the suffix permutation from `0` shows every prefix $p_n$ has all three left extensions.
In particular, $|\mathcal{L}_{n+1}(\mathrm{Trib})| - |\mathcal{L}_n(\mathrm{Trib})| = 2$ (so $|\mathcal{L}_n(\mathrm{Trib})| = 2n + 1$, proving linear complexity and aperiodicity), and by reversal closure $\widetilde{p_n} = w_{n-1}\cdots w_0$ is the **unique right-special factor** of length $n$.
- If $u \in X_{\mathrm{Trib}}$ had $u <_{\mathrm{lex}} 0 \cdot \mathbf{w}_{\mathrm{Trib}}$ with first differing index $n \ge 1$, then $0 \cdot p_{n-1}$ would be right-special of length $n$, forcing $0 \cdot p_{n-1} = \widetilde{p_n}$, whose first letter gives $w_{n-1} = 0$, contradicting $0 \le u_n < w_{n-1} = 0$. Hence $\min X_{\mathrm{Trib}} = 0 \cdot \mathbf{w}_{\mathrm{Trib}}$.
- Symmetrically, $u >_{\mathrm{lex}} 2 \cdot \mathbf{w}_{\mathrm{Trib}}$ forces $2 \cdot p_{n-1} = \widetilde{p_n}$, giving $w_{n-1} = 2$, contradicting $2 \ge u_n > w_{n-1} = 2$. Hence $\max X_{\mathrm{Trib}} = 2 \cdot \mathbf{w}_{\mathrm{Trib}}$.
- Finally, since `1` is always preceded by `0`, $01 \cdot \mathbf{w}_{\mathrm{Trib}} \in X_{\mathrm{Trib}}$, so $S(\sigma_{\mathrm{Trib}}(01 \cdot \mathbf{w}_{\mathrm{Trib}})) = \mathtt{102} \cdot \mathbf{w}_{\mathrm{Trib}} \in X_{\mathrm{Trib}}$. If $u \in X_{\mathrm{Trib}} \cap [\mathtt{1}]$ had $u >_{\mathrm{lex}} \mathtt{102} \cdot \mathbf{w}_{\mathrm{Trib}}$ with first differing index $n$, then $n \ge 3$ (as `1` is always followed by `0` and `2` is maximal), so $\mathtt{102} \cdot p_{n-3} = \widetilde{p_n} = w_{n-1} w_{n-2} w_{n-3} \cdots w_0$, forcing $w_{n-3} = 2$ and contradicting $2 \ge u_n > w_{n-3} = 2$.

*(3)* At $L_0 = 3$, the 7 legal words are `001, 010, 020, 100, 101, 102, 201`, with $x_{\min} = a_{\mathtt{001}} = \Theta_b / b$ ($F = 0$), $b_{\mathtt{102}} = \frac{1}{b} + \frac{2}{b^3} + \frac{\Theta_b}{b^3}$ ($F = 1 - \psi^{-3}$), and $x_{\max} = b_{\mathtt{201}} = \frac{2 + \Theta_b}{b}$ ($F = 1$).
- For $b \in \{3, 4, 5, 6\}$: the outward rational $\mathbb{Q}(\psi)$-interval certificate in `verify_track_f1_extremal_discrepancies` checks all $7$ length-$3$ cylinders and certifies that $g(a_{\mathtt{001}})$ strictly minimizes $g(a_w)$ and $g(b_{\mathtt{102}})$ strictly maximizes $g(b_w)$ (including strictly exceeding $g(b_{\mathtt{201}})$ after accounting for all terms $-2/b^3 + (b^2-1)\Theta_b/b^3$). Because $\mathbf{w}_{\mathrm{Trib}}$ is aperiodic with linear complexity $2L + 1$, the low-complexity transcendence theorem ([Adamczewski and Bugeaud 2007](https://annals.math.princeton.edu/2007/165-2/p04), `External input`) implies $\Theta_b$ is transcendental, and its coefficient $(b^2 - 1)/b^3$ in the hybrid formula is nonzero.
- For all $b \ge 7$: every lower endpoint ($w \ne \mathtt{001}$) satisfies $F(a_w) > a_w$ directly: $F(a_{\mathtt{010}}) = \psi^{-4} > 0.087 > 0.022 > \frac{1}{b^2} + \frac{2}{b^3(b-1)} > a_{\mathtt{010}}$, $F(a_{\mathtt{020}}) = \psi^{-4} + \psi^{-2} > 0.38 > 0.043 > a_{\mathtt{020}}$, $F(a_w) \ge \psi^{-1} > 0.54 > 0.15 > a_w$ for $w \in \{\mathtt{100}, \mathtt{101}, \mathtt{102}\}$, and $F(a_{\mathtt{201}}) = 1 - \psi^{-3} > 0.83 > 0.30 > a_{\mathtt{201}}$. Every upper endpoint ($w \ne \mathtt{201}$) satisfies $1 - F(b_w) > x_{\max} - b_w$: for $w \in \{\mathtt{001}, \mathtt{010}, \mathtt{020}\}$, $1 - F(b_w) \ge 1 - \psi^{-1} > 0.45 > 0.30 > x_{\max}$; for $w \in \{\mathtt{100}, \mathtt{101}, \mathtt{102}\}$, $b_w > \frac{1}{b}$ and $\Theta_b < \frac{1}{b^2} + \frac{2}{b^3(b-1)} < 0.022$ give $x_{\max} - b_w < \frac{1 + \Theta_b}{b} \le \frac{1.022}{7} = 0.146 < 0.1607 < \psi^{-3} \le 1 - F(b_w)$. Hence $g(x_{\max}) - g(x_{\min}) = \bigl(1 - \frac{2+\Theta_b}{b}\bigr) - \bigl(-\frac{\Theta_b}{b}\bigr) = 1 - \frac{2}{b}$ for every $b \ge 7$. $\square$

---

### Theorem F1.5 (Sturmian Plateau Expansion and Separation — `Paper proof` + `Finite certificate`)

Let $\mathcal{P}_b := \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, b}; b) = 1 - 1/b\}$ be the base-$b$ Sturmian plateau set from `GF-279`.
1. **Universal base-monotonicity inclusion:** $\mathcal{P}_2 \subseteq \mathcal{P}_3$ (more generally, $\mathcal{P}_b \subseteq \mathcal{P}_{b'}$ for all $2 \le b \le b'$).
2. **Silver mean $\alpha = \sqrt{2} - 1 = [0; \overline{2}]$ lies in $\mathcal{P}_b$ for all $b \ge 2$:** $D_\infty(x_{\sqrt{2}-1, b}; b) = 1 - 1/b$ for **every** integer base $b \ge 2$.
3. **Separation of bounded partial quotients from $\mathcal{P}_2$:** For the quadratic irrational slope $\alpha = \sqrt{3} - 1 = [0; \overline{1, 2}]$ (convergent denominators $q_0 = 1, q_1 = 1, q_2 = 3, q_3 = 4, q_4 = 11, q_5 = 15, \dots$),
   $$
   D_\infty(x_{\sqrt{3}-1, 2};\; 2) > 0.515392279 > \frac{1}{2},
   $$
   whereas for every $b \ge 3$, $D_\infty(x_{\sqrt{3}-1, b}; b) = 1 - 1/b$. Thus bounded partial quotients do **not** suffice for $\alpha \in \mathcal{P}_2$, and **$\mathcal{P}_2 \subsetneq \mathcal{P}_3$**.

**Proof.**
*(1) Monotonicity on $z = 1/b \in (0, 1/2]$:* For any Sturmian slope $\alpha \in (0, 1) \setminus \mathbb{Q}$, every point $x \in \mathrm{supp}(\nu_{\alpha, b})$ encodes a mechanical word $u_n = \lfloor (n+1)\alpha + \rho \rfloor - \lfloor n\alpha + \rho \rfloor$ (or its upper-limit variant). Given two ordered intercepts $0 \le \rho_1 < \rho_2 \le 1$ with words $v <_{\mathrm{lex}} u$, the prefix sums of their digit differences equal $h_n := \sum_{k=0}^{n-1}(u_k - v_k) = \lfloor n\alpha + \rho_2 \rfloor - \lfloor n\alpha + \rho_1 \rfloor \in \{0, 1\}$. Summation by parts expresses the base-$b$ endpoint distance in $z := 1/b$ as
$$
\pi_{1/z}(u) - \pi_{1/z}(v) = \sum_{n=1}^\infty (u_{n-1} - v_{n-1}) z^n = (1 - z) \sum_{n=1}^\infty h_n z^n \qquad (h_n \in \{0, 1\}).
$$
For each $n \ge 1$, $\frac{d}{dz}[(1-z)z^n] = z^{n-1}(n - (n+1)z) \ge 0$ on $0 \le z \le \frac{n}{n+1}$, hence on the entire range $0 \le z \le \frac{1}{2}$. Thus $\pi_b(u) - \pi_b(v)$ is nonincreasing in $b \ge 2$! Since $\alpha \in \mathcal{P}_b$ holds iff $F(x) \ge x - x_{\min}$ and $1 - F(x) \ge x_{\max} - x$ at every $x \in \mathrm{supp}(\nu_{\alpha, b})$ (with $F(x)$ independent of $b$), increasing $b$ weakly shrinks both right-hand sides and preserves the plateau inequalities, proving $\mathcal{P}_b \subseteq \mathcal{P}_{b'}$ for all $2 \le b \le b'$ (in particular $\mathcal{P}_2 \subseteq \mathcal{P}_3$).

*(2)–(3) Quadratic-norm floor, full depth-40 cut refinement, and analytic extension to $b \ge 4$:* For any irrational $\alpha$, $m(L) = \min_{1 \le j \le L} \|j\alpha\|$. For $\alpha = \sqrt{D} - 1$ ($D \in \{2, 3\}$), any integer $m$ nearest to $j\sqrt{D}$ satisfies $|(j\sqrt{D})^2 - m^2| \ge 1$, whence $\|j(\sqrt{D} - 1)\| = |j\sqrt{D} - m| \ge (2j\sqrt{D} + 1/2)^{-1}$. This certifies $m(L) \ge b^{-(L-1)}$ directly for all $L \ge 6$ at $(D, b) = (2, 2)$ (hence all $b \ge 2$) and for all $L \ge 5$ at $(D, b) = (3, 3)$ (hence all $b \ge 3$); direct evaluation of the small rotation cuts certifies $L_0 = 3$ in both regimes. In `verify_track_f1_extremal_discrepancies`, refining **all** rotation cuts $\{-j\alpha \bmod 1 : 0 \le j \le 40\}$ (with certified non-overlapping rational brackets) yields the exact leftmost and rightmost depth-$40$ words of every depth-$L_0$ cylinder:
- For $\sqrt{2} - 1$ at $b \in \{2, 3, 4\}$: the depth-$3$ extremizers `001` and `101` strictly dominate all interior endpoints;
- For $\sqrt{3} - 1$ at $b \in \{3, 4\}$: the depth-$3$ extremizers `011` and `111` strictly dominate all interior endpoints;
- For $\sqrt{3} - 1$ at $b = 2$: the depth-$5$ endpoints for `10110` and `11101` certify $D_\infty(x_{\sqrt{3}-1, 2}; 2) > 0.515392279 > 1/2$, proving $\sqrt{3} - 1 \notin \mathcal{P}_2$.
Finally, to extend the domination from $b = 4$ to **all** $b \ge 4$ (even without using the Sturmian structure of (1)): for any binary words $u >_{\mathrm{lex}} v$ differing first at position $j \ge 1$, the difference $\Delta(z) = \pi_{1/z}(u) - \pi_{1/z}(v)$ satisfies
$$
\Delta'(z) \ge j z^{j-1} - \sum_{k=j+1}^\infty k z^{k-1} = z^{j-1}\!\left(j - \frac{jz}{1-z} - \frac{z}{(1-z)^2}\right) \ge \frac{2}{9} z^{j-1} > 0 \qquad \bigl(0 < z \le \tfrac{1}{4}\bigr),
$$
so every positive endpoint distance $a_w - x_{\min}$ and $x_{\max} - b_w$ is strictly bounded above by its base-$4$ value for all $b \ge 4$. Together with (1), this proves $\sqrt{2}-1 \in \mathcal{P}_b$ ($b \ge 2$), $\sqrt{3}-1 \in \mathcal{P}_b$ ($b \ge 3$), and $\mathcal{P}_2 \subsetneq \mathcal{P}_3$. $\square$

---

## 6. Universal Fiber-Holonomy Scaling Principle and Automatic Dichotomies (Tracks F2 & F3)

### Theorem F2.1 (Universal Fiber-Holonomy Equidistribution Principle & Exact Normality-Order Preservation — `Paper proof`)

Let $(a_n)_{n \ge 0}$ be a $k$-automatic sequence ($k \ge 2$) over $\{0, \dots, b - 1\}$ with uniquely ergodic subshift $(X, S, \mu)$ and atomless pushforward $\nu = \pi_* \mu$, and let $d \ge 1$ satisfy $\gcd(b, d) = 1$. Suppose:
1. *(Skew-product lifting with lifted seed loop)* There exist a finite strongly connected, aperiodic, **$k$-regular** (in-degree $=$ out-degree $= k$ at every vertex) base automaton $S$ with seed state $s_0$, a vector of polynomial sums $\vec{W}_n \in (\mathbb{Z}/d\mathbb{Z})^{r m}$ (encoding the carry remainder $S_n(b) \bmod d$ on the $k$-th power cycle $c_0, \dots, c_{m-1}$ of $b \bmod d$), and maps $F_0, \dots, F_{k-1}$ on $V = (\mathbb{Z}/d\mathbb{Z})^{rm} \times S$ acting on each edge $e : s_1 \to s_2$ of $S$ by an **invertible affine bijection** $\phi_e$ on $(\mathbb{Z}/d\mathbb{Z})^{rm}$, together with a **lifted seed loop** $F_0(v_0) = v_0$ at $v_0 = (\mathbf{0}, s_0)$.
2. *(Projected holonomy surjectivity at every reachable base state)* Let $\Pi : (\mathbb{Z}/d\mathbb{Z})^{rm} \to (\mathbb{Z}/d\mathbb{Z})^r$ be the coordinate projection onto the coordinates used by the block-isolation row below (e.g. coordinate $0$). Assume that for **every reachable base state** $s \in S$, the pure-translation subgroup of the holonomy group at $s$ surjects under $\Pi$ onto $(\mathbb{Z}/d\mathbb{Z})^r$—equivalently, that the pure-translation subgroup at $s_0$ surjects under $\Pi$ onto $(\mathbb{Z}/d\mathbb{Z})^r$ **and** for every reachable base state $s \in S$ there exists a transport path $s_0 \to s$ whose composite linear map respects $\Pi$ with an invertible $r \times r$ block on the projected coordinates.
3. *($k^K$-block isolation)* For arbitrarily large $K$ in the cycle class of $c_0$, $S_{k^K q + j}(b) \bmod d$ ($0 \le j \le k^K - L - 1$) is an affine function of $\Pi(\vec{W}_q) \bmod d$ with primitive linear row mod $d$ plus a term depending only on $(j, s(q))$, while the $L$-word $(a_{k^K q + j + i})_{0 \le i < L}$ depends only on $(j, s(q))$.

Then:
- The empirical orbit measures of $\{b^n (x/d)\}$ converge weakly to the exact $d$-fold uniform tiling $\nu^{(d)} = \frac{1}{d}\sum_{u=0}^{d-1} (T_{u, d})_* \nu$, giving
  $$
  D_\infty\!\left(\frac{x}{d};\; b\right) = \frac{D_\infty(x;\; b)}{d}.
  $$
- **Exact normality-order preservation:** For **every** order $m \ge 1$, $x / d$ is $m$-normal in base $b$ **if and only if** $x$ is $m$-normal in base $b$.

**Proof.** Because every vertex in $S$ has $\deg^+ = \deg^- = k$ and every edge fiber map $\phi_e$ is a bijection on $(\mathbb{Z}/d\mathbb{Z})^{rm}$, every vertex in $V$ has $\deg^+ = \deg^- = k$. In any finite $k$-regular directed graph, the reachable set $O$ from $v_0 = (\mathbf{0}, s_0)$ satisfies $\sum_{v \in O} \deg^-(v) = k|O| = \sum_{v \in O} \deg^+(v)$, so every edge entering $O$ originates inside $O$. Hence $O$ is a single strongly connected, $k$-regular component closed under all inverse lifted edges $\phi_e^{-1}$, and the **lifted seed loop** $F_0(v_0) = v_0$ guarantees aperiodicity. Thus the Markov operator $P = \frac{1}{k}\sum_{i=0}^{k-1} M_{F_i}$ on $O$ is primitive with uniform stationary distribution $\mathrm{Unif}(O)$, and $k$-adic prefix decomposition yields empirical convergence of $(\vec{W}_q, s(q))$ to $\mathrm{Unif}(O)$ at power-saving rate $O(Q^{-\eta})$. Because $O$ is invariant under all lifted edges and their inverses, for every reachable base state $s \in S$ the holonomy pure-translation subgroup at $s$ preserves the fiber $O_s := O \cap ((\mathbb{Z}/d\mathbb{Z})^{rm} \times \{s\})$. Under Hypothesis (2), conjugating the surjective translation subgroup at $s_0$ by a transport path whose linear map respects $\Pi$ with an invertible $r \times r$ block on the projected coordinates produces translations at $s$ that still surject under $\Pi$ onto $(\mathbb{Z}/d\mathbb{Z})^r$ (avoiding any coordinate-swap invisibility). Hence under $\mathrm{Unif}(O)$, the projected vector $\Pi(\vec{W}_q)$ is conditionally **uniform** on $(\mathbb{Z}/d\mathbb{Z})^r$ given $s(q) = s$ for every reachable $s$. On $k^K$-blocks, discarding the final $L$ phases omits fraction at most $L / k^K \to 0$; by Hypothesis (3), the primitive linear row pushes conditional uniformity of $\Pi(\vec{W}_q)$ onto uniform carry remainders $S_{k^K q + j}(b) \bmod d$ independently of the $L$-word, yielding weak convergence to $\nu^{(d)}$ and $D_\infty(x/d; b) = D_\infty(x; b)/d$.

For normality-order preservation: an atomless measure $\nu$ is $m$-normal in base $b$ iff $F(j/b^m) = j/b^m$ for all $0 \le j < b^m$. For $d$ coprime to $b$, write $dj = q b^m + r$ ($0 \le r < b^m$); then $F^{(d)}(j/b^m) = \frac{q + F(r/b^m)}{d}$, so $F^{(d)}(j/b^m) = j/b^m \iff F(r/b^m) = r/b^m$. Because $\gcd(d, b^m) = 1$, $j \mapsto dj \bmod b^m$ is a bijection on $\mathbb{Z}/b^m\mathbb{Z}$, proving exact equivalence of $m$-normality for every $m \ge 1$. $\square$

---

### Theorem F2.2 (Complete Odd-Denominator and Denominator-2 Dichotomy for Rudin–Shapiro $\rho_b / d$ — `Paper proof` + `Finite certificate`)

Let $\rho_b = \sum_{n=0}^\infty a_n b^{-(n+1)}$ be the Rudin–Shapiro constant ($b \ge 2$).
1. **Universal odd-denominator equidistribution (ZERO Fermat-order collapse!):** For **every** base $b \ge 2$ and **every odd** integer $d \ge 1$ with $\gcd(b, d) = 1$ (including all Fermat-order denominators $3, 5, 15, 17, 255, 257, 65537, \dots$),
   $$
   D_\infty\!\left(\frac{\rho_b}{d};\; b\right) = \frac{D_\infty(\rho_b;\; b)}{d},
   $$
   and at $b = 2$, **$\rho_2 / d$ has exact binary normality order $3$ for EVERY odd $d \ge 1$**.
2. **Universal denominator-$2$ ($2$-adic) collapse:** For **every odd** base $b \ge 3$ and $d = 2$, the carry remainder obeys $R_{2m} \equiv \lfloor m/2 \rfloor \pmod 2$ and $R_{2m+1} \equiv \lfloor m/2 \rfloor + a_m \pmod 2$, **literally forbidding** both $(R_n = 0,\, a_n a_{n+1} a_{n+2} a_{n+3} = \mathtt{1111})$ and $(R_n = 1,\, a_n a_{n+1} a_{n+2} a_{n+3} = \mathtt{0000})$. This opens a zero-mass gap around $1/2$ forcing
   $$
   D^-\!\left(\frac{\rho_b}{2};\; b\right) \ge \frac{b - 2}{2(b - 1)} + \frac{1}{b^4} \;>\; \frac{b - 2}{2(b - 1)} + \frac{\rho_b}{b} = \frac{D_\infty(\rho_b;\; b)}{2} \qquad (\text{all odd } b \ge 3),
   $$
   strictly breaking $1/2$-scaling for every odd base $b \ge 3$ (at $b = 3$: $\frac{85}{324} \approx 0.26235 > 0.25427 \approx \frac{1}{2}D_\infty(\rho_3; 3)$).

**Proof.**
*(1)* Set $r_n := (-1)^{a_n}$, $P_n(x) := \sum_{j=0}^{n-1} r_j x^{n-1-j}$, and $Q_n(x) := \sum_{j=0}^{n-1} (-1)^j r_j x^{n-1-j}$. Since $r_{2i} = r_i$ and $r_{2i+1} = (-1)^i r_i$,
$$
\begin{pmatrix} P_{2n}(x) \\ Q_{2n}(x) \end{pmatrix} = \begin{pmatrix} x & 1 \\ x & -1 \end{pmatrix} \begin{pmatrix} P_n(x^2) \\ Q_n(x^2) \end{pmatrix}, \qquad \det \begin{pmatrix} x & 1 \\ x & -1 \end{pmatrix} = -2x,
$$
which is a **unit modulo every odd $d$ coprime to $b$**. Let $c_0, \dots, c_{m-1}$ be the pure squaring cycle of $b \bmod d$; since $c_0^{2^m - 1} \equiv 1 \pmod d$, $\mathrm{ord}_d(c_0) \mid (2^m - 1)$ is **always odd**. Set $s' := d\,\mathrm{ord}_d(c_0)$ (always **odd**!), which is a period of the geometric sums $G_q(c_j) := \sum_{i < q} c_j^i \bmod d$ (note that $\sum_{i < n} b^i \bmod d$ itself can have an even period, e.g. period $2$ at $b = 2, d = 3$, whereas $G_q(c_0)$ has odd period $s'$!). Take the reachable base component $S \subseteq \{+1, -1\} \times \{0, 1\} \times (\mathbb{Z}/s'\mathbb{Z})$ carrying $(r, \mathrm{lb}, \kappa)$ with $\kappa = q \bmod s'$, $2$-regular since $2$ is invertible mod $s'$, with seed $v_0 = (\mathbf{0}, \mathbf{0}, +1, 0, 0)$ satisfying the **lifted seed loop** $F_0(v_0) = v_0$. Every edge of $S$ acts as an invertible affine map on $(\mathbb{Z}/d\mathbb{Z})^{2m}$.

At $s_0 = (+1, 0, 0)$ (reading each $F_0^{-1}$ on the $\mathrm{lb} = 0$ branch), define the loops $H_1 := F_0 F_1 F_0^{-2}$ ($\kappa \mapsto \kappa + 2$, fixes $r$), $H_2 := F_0 H_1 F_0^{-1}$ ($\kappa \mapsto \kappa + 4$, fixes $r$), and $K := F_0 F_1 F_1 F_0^{-3}$ ($\kappa \mapsto \kappa + 6$, flips $r \mapsto -r$). All three have commuting diagonal linear parts ($D_c^2, D_c^4, D_c^6$), so the commutators $C_{\mathrm{same}} := [H_1, H_2]$, $C_{\mathrm{flip}} := [H_1, K]$, and $A(C_{\mathrm{flip}}) = F_0 C_{\mathrm{flip}} F_0^{-1}$ are **pure translations** fixing $(r, \mathrm{lb} = 0, \kappa = 0)$. Direct polynomial evaluation at $x = c_0$ gives:
$$
C_{\mathrm{same}}(x) = \bigl(-2(x^2 - 1),\; 2(x^2 - 1)\bigr), \qquad C_{\mathrm{flip}}(x) = \bigl(2x^4 - 2x^2 + 2x + 2,\; -2x^4 + 2x^2 + 2x - 2\bigr),
$$
with exact determinants (certified in `verify_track_f2_f3_scaling_dichotomies`):
$$
\det\bigl(C_{\mathrm{same}},\, C_{\mathrm{flip}}\bigr) = -8 x (x^2 - 1), \qquad \det\bigl(C_{\mathrm{flip}},\, A(C_{\mathrm{flip}})\bigr)\big|_{x = \pm 1} = \pm 16.
$$
For every odd prime $p \mid d$: if $x^2 \not\equiv 1 \pmod p$ then $\det(C_{\mathrm{same}}, C_{\mathrm{flip}}) \not\equiv 0 \pmod p$; if $x \equiv \pm 1 \pmod p$ then $\det(C_{\mathrm{flip}}, A(C_{\mathrm{flip}})) \equiv \pm 16 \not\equiv 0 \pmod p$. By Nakayama/CRT lifting, the pure-translation subgroup at $s_0$ surjects onto coordinate $0$ ($(\mathbb{Z}/d\mathbb{Z})^2$).

*Coordinatewise-invertible transport:* For any reachable base state $s \in S$, take any forward path $s_0 \to s$ and **pad it with leading $F_0$ self-loops** at $s_0$ until its total length is a multiple of the squaring-cycle length $m$. Because each single edge shifts the cycle coordinate by $+1 \bmod m$ and applies an invertible $2 \times 2$ matrix ($\det = -2c_j$ or $-2 c_j^2$, units mod $d$) on each coordinate block, a padded path of length divisible by $m$ acts on $(\mathbb{Z}/d\mathbb{Z})^{2m}$ via a **block-diagonal** linear map whose $2 \times 2$ block on coordinate $0$ is invertible modulo $d$. Hence Hypothesis (2) of Theorem F2.1 holds at every reachable base state.

*Block isolation:* For $K$ with $b^{2^K} \equiv c_0 \pmod d$, the full-block geometric sum factors as $G_{2^K q + j}(b) \equiv b^j G_{2^K}(b) G_q(c_0) + G_j(b) \pmod d$ (a function of $(j, \kappa)$ alone!), so $2 S_{2^K q + j}^{\mathrm{RS}}(b) = G_{2^K q + j}(b) - P_{2^K q + j}(b) \pmod d$ is affine in $(P_q(c_0), Q_q(c_0))$ with linear row equal to the first row of $-b^j \mathcal{M}_K(b)$, which is **primitive** modulo $d$ because $\det \mathcal{M}_K(b) = (-2)^K b^{2^K - 1} \in (\mathbb{Z}/d\mathbb{Z})^\times$. Meanwhile $(a_{2^K q + j + i})_{0 \le i < L}$ depends only on $(j, r_q, \mathrm{lb}_q)$ for $0 \le j \le 2^K - L - 1$. Theorem F2.1 applies unconditionally (preserving exact binary order $3$ at $b = 2$ by `GF-279` Theorem 4.1 + Theorem F2.1).

*(2)* For odd $b \ge 3$, $R_n \equiv \sum_{j=0}^{n-1} a_j \pmod 2$. Since $a_{2i} + a_{2i+1} \equiv i \pmod 2$, $R_{2m} \equiv \lfloor m/2 \rfloor \pmod 2$ and $R_{2m+1} \equiv \lfloor m/2 \rfloor + a_m \pmod 2$. Because $a_{4k+2} \ne a_{4k+3}$, any run of four equal bits $a_n = a_{n+1} = a_{n+2} = a_{n+3} = c$ must start at $n = 4k + 3$. Then $a_{4k+3} = a_{2k+1} \oplus 1 = c$, $a_{4k+4} = a_{k+1} = c$, and $a_{4k+6} = a_{2k+3} = a_{k+1} \oplus ((k+1) \bmod 2) = c$, forcing $k$ odd. Substituting $k \equiv 1 \pmod 2$ and $a_{2k+1} = 1 - c$ into $R_{4k+3} \equiv k + a_{2k+1} \pmod 2$ yields $R_{4k+3} \equiv c \pmod 2$. Thus $(0, \mathtt{1111})$ and $(1, \mathtt{0000})$ are impossible, leaving the open gap $\bigl(\frac{1}{2}(\frac{1}{b-1} - \frac{1}{b^4}),\, \frac{1}{2} + \frac{1}{2b^4}\bigr)$ of length $\frac{b-2}{2(b-1)} + \frac{1}{b^4}$ completely empty. Since the first nonzero terms of $\rho_b/b$ occur at exponents $5$ and $8$, $\frac{\rho_b}{b} < \frac{1}{b^4}$, strictly proving $D^-(\rho_b/2; b) > D_\infty(\rho_b; b)/2$. $\square$

---

### Theorem F2.3 (Universal Odd-Denominator Scaling for Period-Doubling $\delta_b / d$ — `Paper proof` + `Finite certificate`)

For **every** base $b \ge 2$ and **every odd** integer $d \ge 1$ with $\gcd(b, d) = 1$, the carry remainder of $\delta_b / d$ equidistributes uniformly modulo $d$ independently of every finite word, yielding exact $d$-fold uniform tiling $\nu_{\delta_b}^{(d)}$ and
$$
D_\infty\!\left(\frac{\delta_b}{d};\; b\right) = \frac{D_\infty(\delta_b;\; b)}{d}, \qquad f_1\!\left(\frac{\delta_2}{d};\; 2\right) = \frac{1}{2} - \frac{1}{6d}.
$$

**Proof.** Put $P_n(x) := \sum_{j=0}^{n-1} d_j x^{n-1-j}$ and $U_n(x) := \sum_{i=0}^{n-1} x^{2i}$ (note $U_{n+1}(x) = x^2 U_n(x) + 1$). Since $d_{2i} = 0$ and $d_{2i+1} = 1 - d_i$, we have $P_{2n}(x) = U_n(x) - P_n(x^2)$ and $P_{2n+1}(x) = x P_{2n}(x)$. On the pure squaring cycle $c_0, \dots, c_{m-1}$ of $b \bmod d$, $\mathrm{ord}_d(c_0) \mid (2^m - 1)$ is odd, so $s' := d\,\mathrm{ord}_d(c_0)$ is a common **odd** period for both the $\vec{U}(n) \bmod d$ vectors and the geometric sums $G_n(c_0) \bmod d$. Thus $F_0(\vec{y}, \kappa) = (\vec{U}(\kappa) - S\vec{y},\; 2\kappa)$ and $F_1(\vec{y}, \kappa) = (D_c(\vec{U}(\kappa) - S\vec{y}),\; 2\kappa + 1)$ are global bijections on $(\mathbb{Z}/d\mathbb{Z})^m \times (\mathbb{Z}/s'\mathbb{Z})$, with **lifted seed loop** $F_0(\mathbf{0}, 0) = (\mathbf{0}, 0)$ (since $U_0 = 0$). Directly:
1. $H(\vec{y}, \kappa) := F_1 F_0^{-1}(\vec{y}, \kappa) = (D_c \vec{y},\; \kappa + 1)$;
2. $H_1(\vec{y}, \kappa) := F_0 H F_0^{-1}(\vec{y}, \kappa) = \bigl(\vec{U}(\kappa' + 1) - D_c^2(\vec{U}(\kappa') - \vec{y}),\; \kappa + 2\bigr) = (D_c^2 \vec{y} + \mathbf{1},\; \kappa + 2)$ (from $U_{n+1}(x) - x^2 U_n(x) = 1$);
3. $T(\vec{y}, \kappa) := H_1 H^{-2}(\vec{y}, \kappa) = \bigl(\vec{y} + \mathbf{1},\; \kappa\bigr)$.

Because $T$ shifts **every** coordinate by the unit $+1$ at **every** clock state $\kappa \in \mathbb{Z}/s'\mathbb{Z}$, Hypothesis (2) of Theorem F2.1 holds directly at every base state. For block isolation (Hypothesis (3)): pick $K$ with $b^{2^K} \equiv c_0 \pmod d$. Iterating $P_{2n}(x) = U_n(x) - P_n(x^2)$ $K$ times expresses the full-block carry as
$$
P_{2^K q}(b) \equiv (-1)^K P_q(c_0) + c_K(b)\, G_q(c_0) \pmod d,
$$
where the full-block weights share the geometric-sum factor $G_q(c_0) = \sum_{i < q} c_0^i \bmod d$ (depending only on $\kappa = q \bmod s'$) and the coefficient of $P_q(c_0)$ is $(-1)^K \in (\mathbb{Z}/d\mathbb{Z})^\times$. Furthermore, the Period-Doubling blocks $\sigma_{\mathrm{PD}}^K(0)$ and $\sigma_{\mathrm{PD}}^K(1)$ differ **solely in their final symbol** (at index $2^K - 1$), so for every $0 \le j \le 2^K - L - 1$, both the $L$-word $(d_{2^K q + j + i})_{0 \le i < L}$ and the intra-block contribution $P_{2^K q + j}(b) - b^j P_{2^K q}(b)$ are completely independent of the macro-letter $d_q$. Thus $P_{2^K q + j}(b) \equiv b^j (-1)^K P_q(c_0) + \text{(function of } j, \kappa)$ with unit coefficient $b^j(-1)^K$, and Theorem F2.1 applies unconditionally. At $b = 2$, $F_{\delta_2}(1/2) = \mu([0]) = 2/3$ gives $f_1(\delta_2/d; 2) = 1 - \frac{(d-1)/2 + 2/3}{d} = \frac{1}{2} - \frac{1}{6d}$. $\square$

---

### Theorem F2.4 (Mephisto Waltz $3$-adic Product Cancellation and Zero-Dimension Discrepancy Spectrum — `Paper proof` + `Finite certificate`)

For the signed Mephisto Waltz series $Y_b^{\mathrm{MW}} := \sum_{n=0}^\infty (-1)^{w_n} b^{-n} = \prod_{j=0}^\infty (1 + b^{-3^j} - b^{-2 \cdot 3^j})$ and the cancellation products $D_k^{\mathrm{MW}}(b) := \prod_{j=0}^{k-1} (b^{2 \cdot 3^j} + b^{3^j} - 1)$ (so $D_1^{\mathrm{MW}}(2) = 5$, $D_2^{\mathrm{MW}}(2) = 5 \cdot 71 = 355$):
1. Whenever $d \mid D_k^{\mathrm{MW}}(b)$, setting $B := b^{3^k}$ and $m := D_k^{\mathrm{MW}}(b) / d$ gives the exact zero-carry $3^k$-block cancellation
   $$
   b^{3^k - 1} \frac{Y_b^{\mathrm{MW}}}{d} = m \cdot Y_B^{\mathrm{MW}}.
   $$
2. At $d = D_k^{\mathrm{MW}}(2)$, the limiting extreme discrepancy exists and obeys $D_\infty(Y_2^{\mathrm{MW}} / D_k^{\mathrm{MW}}(2); 2) > 1 - \frac{2k + 2}{3^k} \to 1$ as $k \to \infty$ (all at $\operatorname{Dim}_{FS} = 0$).
3. **Attainable zero-dimension discrepancy spectrum (Track F3):** Across our certified automatic, morphic, and Kempner–Mahler families ($\tau_b/d$, $Y_b/d$, $\rho_b/d$, $\delta_b/d$, $M_b/d$, $Y_b^{\mathrm{MW}}/d$, $\Theta_b$, $x_{\alpha, b}$, $B_b$, together with Track F4's $X_{b,k}$ and $K_{b,c}/p^e$) all at $\operatorname{Dim}_{FS} = 0$, the exact realized discrepancies include both rational sequences ($\{1 - 1/b\}$, $\{1 - 2/b\}$, $\{2/p^e\}$, $\{(1+x_{L-1}-x_0)/L\}$) and transcendental $1/d$-ladders reaching $\inf = 0$ and $\sup = 1$ (with exact attainment of $1$ at Baum–Sweet $B_b$).

**Proof of (1)–(2).** Since $(-1)^{w_n} = (-1)^{\#_2(n)_3}$ (parity of digits equal to $2$ in base $3$), $Y_b^{\mathrm{MW}} = \prod_{j=0}^\infty (1 + b^{-3^j} - b^{-2\cdot 3^j})$. Using $\sum_{j=0}^{k-1} 2 \cdot 3^j = 3^k - 1$, multiplying the first $k$ factors by $b^{3^k - 1}$ gives $D_k^{\mathrm{MW}}(b)$, leaving $\prod_{j \ge k}(1 + b^{-3^j} - b^{-2\cdot 3^j}) = Y_{b^{3^k}}^{\mathrm{MW}}$, proving (1).

For (2), put $M := 3^k$ and $d := D_k^{\mathrm{MW}}(2)$, so $Y_2^{\mathrm{MW}}/d = \sum_{q=0}^\infty (-1)^{w_q} 2^{-(Mq + M - 1)}$. Since $Y_B^{\mathrm{MW}} = \frac{B}{B - 1} - 2 B M_B$ is an affine function of the primitive-substitution constant $M_B$ ($B = 2^M$), each of the $M$ phases $t \bmod M$ pushes forward the atomless primitive-substitution law of $M_{2^M}$ under an affine circle map with finite fibers, so the limiting empirical measure of $\{2^t (Y_2^{\mathrm{MW}}/d)\}$ exists (and $\operatorname{Dim}_{FS} = 0$ follows from sparse block support / aligned block entropy). For any shift $t = Mq + M - 1 + r$ with phase $0 \le r \le M - 2k - 1$ (a fraction $(M - 2k)/M$ of all shifts), every term $0 \le i \le q$ contributes an integer to $2^t (Y_2^{\mathrm{MW}}/d)$, leaving a signed tail of absolute value at most
$$
\varepsilon := \sum_{s=1}^\infty 2^{-(Ms - (M - 2k - 1))} = \frac{2^{-(2k + 1)}}{1 - 2^{-M}}.
$$
Hence the short circular arc $[-\varepsilon, \varepsilon] \bmod 1$ of length $2\varepsilon$ has limiting mass at least $(M - 2k)/M$, yielding
$$
D_\infty\!\left(\frac{Y_2^{\mathrm{MW}}}{D_k^{\mathrm{MW}}(2)};\; 2\right) \ge \frac{M - 2k}{M} - 2\varepsilon > 1 - \frac{2k + 2}{M} \qquad (k \ge 1). \qquad \square
$$

---

## 7. General-Radix Two-Clock Kempner–Mahler, Prime-Power Lifting, Undilated/Signed/Weighted Stern & Gould's Sequence (Tracks F4 & F5)

### Theorem F4.1 (All-Radix Two-Clock-Plus-Constant Kempner–Mahler Arbitrary Exact Order $k \ge 1$ — `Paper proof` + `Finite certificate`)

Let $b \ge 2$ and $k \ge 1$ be arbitrary integers. Put $L := b^k$, $d := b^L - 1$, $c := 3L$, and let $A \in \{1, \dots, b^{L - k} - 1\}$ be the base-$b$ integer of any cyclic radix-$b$ de Bruijn word of order $k$ rotated to begin with `0^k`. Set $C_1 := (b - 1) A$ and $C_2 := d - (b - 1) A$ (both strictly positive integers in $\{1, \dots, d - 1\}$ since $(b-1)A < (b-1)b^{L-k} \le d$). Then
$$
X_{b, k} := \frac{A}{d} + \frac{C_1}{d} \sum_{n=0}^\infty b^{-L c^n} + \frac{C_2}{d} \sum_{n=0}^\infty b^{-2 L c^n}
$$
is irrational, has **exact base-$b$ normality order $k$** with $O_{b,k,h}(\log N)$ fixed-word count error for every prefix $N$ and word length $h$, has $\operatorname{Dim}_{FS}(X_{b,k}; b) = 0$ (`External input`: Bourke–Hitchcock–Vinodchandran 2005), and has exact limiting extreme discrepancy $D_\infty(X_{b,k}; b) = \frac{1 + x_{L-1} - x_0}{L} \in \bigl(\frac{2 - 2/L}{L},\, \frac{2}{L}\bigr)$, where $x_0 < \dots < x_{L-1}$ are the sorted rotations of $A/d$.

> **Falsified conjecture record (pure two-clock obstruction for $b \ge 3$):** An earlier draft of this note conjectured that no pure two-clock series $\frac{1}{d}\sum_{n \ge 0}(C_1 b^{-u c^n} + C_2 b^{-v c^n})$ without the initial constant $A/d$ could remain inside a single rotation orbit $\{b^r A \bmod d\}$ for $b \ge 3$. Adversarial review (`R4-AutomataDiscrepancy-Sol`) refuted that conjecture via an explicit **base-$6$, order-$1$ counterexample**: take $L = 6$, $d = 6^6 - 1 = 46{,}655$, $A = (\mathtt{021534})_6 = 3{,}010$, $u = 1$, $v = 6$, $c = 12$, $C_1 = 18{,}060$, and $C_2 = 28{,}595$. Here the reduced modulus is $d / \gcd(A, d) = 31$ and $6 + 6^5 \equiv 1 \pmod{31}$; starting from $H = 0$, the first two events ($e_{0,1} = 1, e_{0,2} = 6$) send the head $0 \mapsto 3{,}010 \mapsto 31{,}605 = 6^5 A \bmod d$, and for all $n \ge 1$ both exponents ($12^n, 6 \cdot 12^n$) are multiples of $L = 6$ with strictly interlaced ordering $6 \cdot 12^{n-1} < 12^n < 6 \cdot 12^n$, alternating the head between $3{,}010$ and $31{,}605$—both inside the single rotation orbit of $A$! (Verified in `verify_track_f4_f5_kempner_stern_gould`.) The constant-plus-two-clock construction of Theorem F4.1 remains valid for every radix $b \ge 2$ and every order $k \ge 1$.

**Proof of Theorem F4.1.** Before $n = 0$, the head is $A \bmod d$. Since $L \mid L c^n$ and $L \mid 2L c^n$ for every $n \ge 0$, event 1 at $L c^n$ adds $C_1 = (b - 1)A$ taking $A \mapsto bA \bmod d$, and event 2 at $2L c^n$ adds $C_2 \equiv -(b - 1)A$ returning $bA \mapsto A \bmod d$. Strict ordering $2L c^{n-1} < L c^n < 2L c^n$ holds for all $n \ge 1$ since $c = 3L \ge 6 > 2$. Both heads $A$ and $bA$ are nonzero and generate the exact same rotation orbit of the order-$k$ de Bruijn cycle.

*Direct irrationality:* Multiplying $X_{b,k}$ by $d$ and shifting by $b^{e_m}$ to successive event positions makes the accumulated past an integer while the strictly positive remainder is $O(b^{-(e_{m+1} - e_m)}) \to 0$ as $m \to \infty$, which is impossible for any rational number (whose shifted fractional parts take finitely many values and cannot converge to $0$ without vanishing).

*Guarded word counts and exact order $k$:* Because exponents are distinct and coefficients are bounded by $d$, the positive tail at any shift $t$ at distance $\ge J$ before the next event has a uniform geometric bound $O(b^{-J})$. For each fixed word length $h \ge 1$, choose a constant guard $J = J(b, k, h)$ so this tail is strictly below $1/(d b^h)$ (the minimum distance from any interior orbit point $b^r A / d$ to a $b^{-h}$-cylinder cut). On each gap, discarding the last $J$ shifts and counting complete $L$-rotations leaves $O_{b,k,h}(1)$ error per gap; summing over the $O(\log N)$ gaps up to $N$ (including the partial final gap) yields $O_{b,k,h}(\log N)$ error. Since the de Bruijn cycle visits every length-$k$ word once ($b^k = L$ words) and at most $L < b^{k+1}$ words of length $k + 1$, $X_{b,k}$ has exact base-$b$ normality order $k$.

*Exact two-endpoint discrepancy:* Retaining both left and right limits at each of the $L$ uniform atoms $x_0 < \dots < x_{L-1}$, there is exactly one site per $b^{-k}$-cylinder ($x_i = (i + r_i)/L$ with $r_i = b^k x_i - i \in (0, 1)$), and the map $x \mapsto \{b^k x\}$ permutes the orbit, hence permutes the residuals $r_i$ (forcing $x_0 < 1/L$ and $x_{L-1} > 1 - 1/L$). Evaluating the maximal circular excess over all pairs $(x_i, x_j)$ gives $D_\infty(X_{b,k}; b) = \frac{1 + x_{L-1} - x_0}{L} \in \bigl(\frac{2 - 2/L}{L},\, \frac{2}{L}\bigr)$. $\square$

---

### Theorem F4.2 (Prime-Power Primitive-Root Kempner–Mahler Lifting — `Paper proof` + `Finite certificate`)

Let $b, c \ge 2$ be integers and $p$ an odd prime such that $b$ is a primitive root modulo $p^2$ (hence modulo $p^e$ for every $e \ge 1$). Suppose the head sequence $H_n$ of $K_{b, c} / p = \frac{1}{p}\sum_{n \ge 0} b^{-c^n}$ avoids $0 \bmod p$ for all $n \ge 0$. Then for **every integer $e \ge 1$**:
1. $K_{b, c} / p^e$ has **zero polygon oscillation** (all base-$b$ word frequencies converge and equal those of the uniform measure on the $\varphi(p^e)$ unit fractions $\{u / p^e : p \nmid u\}$);
2. $K_{b, c} / p^e$ has **exact base-$b$ normality order $\kappa = \max\{k : b^k \mid p - 1\}$** (preserved across all powers $e \ge 1$);
3. $K_{b, c} / p^e$ has **exact limiting extreme discrepancy** $D_\infty(K_{b, c}/p^e; b) = \frac{2}{p^e} \to 0$ as $e \to \infty$.

In particular (certified in `verify_track_f4_f5_kempner_stern_gould`), **$K_{2, 2} / 37^e$** (zero-free preperiod/cycle lengths $2/6$, $2^{36} \equiv 38 \pmod{37^2}$) has exact binary normality order $2$ and discrepancy $2/37^e$, and **$K_{3, 2} / 163^e$** (preperiod/cycle lengths $1/54$, $3^{162} \equiv 10{,}596 \pmod{163^2}$) has exact ternary normality order $4$ and discrepancy $2/163^e$, for **every $e \ge 1$**.

**Proof.** Because $H_n \bmod p^e$ reduces modulo $p$ to the head sequence of $K_{b,c}/p$, zero-avoidance mod $p$ forces $p \nmid H_n$ for all $n \ge 0$ at every $e \ge 1$. Since $b$ is a primitive root mod $p^e$, every head $H_n$ generates the entire unit orbit $(\mathbb{Z}/p^e\mathbb{Z})^\times$, so all unit fractions have equal multiplicity up to bounded edge error in each long gap, eliminating polygon oscillation. For discrepancy, in units of $p^{-e}$, at any unit site $x = (mp + j)/p^e$ ($0 \le m < p^{e-1}$, $1 \le j \le p - 1$), the left and right cumulative excesses $p^e(F(x^\pm) - x)$ equal $(j - p)/(p - 1)$ and $j/(p - 1)$ respectively (independent of $m$!). Their exact extrema over all $1 \le j \le p - 1$ are $-1$ (at $j = 1$, left limit) and $+1$ (at $j = p - 1$, right limit), yielding $D_\infty = (1 - (-1))/p^e = \frac{2}{p^e}$, including for arcs crossing block boundaries $m/p^{e-1}$. For exact order $\kappa$: write $p = 1 + m b^k$ and $p^{e-1} = q b^k + 1$ whenever $b^k \mid (p - 1)$; for every $1 \le j < b^k$,
$$
\left\lfloor \frac{j p^e}{b^k} \right\rfloor - \left\lfloor \frac{j p^{e-1}}{b^k} \right\rfloor = (j p q + j m) - j q = j \cdot \frac{p^{e-1}(p - 1)}{b^k},
$$
proving exact $k$-normality, while $b^{\kappa+1} \nmid p^{e-1}(p - 1) = \varphi(p^e)$ excludes order $\kappa + 1$ by the total site count and coprimality. $\square$

---

### Theorem F5.1 (Signed, Weighted, and Undilated Stern Partial Sums — `Paper proof` + `Finite certificate`)

Let $s(n)$ be Stern's diatomic sequence and $H(n) = \sum_{j < n} s(j)$ with `GF-277`'s all-modulus density $p_d(r)$.
1. **Signed (alternating) Stern partial sums:** Put $H_\pm(n) := \sum_{j < n} (-1)^j s(j)$. Then identically for every $m \ge 0$,
   $$
   H_\pm(2m) = -H(m + 1), \qquad H_\pm(2m + 1) = -H(m).
   $$
   Hence $H_\pm(n) \equiv r \pmod d$ has exact natural density $p_d(-r)$ with power-saving error $O_d(N^{1-\eta_d})$ (literally excluding $1 \bmod 4$). Consequently, for **every odd $d \ge 3$ and every $k \ge 2$**, the signed Stern series $X^\pm := \frac{1}{d}\sum_{n \ge 1} (-1)^n s(n) 2^{-o n^k}$ ($o = \mathrm{ord}_d(2)$) is **unconditionally binary simply normal of exact order $1$** ($f_0 = f_1 = \frac{1}{2}$, $f_{01} \ne \frac{1}{4}$), with limiting extreme discrepancy $\frac{1}{d}$ ($3 \nmid d$) or $\frac{5}{4d}$ ($3 \mid d$).
2. **Weighted period-$2$ Stern dichotomy:** For integers $\alpha, \beta$, set $H_{\alpha, \beta}(n) := \sum_{j < n} w_j s(j)$ ($w_{2i} = \alpha, w_{2i+1} = \beta$). Then identically
   $$
   H_{\alpha, \beta}(2m) = (\alpha + 2\beta) H(m) + \beta s(m), \qquad H_{\alpha, \beta}(2m + 1) = (\alpha + 2\beta) H(m) + (\alpha + \beta) s(m).
   $$
   At $d = 1$, $H_{\alpha, \beta}(n) \bmod 1$ is trivially uniform; for any $d > 1$ with $\alpha = \beta = 0$, $H_{0,0} \equiv 0$ collapses identically. For every $d > 1$ with $\gcd(d, 6) = 1$, $H_{\alpha, \beta}(n)$ is **uniformly distributed modulo $d$** (with power-saving error) **if and only if** $\gcd(\alpha + 2\beta, d) = 1$: sufficiency follows from `GF-277`'s independence of $H(m)$ from $(s(m), s(m+1)) \bmod d$, while for necessity any prime $p \mid \gcd(\alpha + 2\beta, d)$ reduces $H_{\alpha, \beta}(n) \bmod p$ to $\pm \beta s(m) \bmod p$, which either vanishes identically ($p \mid \beta$) or collapses to a scaled Stern value whose zero density is $\frac{1}{p+1} \ne \frac{1}{p}$ (`External input`: Reznick 2008).
3. **Resolution of `GF-277`'s undilated Stern open problem under order-$2$ (all $k \ge 2$) and order-$4$ (even $k \ge 2$) restrictions:**
   - Whenever $d \ge 3$ is an odd divisor of $b + 1$ (so $\mathrm{ord}_d(b) = 2$, $b \equiv -1 \pmod d$, e.g. $b = 2, d = 3$) and $k \ge 2$ is **any** integer, $b^{-n^k} \equiv (-1)^n \pmod d$, so the **undilated** Stern series $X_{b, d, k}^{\mathrm{undil}} := \frac{1}{d}\sum_{n \ge 1} s(n) b^{-n^k}$ has the exact same oriented site law, word frequencies, and limiting discrepancy as `GF-277` (at $b = 2, d = 3$: $f_0 = 5/8$, $D_\infty = 5/12$ for all $k \ge 2$).
   - Whenever $d \ge 3$ is an odd divisor of $b^4 - 1$ ($\mathrm{ord}_d(b) \mid 4$) with $\gcd(b + 2, d) = 1$ (and either $3 \nmid d$, or $3 \parallel d$ with $b \equiv -1 \pmod 3$) and $k \ge 2$ is **even**, $b^{-n^k}$ takes value $1$ on even $n$ and $b^{-1}$ on odd $n$, so $\alpha + 2\beta \equiv b^{-1}(b + 2)$ is a unit mod $d$ away from $3$ (and at $3 \parallel d$ with $b \equiv -1 \pmod 3$, the mod-$3$ component is the reflected Stern summatory law $p_3(-r) = p_3(r)$, CRT-independent of the $\gcd(\cdot, 6) = 1$ component by `GF-277`'s suffix argument); hence $X_{b, d, k}^{\mathrm{undil}}$ again realizes the exact `GF-277` site law (with **positively oriented** zero sites despite signed modular residues, because the actual series coefficients $s(n) > 0$ are strictly positive!). In particular, for $b = 2$ and every even $k \ge 2$, the undilated Stern series $\frac{1}{d}\sum_{n \ge 1} s(n) 2^{-n^k}$ has exact binary $(f_0, D_\infty) = (5/8, 5/12)$ at $d = 3$, $(3/5, 1/5)$ at $d = 5$, and $(21/40, 1/12)$ at $d = 15$ (corroborated by direct integer long division in `verify_track_f4_f5_kempner_stern_gould`).

**Proof.** Substitute $s(2i) = s(i)$ and $s(2i+1) = s(i) + s(i+1)$ into $\sum_{i=0}^{m-1} (\alpha s(2i) + \beta s(2i+1))$ using $s(0) = 0$ to obtain both exact identities immediately.

For (1)'s exact order $1$ and discrepancy: each parity of $n$ samples the same summatory law $p_d(-r)$ (since $H_\pm(2m) = -H(m+1)$ and $H_\pm(2m+1) = -H(m)$), so the positive-tail and negative-tail zero rows have equal mass $\frac{1}{2} p_d(0)$, and reflection symmetry $p_d(-r) = p_d(r)$ gives simple normality ($f_0 = f_1 = 1/2$). For $3 \nmid d$, every site has uniform mass $1/d$, so $f_{01}$ is an integer multiple of $1/d$ and cannot equal $1/4$ ($d$ odd), while the circular discrepancy of uniform sites is $1/d$. For $3 \mid d$, the interior sites $r \in (d/4, d/2)$ carry masses $p_d(-r) = \frac{3}{4d}$ ($3 \mid r$) and $\frac{9}{8d}$ ($3 \nmid r$); direct counting yields $f_{01} = \frac{1}{4} + \frac{3}{8d}$ when $d \equiv 3 \pmod{12}$ and $f_{01} = \frac{1}{4} - \frac{3}{8d}$ when $d \equiv 9 \pmod{12}$, never $1/4$ (proving exact order $1$). For circle discrepancy (combining both sides of $0$ as a single atom of mass $p_d(0)$), the scaled excess pattern $8d(p_d(-r) - 1/d)$ repeats $(-2, 1, 1)$, whose maximum consecutive arc sum is $+2$, giving $D_\infty = \frac{1}{d} + \frac{2}{8d} = \frac{5}{4d}$.

For (3), over each gap $[n^k, (n+1)^k)$ of length $\Delta_n = \Theta(n^{k-1})$, the clock residues $t \bmod o$ ($o \mid 4$) occur with counts differing by at most $O(1)$ across classes, contributing $O(M) = o(M^k)$ total error, and `GF-277`'s summation-by-parts transfer completes the proof. $\square$

---

### Theorem F5.2 (All-Modulus Partial-Sum Classification and Digit Laws for Gould's Sequence — `Paper proof` + `Finite certificate`)

Let $g(n) := 2^{s_2(n)}$ ($n \ge 0$) be Gould's sequence (number of odd entries in row $n$ of Pascal's triangle), and let $H_G(n) := \sum_{j=0}^{n-1} g(j)$.
1. **Exact odd-modulus density classification:** Write any odd $d \ge 1$ as $d = 3^e m$ with $\gcd(m, 6) = 1$. Then the natural density of $H_G(n) \equiv r \pmod d$ exists with power-saving error $O_d(N^{1-\eta_d})$ and factors via CRT as $p_d^{\mathrm{Gould}}(r) = \frac{1}{m} p_{3^e}^{\mathrm{Gould}}(r \bmod 3^e)$, where $p_1^{\mathrm{Gould}} = 1$ and for $e \ge 1$,
   $$
   p_{3^e}^{\mathrm{Gould}}(r) = \begin{cases}
   2^{-e} & \text{if } 3^e \mid r, \\[4pt]
   \dfrac{1}{2^{t+2} \cdot 3^{e - 1 - t}} & \text{if } v_3(r) = t \in \{0, 1, \dots, e - 1\}.
   \end{cases}
   $$
   In particular, $H_G(n)$ is uniformly distributed modulo $d$ **if and only if** $\gcd(d, 6) = 1$.
2. **Complete even-modulus classification ($d = 2m$ odd vs $4 \mid d$):**
   - For all $n \ge 1$, $H_G(n) \equiv 1 \pmod 2$. Consequently, for every **twice-odd** modulus $d = 2m$ ($m$ odd), the natural density of $H_G(n) \equiv r \pmod{2m}$ exists with power-saving error and equals $p_m^{\mathrm{Gould}}(r \bmod m)$ for odd $r$ and $0$ for even $r$.
   - Modulo $4$, $H_G(n) \equiv 1 + 2 \lfloor \log_2(n - 1) \rfloor + 2 \pmod 4$ ($n \ge 2$) is constant on dyadic shells $[2^r + 1, 2^{r+1}]$, so its empirical frequency of $1 \bmod 4$ has **no natural density** and oscillates across the entire closed cluster interval $[1/3, 2/3]$ (attaining $\frac{2 \cdot 2^k + 1}{3 \cdot 2^k} \to 2/3$ at $N = 2^{2k}$ and $\frac{2^k + 2}{3 \cdot 2^k} \to 1/3$ at $N = 2^{2k+1}$). Consequently, for **every modulus $d$ with $4 \mid d$**, $H_G(n) \bmod d$ fails to have a natural density (at least one residue mod $d$ fails to converge because its mod-$4$ projection does).
3. **Polynomial-gap Gould digit laws:** For coprime $b, d \ge 2$ with $d$ odd, $o = \mathrm{ord}_d(b)$, and $k \ge 2$, the irrational number $G_{b, d, k} := \frac{1}{d}\sum_{n \ge 0} 2^{s_2(n)} b^{-o n^k}$ has exact computable overlapping word frequencies and limiting extreme discrepancy. At $b = 2$ and odd $d \ge 3$:
   - if $3 \nmid d$: $f_0 = \frac{1}{2} + \frac{1}{2d}$, $D_\infty = \frac{1}{d}$;
   - if $3 \parallel d$: $f_0 = \frac{1}{2} + \frac{3}{4d}$, $D_\infty = \frac{3}{2d}$ (giving exact **$f_0 = 3/4, D_\infty = 1/2$** at $d = 3$; note that the mod-$3$ **head** biases at $0 \bmod 3$ of Gould ($1/2 > 1/3$) and Stern ($1/4 < 1/3$) have opposite signs, while both corresponding binary digit-$0$ biases $3/4$ and $5/8$ are positive).

**Proof.**
*(1)* The recursion $g(2n) = g(n)$, $g(2n+1) = 2g(n)$ gives $H_G(2n) = 3 H_G(n)$ and $H_G(2n+1) = 3 H_G(n) + g(n)$, i.e. $L(g, h) = (g, 3h)$ and $R(g, h) = (2g, 3h + g)$ from $(1, 0)$. On the invertible component $(g \bmod d, h \bmod m)$ ($\gcd(m, 6) = 1$), both $L$ and $R$ are global bijections with lifted self-loop $L(1, 0) = (1, 0)$, and composing right to left yields the **two-line commutator**
$$
L R L^{-1} R^{-1}(g, h) = (g,\; h + g).
$$
Since $g \in \langle 2 \rangle \le (\mathbb{Z}/d\mathbb{Z})^\times$ is a unit mod $m$, $\langle L R L^{-1} R^{-1} \rangle$ acts transitively on every $\mathbb{Z}/m\mathbb{Z}$-fiber, proving exact uniformity of $h \bmod m$ independently of $g \bmod d$ with power-saving error $O_d(N^{1-\eta_d})$. For $3^e$ ($e \ge 1$), write $n = 2^e u + j$ ($0 \le j < 2^e$); then $H_G(2^e u + j) = 3^e H_G(u) + 2^{s_2(u)} H_G(j) \equiv 2^{s_2(u)} H_G(j) \pmod{3^e}$ (so appending the $e$-bit suffix $j$ kills the earlier height mod $3^e$ while acting bijectively on the height mod $m$). Because $2$ is a primitive root modulo $3^e$ and $s_2(u)$ equidistributes uniformly mod $\varphi(3^e) = 2 \cdot 3^{e-1}$ at power-saving rate (independently of $h \bmod m$), $2^{s_2(u)} \bmod 3^e$ is uniform on $(\mathbb{Z}/3^e\mathbb{Z})^\times$. By induction on $j \ge 1$ from $H_G(2j) = 3 H_G(j)$ and $H_G(2j+1) = 3 H_G(j) + g(j)$ ($3 \nmid g(j)$), we have $v_3(H_G(j)) = v_2(j)$ identically. Among $1 \le j < 2^e$, exactly $2^{e-1-t}$ indices have $v_2(j) = t$ ($0 \le t < e$), spreading uniformly across the $2 \cdot 3^{e-1-t}$ residues of valuation $t$ modulo $3^e$ to yield $\frac{2^{e-1-t}/2^e}{2 \cdot 3^{e-1-t}} = \frac{1}{2^{t+2} 3^{e-1-t}}$, while $j = 0$ gives mass $2^{-e}$ to $0 \bmod 3^e$.

*(2)* Only $j = 0$ has $s_2(j) = 0$ ($g(0) = 1$) and only powers of two $j = 2^r$ have $s_2(j) = 1$ ($g(2^r) = 2$); all other $g(j)$ are multiples of $4$. This proves $H_G(n) \equiv 1 \pmod 2$ for all $n \ge 1$ (giving the twice-odd law directly by pairing odd parity with (1)). Modulo $4$, the count of $1 \bmod 4$ is the alternating sum of dyadic shell lengths plus a bounded initial correction; within each dyadic shell $[2^r + 1, 2^{r+1}]$ the running proportion is monotone and changes by $O(1/N)$ per step, so its set of cluster points is the entire closed interval $[1/3, 2/3]$, which immediately excludes convergence modulo any $d$ divisible by $4$.

*(3)* Since $1 \le g(n) = 2^{s_2(n)} \le n + 1$, `GF-277`'s logarithmic tail-guard and summation-by-parts transfer applies verbatim; at $3 \parallel d$, multiplying $p_d(r) - 1/d$ by $4d$ gives the cyclic pattern $(+2, -1, -1)$ repeated, whose maximum consecutive arc sum is $+2$, yielding $D_\infty = \frac{1}{d} + \frac{2}{4d} = \frac{3}{2d}$ (at $d = 3$, the positive zero site of mass $1/2$ and the interior site $1/3$ of mass $1/4$ give $f_0 = 3/4$, and the largest circular excess is the mass $1/2$ of the atom at $0$, giving $D_\infty = 1/2$). $\square$

---

## 8. Complete Evidence & Verification Ledger

All finite certificates are verified by `python -B scripts/phase43_automata_discrepancy_gemini.py` (strict zero-float AST self-audit `PASS` with 9 negative controls rejected; `34,766` checks in default mode, `35,448` checks with `--full-200k`).

| Result | Headline Statement | Evidence Label | Verifier Section & Checks |
|---|---|---|---|
| **Thm. E1.1–E1.2** | Besicovitch linear independence + universal mixed-degree multi-clock algorithm (per-residue merging, pre-cutoff finite head preservation, Subleading Polynomial Splitting, cross-degree Haar equidistribution, $K_{\min}$ containment) | `Paper proof` + `Finite certificate` (`External input`: Kummer theory in E1.1) | `verify_track_e1_e2_higher_degree` (`1,608` checks) |
| **Thm. E2.1–E2.2** | Non-extreme-word rationality, every integer degree $D \ge 2$ at 2 clocks ($1 - 2^{-(1+1/r)}$), $r$-simplex figurate family $\frac{1}{2(r!)^{1/r}}$, power degrees $r^k$ (prime-power $p^k$ for prime $r$), mixed-degree, splitting & cancellation checks | `Paper proof` + `Finite certificate` (`External input`: Bertrand for $r!$; Kummer/ramification) | `verify_track_e1_e2_higher_degree` (included above) |
| **Thm. E3.1–E3.2** | Half-period bound $v_2(o) \ge \max(2, \lceil (k+1)/2 \rceil)$, exponent-cap peeling & eligible-peel insertion criterion, **minimal undilated order-2 witness $d = 164{,}365 = 5 \cdot 71 \cdot 463$** (unique $\le 200{,}000$), infinite order-2 family $2^b 5^a 71 \cdot 463 M$ | `Paper proof` + `Finite certificate` | `verify_track_e3_e4_theta_euler` (`24,988` default / `25,670` `--full-200k`) |
| **Thm. E4.1–E4.2** | Universal zero-row (with full odd-$q$/$2^a$ CRT closure proof) & odd-order obstructions for $P(D)E/d$, $P(D)E^3/d$; all-degree exclusions at $d \in \{3, 5, 9, 15\}$ ($E^2, E^4$ digit laws explicitly `Open`) | `Paper proof` + `Finite certificate` | `verify_track_e3_e4_theta_euler` (included above) |
| **Thm. F1.1–F1.5** | Algorithmic endpoint criterion; exact discrepancies of Period-Doubling $\delta_b$, Mephisto Waltz $M_b$ (order $2$), Tribonacci $\Theta_b$ (two-regime $b \in \{3..6\}$ vs $1-2/b$ for $b \ge 7$), Baum–Sweet $B_b$ ($= 1$), universal $\mathcal{P}_2 \subseteq \mathcal{P}_3$, Silver mean ($\in \mathcal{P}_b$) vs $\sqrt{3}-1$ ($\notin \mathcal{P}_2$, $\in \mathcal{P}_{b \ge 3}$) | `Paper proof` + `Finite certificate` (`External input`: transcendence & $\operatorname{Dim}_{FS}$) | `verify_track_f1_extremal_discrepancies` (`232` checks) |
| **Thm. F2.1–F2.4** | Universal Fiber-Holonomy Principle (lifted seed loop + per-state surjectivity/invertible transport) & exact normality-order preservation; Rudin–Shapiro odd-$d$ ($1/d$-scaling & order $3$) and $d=2$ ($2$-adic collapse) dichotomy; Period-Doubling universal odd-$d$ scaling; Mephisto Waltz $3^k$-block cancellation | `Paper proof` + `Finite certificate` | `verify_track_f2_f3_scaling_dichotomies` (`150` checks) |
| **Thm. F4.1–F4.2** | All-radix two-clock-plus-constant Kempner–Mahler $X_{b,k}$ (plus verified base-$6$ pure two-clock counterexample refuting the earlier $b \ge 3$ obstruction conjecture); prime-power primitive-root lifting $K_{b,c}/p^e$ ($37^e, 163^e$) | `Paper proof` + `Finite certificate` | `verify_track_f4_f5_kempner_stern_gould` (`7,788` checks) |
| **Thm. F5.1–F5.2** | Signed Stern binary simple normality (exact order $1$, $D_\infty = 1/d$ or $5/(4d)$), weighted Stern iff dichotomy, undilated Stern resolution ($\mathrm{ord}_d(b) \mid 2$ all $k$, $\mathrm{ord}_d(b) \mid 4$ even $k$: $d = 3, 5, 15$ at $b = 2$); Gould partial-sum all-modulus law ($d$ odd, $2m$ twice-odd, $4 \mid d$ non-convergence with mod-$4$ oscillation $[1/3, 2/3]$), and digit laws ($3/4, 1/2$ at $d = 3$) | `Paper proof` + `Finite certificate` (`External input`: Reznick 2008 for collapsed weighted Stern) | `verify_track_f4_f5_kempner_stern_gould` (included above) |

---

## 9. Provisional Literature Context

- **Linear independence of radicals:** [Besicovitch (1940)](https://doi.org/10.1112/jlms/s1-15.1.3) (*J. London Math. Soc.* 15, 3–6), Mordell (1953), and Boreico (2008, *Harvard College Math. Rev.* 2(1)); Theorem E1.1 gives a concise proof using standard Kummer theory adapted to the pure-radical frequency algebra.
- **Combinatorics on words & automatic constants:** Period-Doubling, Mephisto Waltz, Tribonacci (Arnoux–Rauzy / Rauzy fractal, Droubay–Justin–Pirillo 2001), Baum–Sweet, Rudin–Shapiro, and Sturmian words are classical (Allouche–Shallit 2003; Lothaire 2002; Queffélec 2010). Transcendence commentary relies on Mahler (1929), Ferenczi–Mauduit (1997), and [Adamczewski–Bugeaud (2007)](https://annals.math.princeton.edu/2007/165-2/p04) (*Ann. of Math.* 165, Thms. 1.1 & 1.3). Finite-state strong dimension $\operatorname{Dim}_{FS} = 0$ relies on [Bourke–Hitchcock–Vinodchandran (2005)](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf#page=1) (Thm. 5.10).
- **Stern & Gould sequences:** Reznick (2008) and Northshield (2022) treat modular distributions of Stern values; Gould's sequence $2^{s_2(n)}$ and its summatory function are classical in Pascal-triangle combinatorics (Stolarsky 1977; Allouche–Shallit 2003). Subject to independent human peer review and comprehensive bibliographic search, the mixed-degree multi-clock digit-frequency theory (including Subleading Polynomial Splitting), the minimal undilated $\phi(-1/2)/164{,}365$ exact order-2 witness and infinite order-2 family, the exact discrepancies of $\delta_b, M_b, \Theta_b$ (two-regime transition at $b = 7$), the odd-$d$ / denominator-$2$ Rudin–Shapiro dichotomy, the universal Period-Doubling $T = (y+1, k)$ scaling law, prime-power Kempner–Mahler lifting, undilated Stern order-$2$/order-$4$ laws, and Gould partial-sum all-modulus digit laws appear to be new (priority provisional).
