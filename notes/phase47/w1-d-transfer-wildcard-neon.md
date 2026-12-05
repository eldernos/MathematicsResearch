# Phase 47 · Wave 1 · Lane D — Residue-class Bernoulli floor transfer and the exact frequency spectrum of GF-432

Branch `research/phase-47-cross-radix-digit-laws` (base commit `8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a`). Author: Antigravity / Gemini 4 Neon (Lane D). Cross-model review is not independent human peer review. Evidence labels follow `AGENTS.md`: **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, and **Open**. No files in `docs/registry/`, `docs/benchmarks/`, or `README.md` were edited. Companion exact verifier (zero floats, zero `assert` statements): [phase47_d_transfer_wildcard_neon.py](../../scripts/phase47_d_transfer_wildcard_neon.py).

## Headline Theorems

1. **Modulo-$t$ Residue-Class Floor and Discrepancy Preservation (Theorem D1.1, Paper proof).** Let $b \ge 2$ be an integer, $x \in \mathbb{R}$, $t \ge 1$ an integer modulus, $a \in \{0,\dots,t-1\}$ a fixed residue class, and $\{I_m\}$ any growing family of contiguous integer intervals $|I_m| \to \infty$ (in particular prefixes $[0, N)$). The set of absolutely continuous masses (equivalently, uniform Bernoulli floors) of the weak-* cluster points of the sampled orbit measures along $n \equiv a \pmod t$ coincides **identically** with that of the full orbit:
   $$
   \bigl\{\mathrm{ac}(\nu) : \nu \in \mathcal{C}_{t,a}(x; b)\bigr\}
   \;=\;
   \bigl\{\mathrm{ac}(\mu) : \mu \in \mathcal{C}(x; b)\bigr\}.
   $$
   Consequently, if $\liminf_{N\to\infty} f_w(N; x, b) \ge \rho b^{-L}$ for every length-$L$ base-$b$ word $w$ (equivalently $\mathrm{ac}(\mu) \ge \rho$ for all $\mu \in \mathcal{C}(x; b)$), then for every fixed $t \ge 1$, $a \in \{0,\dots,t-1\}$, $L \ge 1$, and $w \in \{0,\dots,b-1\}^L$,
   $$
   \liminf_{N\to\infty}
   \frac{\#\{0 \le n < N : n \equiv a \pmod t,\; \lfloor b^L \{b^n x\} \rfloor = w\}}
        {\#\{0 \le n < N : n \equiv a \pmod t\}}
   \;\ge\; \frac{\rho}{b^L},
   \qquad
   D^+_{t,a}(x; b) \le 1 - \rho,
   $$
   and if $\sup_{\mu \in \mathcal{C}(x; b)} \mathrm{ac}(\mu) \ge \sigma$, then $\limsup_{N\to\infty} f_{w,t,a}(N; x, b) \ge \sigma b^{-L}$ and $D^-_{t,a}(x; b) \le 1 - \sigma$.

2. **Concrete Synthesis for $y = \alpha_{3,5}/7 + \sum_{j \ge 2} 6^{-j!}$ in Radix 6 (Theorem D1.2, Lean-supported paper proof).** Combining **GF-365** (`NormalityChecker.CrossRadixStoneham.stoneham_35_radix6`, **Kernel-verified**), **GF-181** (Theorem I3.1 / I2.2, prior project work, **Paper proof**), and Theorem D1.1, for $y = \frac{1}{7}\alpha_{3,5} + \sum_{j \ge 2} 6^{-j!}$ in base $6$, every fixed $t \ge 1$, every residue class $a \in \{0,\dots,t-1\}$, every $L \ge 1$, and every radix-$6$ word $w \in \{0,\dots,5\}^L$,
   $$
   \liminf_{N\to\infty} f_{w,t,a}(N; y, 6) \;\ge\; \frac{\rho}{6^L},
   \qquad
   \limsup_{N\to\infty} f_{w,t,a}(N; y, 6) \;\ge\; \frac{\sigma}{6^L},
   $$
   $$
   D^+_{t,a}(y; 6) \;\le\; \frac{5}{4}\log_6 2 < \frac{1}{2},
   \qquad
   D^-_{t,a}(y; 6) \;\le\; \frac{1}{4}\log_3 2 < \frac{1}{6},
   $$
   where $\rho = 1 - \frac{5}{4}\log_6 2 \in (\frac{516}{1000}, \frac{517}{1000})$ and $\sigma = 1 - \frac{1}{4}\log_3 2 \in (\frac{842}{1000}, \frac{843}{1000})$. Equivalently, for every $t \ge 1$ and $a \in \{0,\dots,t-1\}$, the base-$6^t$ expansion of $\{6^a y\}$ has uniform word-frequency lower limit at least $\rho \cdot 6^{-tM}$ and upper limit at least $\sigma \cdot 6^{-tM}$ for every length-$M$ base-$6^t$ word.

3. **Wildcard Discovery — Exact 2-Adic Ruler Law and Spectrum Structure of GF-432 (Theorems D2.1–D2.4, Paper proof with Finite certificate).** For the binary divisibility-chain Lambert family $x(\mathbf{m}) = \sum_{k \ge 1} (2^{a_k} - 1)^{-1}$ with $a_1 = 2$, $a_{k+1} = m_k a_k$ ($m_k \ge 2$) of **GF-432**, let $\mathcal{S} = \{f(\mathbf{m}) : \mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}\} \subset (1/2, 5/8)$ be the set of all attained limiting binary 1-frequencies. Then:
   - **Exact 2-adic ruler law (Theorem D2.1):** $\Omega(\mathbf{m}) := \sum_{j=1}^\infty w_j \sum_{i=1}^{m_j-1} 2^{i a_j} \in \mathbb{Z}_2$ satisfies $\Omega(\mathbf{m}) \equiv 4 \pmod{16}$, determines every trailing 1-run length exactly by $t_k(\mathbf{m}) = v_2(k + 1 + \Omega(\mathbf{m}))$, forces $t_k = 2$ for every $k \equiv 7 \pmod 8$ and $t_k = 3$ for every $k \equiv 3 \pmod{16}$, and satisfies strict lookahead causality ($t_{8s+3}$ depends only on $m_1, \dots, m_{8s-5}$).
   - **Full irrational surjectivity (Theorem D2.2):**
     $$
     \left(\frac{1}{2},\; \frac{5}{8}\right) \setminus \mathbb{Q} \;\subseteq\; \mathcal{S} \;\subsetneq\; \left(\frac{1}{2},\; \frac{5}{8}\right).
     $$
     Every irrational number in $(1/2, 5/8)$ (including algebraic irrationals such as $\phi^{-1} = \frac{\sqrt{5}-1}{2}$ and $\frac{1}{\sqrt{3}}$ as well as transcendental constants such as $\frac{\pi}{6}$ and $\frac{e}{5}$) is the exact limiting binary 1-frequency of an explicitly constructed chain $\mathbf{m}$. Thus $\mathcal{S}$ has full Lebesgue measure $1/8$ and is dense in $[1/2, 5/8]$.
   - **Explicit infinite rational family in $\mathcal{S}$ (Theorem D2.3):** For every pair of composite integers $p_0 = m_1 m_2 \ge 4$ and $p = d_1 d_2 \ge 4$, and every integer $m_3 \ge 2$, the explicit telescoping fixed-point chain $(m_1, m_2, m_3, (p+2, d_1, d_2, (p+1)c_r - 1)_{r \ge 1})$ achieves the exact rational frequency $\frac{1}{2} + \frac{1}{2p_0} - \frac{2p+1}{2p_0 m_3 (p+1)} \in \mathcal{S} \cap \mathbb{Q}$ (for example $\frac{3}{5}, \frac{11}{20}, \frac{29}{50}, \frac{41}{80}, \frac{61}{112}$).
   - **Exact rational exclusions inside $(1/2, 5/8)$ (Theorem D2.4):** The three interior rationals $\frac{9}{16}, \frac{7}{12}, \frac{19}{32}$ are strictly excluded from $\mathcal{S}$, proving $\mathcal{S} \subsetneq (1/2, 5/8)$.

---

## Part 1 · Transfer Synthesis: GF-181 + GF-365 + Fixed Residue Classes mod $t$

### 1.1 Notation, Marginals, Limit Order, and Duplication Audit

Fix an integer radix $b \ge 2$ and write $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with normalized Haar/Lebesgue measure $\lambda$ and doubling/dilation map $T_b(u) = \{bu\}$. For $x \in \mathbb{R}$, $L \ge 1$, and a word $w \in \{0,\dots,b-1\}^L$ (identified with its integer value $w \in \{0,\dots,b^L-1\}$), the greedy radix-$b$ length-$L$ cylinder at shift $n \ge 0$ is
$$
\lfloor b^L \{b^n x\} \rfloor = w
\iff
\{b^n x\} \in \left[\frac{w}{b^L},\; \frac{w+1}{b^L}\right),
$$
matching `NormalityChecker.CrossRadixStoneham.wordFreq_eq_frequency`. For a fixed modulus $t \ge 1$, a fixed residue class $a \in \{0,\dots,t-1\}$, and a growing family of contiguous integer intervals $I_m = [A_m, B_m) \subset \mathbb{Z}_{\ge 0}$ with $|I_m| = B_m - A_m \to \infty$ (in particular prefixes $I_N = [0, N)$), set $I_{m,a} = \{n \in I_m : n \equiv a \pmod t\}$ and define the empirical probability measures on $\mathbb{T}$:
$$
\mu_m := \frac{1}{|I_m|} \sum_{n \in I_m} \delta_{\{b^n x\}},
\qquad
\mu_{m,a} := \frac{1}{|I_{m,a}|} \sum_{n \in I_{m,a}} \delta_{\{b^n x\}}
\quad (|I_m| \ge t).
$$
Let $\mathcal{C}(x; b)$ and $\mathcal{C}_{t,a}(x; b)$ denote the weak-* cluster sets of $\{\mu_m\}$ and $\{\mu_{m,a}\}$ in $\mathcal{P}(\mathbb{T})$. For prefixes $I_N = [0, N)$, define the residue-class word frequency and extreme interval discrepancy
$$
f_{w,t,a}(N; x, b) := \mu_{N,a}\!\left(\left[\frac{w}{b^L}, \frac{w+1}{b^L}\right)\right),
\qquad
D_{t,a}(N; x, b) := \sup_{0 \le u < v \le 1} \bigl|\mu_{N,a}([u,v)) - (v - u)\bigr|,
$$
with $D^+_{t,a}(x; b) = \limsup_{N\to\infty} D_{t,a}(N; x, b)$ and $D^-_{t,a}(x; b) = \liminf_{N\to\infty} D_{t,a}(N; x, b)$.

**Exact order of quantifiers and limits.** Throughout Part 1, the radix $b \ge 2$, modulus $t \ge 1$, residue class $a \in \{0,\dots,t-1\}$, word length $L \ge 1$, and word $w \in \{0,\dots,b-1\}^L$ are **fixed first**; then $N \to \infty$ (or $|I_m| \to \infty$). Every sampled start $n \in [0, N)$ with $n \equiv a \pmod t$ reads the overlapping length-$L$ base-$b$ word starting at shift $n$ (using digits at positions $n+1, \dots, n+L$), normalized by $\#\{0 \le n < N : n \equiv a \pmod t\} = \frac{N}{t} + O(1)$. When $L = tM$, this is identical to reading length-$M$ base-$b^t$ words of $\{b^a x\}$.

**Duplication audit against prior project work:**
- **GF-365** (`NormalityChecker/CrossRadixStoneham.lean`, `stoneham_35_radix6`, `classical`, `discrepancy_and_interval_frequencies`, `geometric_uniform_component`, and [notes/phase46/w1-bc-stoneham-transfer-sol.md](../phase46/w1-bc-stoneham-transfer-sol.md)) is **prior project work** establishing the base-6 uniform floor $\rho = 1 - \frac{5}{4}\log_6 2$ and upper-coverage coefficient $\sigma = 1 - \frac{1}{4}\log_3 2$ for $\alpha_{3,5}$.
- **GF-181** ([notes/phase36/w1-spectra-transfer-sonnet.md](../phase36/w1-spectra-transfer-sonnet.md), Theorems I2.2, I2.4, I3.1) is **prior project work** establishing lossless transfer of the uniform Bernoulli floor $\{\mathrm{ac}(\mu)\}$ under rational-affine maps $rx + s$ and grid-concentrated (or zero-entropy) translations $x + z$ on fixed growing-window families.
- **Phase 35 / Phase 36 aligned power-radix identity** ([notes/phase35/resonance-and-information.md](../phase35/resonance-and-information.md), line 32; [notes/phase36/w1-spectra-transfer-sonnet.md](../phase36/w1-spectra-transfer-sonnet.md), Theorem H5; [notes/phase36/reviews/r2-spectra-transfer-sol.md](../phase36/reviews/r2-spectra-transfer-sol.md), M1) is **prior project work** proving that for the aligned $a = 0$ progression ($n \equiv 0 \pmod s$, base $b^s$) applied to cyclotomic combinations $U + qE_b$, the average $\mu = s^{-1} \sum_{j<s} (T_b^j)_*\nu$ preserves the Lebesgue ergodic component weight.
- **What is NEW in Part 1:** (i) Theorem D1.1 formulates and proves the general arbitrary-residue-class ($n \equiv a \pmod t$) AC-mass spectrum invariance for arbitrary $x \in \mathbb{R}$, arbitrary $b \ge 2$, arbitrary $t \ge 1$, every $a \in \{0,\dots,t-1\}$, and any growing contiguous window family; (ii) the proof is completely elementary via Lebesgue decomposition + Riemann–Lebesgue on $\widehat{f_a}(m) = \widehat{f_a}(b^{rt} m)$ (avoiding black-box ergodic decomposition or exactness); (iii) Lemma D1.0a proves $\nu(\{q\}) = 0$ for every interior $b$-adic rational $q \in (0,1) \cap \mathbb{Z}[1/b]$ under any $T_b^t$-invariant probability measure $\nu$, closing the zero-loss equivalence between word-frequency floors and $\mathrm{ac}(\mu)$ even in the presence of atoms at $0$; (iv) Lemma D1.0b proves atom-tolerant discrepancy transfer $D^+_{t,a} \le 1 - \rho$ and $D^-_{t,a} \le 1 - \sigma$; (v) Theorem D1.2 synthesizes GF-365 + GF-181 + Theorem D1.1 for $y = \alpha_{3,5}/7 + \sum_{j \ge 2} 6^{-j!}$; and (vi) §1.4 supplies four sharp negative controls isolating every necessary hypothesis.

---

### 1.2 Elementary Lemmas and Proof of Theorem D1.1

**Lemma D1.0a (Preservation of Lebesgue decomposition, AC rigidity, and absence of interior $b$-adic atoms; Paper proof).** Fix integers $b \ge 2$ and $t \ge 1$.
1. For every Borel probability measure $\eta$ on $\mathbb{T}$ with Lebesgue decomposition $\eta = \eta_{\mathrm{ac}} + \eta_s$ ($\eta_{\mathrm{ac}} \ll \lambda$, $\eta_s \perp \lambda$), we have $((T_b)_* \eta)_{\mathrm{ac}} = (T_b)_*(\eta_{\mathrm{ac}})$ and $((T_b)_* \eta)_s = (T_b)_*(\eta_s)$. In particular, $\mathrm{ac}((T_b)_* \eta) = \mathrm{ac}(\eta)$.
2. If $\nu \in \mathcal{P}(\mathbb{T})$ is $T_b^t$-invariant (i.e., $(T_b^t)_* \nu = \nu$), then its absolutely continuous part is a constant multiple of $\lambda$:
   $$
   \nu = c\,\lambda + \nu_s, \qquad c = \mathrm{ac}(\nu) \in [0, 1], \qquad \nu_s \perp \lambda.
   $$
3. If $\nu \in \mathcal{P}(\mathbb{T})$ is $T_b^t$-invariant, then $\nu(\{q\}) = 0$ for every interior $b$-adic rational $q \in (0, 1) \cap \mathbb{Z}[1/b]$.

*Proof.* (1) If $\eta_{\mathrm{ac}} = h\lambda$ with $h \in L^1(\mathbb{T}, \lambda)$, a change of variables on each of the $b$ arcs $[k/b, (k+1)/b)$ gives $(T_b)_*(h\lambda) = (P_{T_b} h)\lambda \ll \lambda$, where $(P_{T_b} h)(v) = \frac{1}{b}\sum_{k=0}^{b-1} h((v+k)/b)$. Conversely, if $\eta_s \perp \lambda$, choose a Borel set $A \subseteq \mathbb{T}$ with $\lambda(A) = 0$ and $\eta_s(\mathbb{T}\setminus A) = 0$. On each half-open arc $J_k = [k/b, (k+1)/b)$, the restriction $T_b|_{J_k} : J_k \to [0, 1)$ is a linear bijection with continuous inverse $v \mapsto (v+k)/b$, so $B_k := T_b(A \cap J_k)$ is a Borel set with $\lambda(B_k) = b\,\lambda(A \cap J_k) = 0$. Setting $B := \bigcup_{k=0}^{b-1} B_k$, we obtain a Borel set with $\lambda(B) = 0$ and $A \subseteq T_b^{-1}(B)$, whence $((T_b)_* \eta_s)(\mathbb{T}\setminus B) = \eta_s(T_b^{-1}(\mathbb{T}\setminus B)) \le \eta_s(\mathbb{T}\setminus A) = 0$, so $(T_b)_*\eta_s \perp \lambda$. Uniqueness of the Lebesgue decomposition gives $((T_b)_*\eta)_{\mathrm{ac}} = (T_b)_*(\eta_{\mathrm{ac}})$ and $\mathrm{ac}((T_b)_*\eta) = ((T_b)_*\eta_{\mathrm{ac}})(\mathbb{T}) = \eta_{\mathrm{ac}}(\mathbb{T}) = \mathrm{ac}(\eta)$.

(2) Write $\nu = f\lambda + \nu_s$ with $f \in L^1(\mathbb{T}, \lambda)$, $f \ge 0$, and $\nu_s \perp \lambda$. Iterating (1) $t$ times yields $((T_b^t)_*\nu)_{\mathrm{ac}} = (T_b^t)_*(f\lambda)$. Since $(T_b^t)_*\nu = \nu$, uniqueness of Lebesgue decomposition gives $(T_b^t)_*(f\lambda) = f\lambda$. For every nonzero integer $m \in \mathbb{Z} \setminus \{0\}$,
$$
\widehat{f}(m)
= \int_{\mathbb{T}} e^{-2\pi i m u} \, d((T_b^t)_*(f\lambda))(u)
= \int_{\mathbb{T}} e^{-2\pi i m b^t u} f(u)\,du
= \widehat{f}(b^t m).
$$
By induction on $r \ge 0$, $\widehat{f}(m) = \widehat{f}(b^{rt} m)$ for all $r \ge 0$. Since $b^t \ge 2$ and $m \ne 0$, $|b^{rt} m| \to \infty$ as $r \to \infty$, so the Riemann–Lebesgue lemma for $f \in L^1(\mathbb{T}, \lambda)$ gives $\widehat{f}(m) = \lim_{r\to\infty} \widehat{f}(b^{rt} m) = 0$. By uniqueness of Fourier coefficients in $L^1(\mathbb{T}, \lambda)$, $f(u) = \widehat{f}(0) = \mathrm{ac}(\nu)$ for $\lambda$-a.e. $u \in \mathbb{T}$.

(3) Let $q = k/b^L \in (0, 1)$ with $L \ge 1$ and $1 \le k < b^L$. Write $S = T_b^t$. Then $S^L(q) = \{b^{tL} q\} = 0$ and $S(0) = 0 \ne q$. Hence $q$ cannot be periodic under $S$: if $S^r(q) = q$ for some $r \ge 1$, then $q = S^{rL}(q) = 0$, a contradiction. Consequently the preimage sets $\{S^{-n}(\{q\})\}_{n \ge 0}$ are pairwise disjoint (if $z \in S^{-n}(\{q\}) \cap S^{-m}(\{q\})$ with $m > n$, then $S^{m-n}(q) = S^m(z) = q$). By $S$-invariance, $\nu(S^{-n}(\{q\})) = \nu(\{q\})$ for all $n \ge 0$, and $\sum_{n \ge 0} \nu(S^{-n}(\{q\})) \le \nu(\mathbb{T}) = 1$ forces $\nu(\{q\}) = 0$. $\square$

**Lemma D1.0b (Atom-tolerant discrepancy bound from AC mass; Paper proof).** Let $\{\eta_j\}_{j \ge 1}$ be a sequence in $\mathcal{P}(\mathbb{T})$ converging weakly to $\nu \in \mathcal{P}(\mathbb{T})$ with $\nu \ge c\lambda$ ($c \in [0, 1]$). Then
$$
\limsup_{j \to \infty} \sup_{0 \le u < v \le 1} \bigl|\eta_j([u, v)) - (v - u)\bigr| \;\le\; 1 - c.
$$

*Proof.* Fix $\varepsilon > 0$ and an integer $K > 1/\varepsilon$. Consider the $K$ open grid bins $U_i = (i/K, (i+1)/K)$ ($0 \le i < K$). By Portmanteau's lower semicontinuity on open sets, $\liminf_{j\to\infty} \eta_j(U_i) \ge \nu(U_i) \ge c/K$ for each $i$. Choose $j_0$ so that $\eta_j(U_i) \ge c/K - \varepsilon/K$ for all $j \ge j_0$ and all $0 \le i < K$. Now let $[u, v) \subseteq [0, 1)$ be arbitrary. The disjoint open bins $U_i \subset (u, v)$ omit at most two boundary bins (containing $u$ and $v$), so their combined length is at least $(v - u) - 2/K$. Thus for every $j \ge j_0$,
$$
\eta_j([u, v))
\;\ge\; \sum_{U_i \subset (u, v)} \left(\frac{c}{K} - \frac{\varepsilon}{K}\right)
\;\ge\; c\!\left(v - u - \frac{2}{K}\right) - \varepsilon
\;\ge\; c(v - u) - 3\varepsilon,
$$
which gives $\eta_j([u, v)) - (v - u) \ge -(1 - c)(v - u) - 3\varepsilon \ge -(1 - c) - 3\varepsilon$. Applying the exact same lower bound to the complement $[0, 1) \setminus [u, v) = [0, u) \cup [v, 1)$ (whose open interior contains all bins $U_i$ except at most two bins meeting $\{u, v\}$, total omitted length at most $2/K$, or conservatively $4/K$) gives
$$
\eta_j([0, u) \cup [v, 1)) \;\ge\; c\!\left(1 - (v - u) - \frac{4}{K}\right) - \varepsilon \;\ge\; c(1 - (v - u)) - 5\varepsilon.
$$
Subtracting from $\eta_j([0, 1)) = 1$ yields
$$
\eta_j([u, v)) - (v - u)
\;\le\; 1 - c + c(v - u) - (v - u) + 5\varepsilon
\;=\; (1 - c)(1 - (v - u)) + 5\varepsilon
\;\le\; (1 - c) + 5\varepsilon.
$$
Taking the supremum over $0 \le u < v \le 1$, then $\limsup_{j\to\infty}$, then $\varepsilon \downarrow 0$ yields the claim. Notice that arbitrary atoms of $\nu_s$ (including at $0$ or at $u, v$) cause zero loss because only open bin interiors $U_i$ are tested. $\square$

**Theorem D1.1 (Modulo-$t$ Residue-Class Floor and Discrepancy Preservation; Paper proof).** Fix an integer $b \ge 2$, a real $x \in \mathbb{R}$, an integer $t \ge 1$, a residue class $a \in \{0,\dots,t-1\}$, and a growing family of contiguous intervals $I_m = [A_m, B_m) \subset \mathbb{Z}_{\ge 0}$ with $|I_m| \to \infty$. Then:
1. $\{\mathrm{ac}(\nu) : \nu \in \mathcal{C}_{t,a}(x; b)\} = \{\mathrm{ac}(\mu) : \mu \in \mathcal{C}(x; b)\}$.
2. For any $\rho \in [0, 1]$, the following four conditions are equivalent:
   - (a) Every $\mu \in \mathcal{C}(x; b)$ satisfies $\mathrm{ac}(\mu) \ge \rho$ (equivalently $\mu \ge \rho\lambda$).
   - (b) For every $L \ge 1$ and every word $w \in \{0,\dots,b-1\}^L$, $\liminf_{m\to\infty} \mu_m([w/b^L, (w+1)/b^L)) \ge \rho b^{-L}$.
   - (c) For every $t \ge 1$, every $a \in \{0,\dots,t-1\}$, and every $\nu \in \mathcal{C}_{t,a}(x; b)$, $\mathrm{ac}(\nu) \ge \rho$ (equivalently $\nu \ge \rho\lambda$).
   - (d) For every $t \ge 1$, every $a \in \{0,\dots,t-1\}$, and every half-open interval $[u, v) \subseteq [0, 1)$ (in particular every radix-$b$ word cylinder $[w/b^L, (w+1)/b^L)$), $\liminf_{m\to\infty} \mu_{m,a}([u, v)) \ge \rho(v - u)$.
3. Under (a)–(d), $D^+_{t,a}(x; b) \le 1 - \rho$ on prefixes (and $\limsup_{m\to\infty} D(\mu_{m,a}) \le 1 - \rho$ on $\{I_m\}$). Moreover, if some $\mu \in \mathcal{C}(x; b)$ satisfies $\mathrm{ac}(\mu) \ge \sigma$, then for every $t \ge 1$, every $a \in \{0,\dots,t-1\}$, and every $[u, v) \subseteq [0, 1)$, $\limsup_{m\to\infty} \mu_{m,a}([u, v)) \ge \sigma(v - u)$ and $\liminf_{m\to\infty} D(\mu_{m,a}) \le 1 - \sigma$.

*Proof.*
(1) For each $m$ with $|I_m| \ge t$ and each $r \in \{0,\dots,t-1\}$, let $r' = (r+1) \bmod t$. Shifting $I_{m,r}$ by $+1$ yields $I_{m,r'}$ up to at most two boundary indices of $I_m$, and $\bigl||I_{m,r}| - |I_m|/t\bigr| \le 1$. Because $T_b(\{b^n x\}) = \{b^{n+1} x\}$, for every $g \in C(\mathbb{T})$,
$$
\left|\int_{\mathbb{T}} g \, d((T_b)_* \mu_{m,r}) - \int_{\mathbb{T}} g \, d\mu_{m,r'}\right| \le \frac{4 \|g\|_\infty}{|I_{m,r}|} \to 0,
\qquad
\left|\int_{\mathbb{T}} g \, d\mu_m - \frac{1}{t}\sum_{r=0}^{t-1} \int_{\mathbb{T}} g \, d\mu_{m,r}\right| \le \frac{2t \|g\|_\infty}{|I_m|} \to 0.
$$
By sequential weak-* compactness of $\mathcal{P}(\mathbb{T})^{t+1}$, along any subsequence $m_j \to \infty$ (starting from either a cluster $\nu \in \mathcal{C}_{t,a}$ or a cluster $\mu \in \mathcal{C}$), we may pass to a further subsequence such that $\mu_{m_j, r} \Rightarrow \mu_r$ for all $0 \le r < t$ and $\mu_{m_j} \Rightarrow \mu$ simultaneously. Passing to the limit gives:
$$
(T_b)_* \mu_r = \mu_{(r+1)\bmod t} \quad (\forall r),
\qquad
(T_b^t)_* \mu_r = \mu_r \quad (\forall r),
\qquad
\mu = \frac{1}{t}\sum_{r=0}^{t-1} \mu_r.
$$
By Lemma D1.0a(2), each $\mu_r$ has Lebesgue decomposition $\mu_r = c_r \lambda + \mu_{r,s}$ with $c_r = \mathrm{ac}(\mu_r)$ and $\mu_{r,s} \perp \lambda$. By Lemma D1.0a(1), $c_{(r+1)\bmod t} = \mathrm{ac}((T_b)_* \mu_r) = \mathrm{ac}(\mu_r) = c_r$, so $c_0 = c_1 = \dots = c_{t-1} =: c$. Therefore
$$
\mu = c\lambda + \frac{1}{t}\sum_{r=0}^{t-1} \mu_{r,s}.
$$
Since a finite average of measures singular with respect to $\lambda$ is singular with respect to $\lambda$, $\mathrm{ac}(\mu) = c = \mathrm{ac}(\mu_a)$. Because every $\nu \in \mathcal{C}_{t,a}$ extends to a joint cluster and every $\mu \in \mathcal{C}$ extends to a joint cluster, both inclusions of (1) hold.

(2) **(a) $\Leftrightarrow$ (c):** Immediate from (1) and Lemma D1.0a(2) (which identifies $\mathrm{ac}(\nu) \ge \rho$ with $\nu \ge \rho\lambda$ for $T_b^t$-invariant $\nu$). **(c) $\Rightarrow$ (d):** Fix $[u, v) \subseteq [0, 1)$ and pick a subsequence $m_j$ realizing $\liminf_{m\to\infty} \mu_{m,a}([u, v))$ with $\mu_{m_j, a} \Rightarrow \nu \in \mathcal{C}_{t,a}(x; b)$. Since $(u, v) \subseteq [u, v)$ is open, Portmanteau's theorem gives
$$
\liminf_{m\to\infty} \mu_{m,a}([u, v))
= \lim_{j\to\infty} \mu_{m_j,a}([u, v))
\ge \liminf_{j\to\infty} \mu_{m_j,a}((u, v))
\ge \nu((u, v))
\ge \rho\,\lambda((u, v))
= \rho(v - u).
$$
**(d) $\Rightarrow$ (b):** Specialize (d) to $t = 1, a = 0$ and $[u, v) = [w/b^L, (w+1)/b^L)$. **(b) $\Rightarrow$ (a):** Let $\mu \in \mathcal{C}(x; b)$ with $\mu_{m_j} \Rightarrow \mu$. Note $\mu$ is $T_b$-invariant. Fix any open interval $(u, v) \subset (0, 1)$. For each $L \ge 1$, let $\mathcal{J}_L$ be the family of all half-open $b$-adic intervals $I = [k/b^L, (k+1)/b^L)$ with $1 \le k \le b^L - 2$ and $\overline{I} \subset (u, v)$. By Portmanteau on closed sets and (b), $\mu(\overline{I}) \ge \limsup_j \mu_{m_j}(I) \ge \rho b^{-L}$ for every $I \in \mathcal{J}_L$. Because both endpoints of every $I \in \mathcal{J}_L$ lie in $(0, 1) \cap \mathbb{Z}[1/b]$, Lemma D1.0a(3) gives $\mu(\overline{I}) = \mu(I)$. Since the intervals $I \in \mathcal{J}_L$ are pairwise disjoint and contained in $(u, v)$,
$$
\mu((u, v)) \ge \sum_{I \in \mathcal{J}_L} \mu(I) = \sum_{I \in \mathcal{J}_L} \mu(\overline{I}) \ge \rho \, |\mathcal{J}_L| \, b^{-L} \xrightarrow{L \to \infty} \rho(v - u) = \rho\lambda((u, v)).
$$
Since open intervals in $(0, 1)$ generate the Borel $\sigma$-algebra on $(0, 1)$ and $\lambda(\{0\}) = 0$, inner/outer regularity yields $\mu(E) \ge \rho\lambda(E)$ for every Borel set $E \subseteq \mathbb{T}$, hence $\mathrm{ac}(\mu) \ge \rho$.

(3) Choosing a subsequence realizing $\limsup_{m\to\infty} D(\mu_{m,a})$ and passing to a weak-* limit $\nu \in \mathcal{C}_{t,a}(x; b)$ with $\nu \ge \rho\lambda$, Lemma D1.0b gives $\limsup_{m\to\infty} D(\mu_{m,a}) \le 1 - \rho$. If some $\mu \in \mathcal{C}(x; b)$ has $\mathrm{ac}(\mu) \ge \sigma$, part (1) yields a subsequence $m_j$ with $\mu_{m_j,a} \Rightarrow \nu \in \mathcal{C}_{t,a}(x; b)$ satisfying $\nu \ge \sigma\lambda$. Then Portmanteau on $(u, v) \subseteq [u, v)$ gives $\limsup_m \mu_{m,a}([u, v)) \ge \liminf_j \mu_{m_j,a}((u, v)) \ge \nu((u, v)) \ge \sigma(v - u)$, and Lemma D1.0b gives $\liminf_m D(\mu_{m,a}) \le \limsup_j D(\mu_{m_j,a}) \le 1 - \sigma$. $\square$

---

### 1.3 Concrete Application: $y = \alpha_{3,5}/7 + \sum_{j \ge 2} 6^{-j!}$ in Radix 6

**Theorem D1.2 (Lean-supported paper proof; uses prior work GF-365 and GF-181).** Let $\alpha_{3,5} = \sum_{k \ge 1} \frac{1}{5^k 3^{5^k}}$ and
$$
y := \frac{\alpha_{3,5}}{7} + \sum_{j \ge 2} 6^{-j!}.
$$
Set $\rho := 1 - \frac{5}{4}\log_6 2$ and $\sigma := 1 - \frac{1}{4}\log_3 2$. Then for every fixed integer $t \ge 1$, every residue class $a \in \{0,\dots,t-1\}$, every word length $L \ge 1$, and every radix-$6$ word $w \in \{0,\dots,5\}^L$:
$$
\liminf_{N\to\infty} f_{w,t,a}(N; y, 6) \;\ge\; \frac{\rho}{6^L},
\qquad
\limsup_{N\to\infty} f_{w,t,a}(N; y, 6) \;\ge\; \frac{\sigma}{6^L},
$$
$$
D^+_{t,a}(y; 6) \;\le\; \frac{5}{4}\log_6 2 < \frac{1}{2},
\qquad
D^-_{t,a}(y; 6) \;\le\; \frac{1}{4}\log_3 2 < \frac{1}{6}.
$$
In particular, the exact integer-power enclosures certified in S1 give $\rho \in (\frac{516}{1000}, \frac{517}{1000})$ and $\sigma \in (\frac{842}{1000}, \frac{843}{1000})$.

*Proof.* We verify every hypothesis in three clean steps.

**Step 1 (Base Stoneham input — GF-365, Kernel-verified + Lean-supported paper proof).** Apply `NormalityChecker.CrossRadixStoneham.stoneham_35_radix6` and `CrossRadixStoneham.classical` ($b_0 = 3$, $c = 5$, $p = 1$, $r = 2$, $B = 6$, $u = 5$, $v = 1$, $t = 0$, $g = 5$, $l = 1$, $h = 5\log_6 3$, $\gcd(3, 5) = \gcd(6, 5) = 1$, $2 < 3^4 = 81$). We obtain:
- For every $L \ge 1$ and $w \in \{0,\dots,5\}^L$, $\liminf_{N\to\infty} f_w(N; \alpha_{3,5}, 6) \ge \rho / 6^L$, where $\rho = 1 - \frac{5}{4}\log_6 2 > \frac{1}{2}$ (by $2^5 = 32 < 36 = 6^2$). By Theorem D1.1(2), every $\mu \in \mathcal{C}(\alpha_{3,5}; 6)$ satisfies $\mathrm{ac}(\mu) \ge \rho$.
- Moreover, reusing the simultaneous uniform-in-intervals intermediate estimate proved inside `CrossRadixStoneham.geometric_uniform_component` (line 675: `∃ᶠ N, ∀ a e, σ*(e-a) - ε ≤ frequency ...`, which is strictly stronger than pointwise limsups alone), taking $\varepsilon_j = 1/j$ and extracting a weak-* cluster $\mu^* \in \mathcal{C}(\alpha_{3,5}; 6)$ gives $\mu^*([u', v']) \ge \sigma(v' - u')$ on every compact subinterval $[u', v'] \subset (u, v)$ and hence $\mathrm{ac}(\mu^*) \ge \sigma$, where
  $$
  \sigma = \frac{5\log_6 3 - 1}{4\log_6 3} = \frac{4\log_6 3 - \log_6 2}{4\log_6 3} = 1 - \frac{1}{4}\log_3 2 > \frac{5}{6}
  $$
  (since $2^3 = 8 < 9 = 3^2$).

**Step 2 (Rational-affine scaling $x_1 = \alpha_{3,5}/7$ — GF-181, Theorem I3.1, prior project work).** Here $x_1 = r \alpha_{3,5} + s$ with $r = 1/7 = p/q$ ($p = 1 \ne 0$, $q = 7 \ge 1$) and $s = 0$. The circle relation $M_7(\{6^n x_1\}) = \{6^n \alpha_{3,5}\}$ holds at every shift $n \ge 0$ (period $d_0 = 1$, shift $c_n = 0$), where $M_7(u) = \{7u\}$. Since $M_7$ is a 7-to-1 local diffeomorphism preserving $\lambda$, **GF-181 (Theorem I3.1)** applies directly and yields
$$
\bigl\{\mathrm{ac}(\mu_1) : \mu_1 \in \mathcal{C}(x_1; 6)\bigr\}
= \bigl\{\mathrm{ac}(\mu) : \mu \in \mathcal{C}(\alpha_{3,5}; 6)\bigr\}.
$$
Hence every $\mu_1 \in \mathcal{C}(x_1; 6)$ satisfies $\mathrm{ac}(\mu_1) \ge \rho$, and some $\mu_1^* \in \mathcal{C}(x_1; 6)$ satisfies $\mathrm{ac}(\mu_1^*) \ge \sigma$.

**Step 3 (Grid-concentrated translation $y = x_1 + z$ with $z = \sum_{j \ge 2} 6^{-j!}$ — GF-181, Theorems I2.2 & I3.1, prior project work).** We verify every hypothesis on $z$ in radix $6$:
- In Theorem I2.2's notation: $\xi = 0$, $\delta = 1$, $a_j = 1$, $\gamma = 0$, strictly increasing exponents $e_j = j! \ge 2$ ($j \ge 2$), and singleton invariant grid $\Gamma = \{0\} \subset \mathbb{T}$ ($d = 1$).
- Fix any inspection window width $R \ge 1$. For every shift $n \in [0, N)$ such that $(n, n+R] \cap \{j! : j \ge 2\} = \emptyset$, every term with $j! \le n$ gives $6^{n - j!} \in \mathbb{Z}$ (which vanishes modulo $1$), while every remaining term has $j! \ge n + R + 1$. Since the factorials are strictly increasing,
  $$
  0 < \{6^n z\} = \sum_{j! > n} 6^{n - j!} \le \sum_{m = R+1}^\infty 6^{-m} = \frac{1}{5 \cdot 6^R} < 6^{-R}.
  $$
- Each factorial $j! \le N + R$ excludes at most $R$ shifts $n \in [j! - R, j! - 1]$. Since $j! \ge 2^{j-1}$ for all $j \ge 1$, the counting function $E(X) := \#\{j \ge 2 : j! \le X\}$ satisfies $E(X) \le 1 + \lfloor \log_2 X \rfloor$ (verified S1). Hence the exceptional count satisfies
  $$
  B_N(z, 6^{-R}) \;\le\; R \cdot E(N + R) \;=\; O(R \log(N + R)) \;=\; o(N).
  $$
  In particular, the visible base-$6$ digits of $z$ (a single $1$ at each position $j!$ and $0$ elsewhere, with no internal carries) have zero density on every fixed length-$L$ inspection window.
- **Carry handling:** On the circle $\mathbb{T}$, $\{6^n y\} = (\{6^n x_1\} + \{6^n z\}) \bmod 1$ accounts for all base-$6$ addition carries automatically. For every $g \in \mathrm{Lip}(\mathbb{T})$ with Lipschitz constant $L_g$,
  $$
  \left|\int_{\mathbb{T}} g \, d\mu_N(y) - \int_{\mathbb{T}} g \, d\mu_N(x_1)\right|
  \;\le\; L_g \cdot 6^{-R} + 2\|g\|_\infty \frac{B_N(z, 6^{-R})}{N}.
  $$
  Letting $N \to \infty$ and then $R \to \infty$ gives $\mu_{N_j}(y) \Rightarrow \mu \iff \mu_{N_j}(x_1) \Rightarrow \mu$ (even stronger than GF-181's general finite-grid conclusion: because $\Gamma = \{0\}$ is a singleton, the **entire** cluster set $\mathcal{C}(y; 6) = \mathcal{C}(x_1; 6)$ is preserved, not just the AC masses). Note that for a rational multiple $qz$ ($q = h/d$, $|\Gamma| = d > 1$), $\mathcal{C}(x_1 + qz; 6)$ can shift its singular atoms while **GF-181 (Theorem I3.1)** still preserves $\{\mathrm{ac}(\mu)\}$ losslessly.

**Step 4 (Residue-class transfer — Theorem D1.1).** Applying Theorem D1.1(1)–(3) to $y$ in radix $b = 6$ transfers both $\inf_\mu \mathrm{ac}(\mu) \ge \rho$ and $\sup_\mu \mathrm{ac}(\mu) \ge \sigma$ to every fixed modulus $t \ge 1$ and every residue class $a \in \{0,\dots,t-1\}$, yielding the stated lower/upper word-frequency and discrepancy bounds. (S2 also checks the exact rational cleared-window identity $7\{6^n(P_2/7)\} \equiv \{6^n P_2\} \pmod 1$ and factorial avoidance on all 54 shifts of the $k=2$ cleared window $[25, 78]$.) $\square$

---

### 1.4 Sharp Negative Controls for Part 1 (Verified in S2)

The following four controls separate what Theorem D1.1 proves from what genuinely fails when a hypothesis is relaxed:

1. **Non-cyclic one-step pushforward (why cyclic closure $(T_b^t)_* \mu_a = \mu_a$ is indispensable).** Let $\mu_0 = 2\lambda|_{[0, 1/2)}$ on $\mathbb{T}$ (AC mass $1$, but uniform floor $\operatorname{ess\,inf} f_0 = 0$). Under $T_6$, the exact Perron–Frobenius pushforward is $(P_{T_6} f_0)(v) = \frac{1}{6}\sum_{k=0}^5 f_0((v+k)/6) = 1$ identically (verified S2), so $\mu_1 = (T_6)_*\mu_0 = \lambda$ has uniform floor $c_1 = 1$, and their average $\frac{1}{2}(\mu_0 + \mu_1)$ has uniform floor $1/2 > 0$ despite $c_0 = 0$. This cannot occur for residue-class clusters because cyclic closure requires $(T_6)_*\mu_1 = \mu_0$, whereas $(T_6)_*\lambda = \lambda \ne \mu_0$.
2. **Non-periodic positive-density start subset (why fixed congruence classes $n \equiv a \pmod t$ cannot be replaced by arbitrary positive-density index sets).** Interleave prefixes of a fixed base-$6$ normal sequence on $[2^{2k}, 2^{2k+1})$ with all-zero blocks on $[2^{2k+1}, 2^{2k+2})$ ($k \ge 0$). Prefix normal-density oscillates between $1/3$ (at $N = 2^{2k+2}$) and $2/3$ (at $N = 2^{2k+1}$, verified S2), so the full orbit has uniform floor $\rho = 1/3 > 0$. Yet on the subset $S = \bigcup_{k\ge 0}[2^{2k+1}, 2^{2k+2})$ (lower density $1/3$, upper density $2/3$), every digit is $0$ and the sampled floor is $0$.
3. **Singular cyclic orbits split across residue classes mod $t$ (why the Lebesgue floor $\rho$, and NOT simple normality or singular word excess, is the sharp invariant).**
   - Let $z_2 = 1/7 = 0.\overline{05}_6$ (period $2$ under $T_6$: $1/7 \leftrightarrow 6/7$). For any $\rho \in (0, 1)$, alternating growing blocks of a base-$6$ normal sequence with phase-aligned periodic $05$-blocks (block lengths $o(N)$, proportions tending to $\rho$ and $1-\rho$) yields an actual orbit with cyclic cluster pair $\mu_0 = \rho\lambda + (1-\rho)\delta_{1/7}$, $\mu_1 = \rho\lambda + (1-\rho)\delta_{6/7}$ satisfying $(T_6)_*\mu_0 = \mu_1$ and $(T_6)_*\mu_1 = \mu_0$. The full measure $\mu = \frac{1}{2}(\mu_0 + \mu_1)$ gives digits $0$ and $5$ frequency $\rho/6 + (1-\rho)/2$, yet on $n \equiv 0 \pmod 2$ digit $5$ drops all the way to the exact Lebesgue floor $\rho/6$, and on $n \equiv 1 \pmod 2$ digit $0$ drops to $\rho/6$ (S2).
   - Even sharper: the rational number $z_6 = 0.\overline{012345}_6 = 373/9331$ (period $6$ under $T_6$) is itself simply normal in base $6$ yet loses simple normality on every class $n \equiv a \pmod 6$; and mixing it with a normal sequence as above gives $\mu = \rho\lambda + (1-\rho)\cdot\frac{1}{6}\sum_{j=0}^5 \delta_{T_6^j(z_6)}$, which is **simply normal** in base $6$ while on every residue class $n \equiv a \pmod 6$, digit $a$ has frequency $\rho/6 + (1-\rho)$ and every digit $d \ne a$ drops to $\rho/6$ (S2). Thus simple normality does **not** transfer to residue classes mod $t$, and the Lebesgue floor $\rho$ in Theorem D1.1 is sharp.
4. **Order of limits & non-power radices.** Letting $t = t(N)$ grow with $N$ destroys $T_b^t$-invariance (at $t = N$, $|I_{N,t,a}| = 1$). Passing to a radix $B$ multiplicatively independent of $6$ (e.g., base $5$ or $7$) is not covered by Theorem D1.1 (**Open**).

---

## Part 2 · Wildcard Discovery: Exact 2-Adic Ruler Law, Irrational Surjectivity, and Rational Classification of GF-432

### 2.1 Setup and Prior Baseline (GF-432)

Recall from **GF-432** ([notes/phase46/w1-fg-partitions-lambert-general-sol.md](../phase46/w1-fg-partitions-lambert-general-sol.md), §G2, Theorem 9): for any sequence $\mathbf{m} = (m_1, m_2, \dots) \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$, define the strict divisibility chain $a_1 = 2$, $a_{k+1} = m_k a_k$, and the binary Lambert sum
$$
x(\mathbf{m}) := \sum_{k=1}^{\infty} \frac{1}{2^{a_k} - 1}.
$$
Setting $B_k = 2^{a_k}$ and defining the prefix integers $w_k = \lfloor B_k x(\mathbf{m}) \rfloor$ recursively by
$$
w_1 = 1, \qquad w_{k+1} = w_k \sum_{i=0}^{m_k - 1} 2^{i a_k} + 1,
$$
GF-432 proved that $0 < w_k + 1 < 2^{a_k}$ for all $k \ge 1$ (indeed $w_1 + 1 = 2 < 4$ and $w_k + 1 < 2^{a_k - 1}$ for $k \ge 2$), the trailing 1-run length $t_k(\mathbf{m}) = v_2(w_k + 1)$ of $w_k$ satisfies $t_k \le k$, and the limiting binary 1-frequency $f(\mathbf{m})$ of $x(\mathbf{m})$ exists and equals
$$
f(\mathbf{m}) = \frac{1}{2} + \sum_{k=1}^{\infty} \frac{1 - t_k(\mathbf{m})}{a_{k+1}} \;\in\; \left(\frac{1}{2},\; \frac{5}{8}\right),
$$
with exact infimum $1/2$ and supremum $5/8$ (neither attained), and with some computable chains yielding Liouville transcendental 1-frequencies. Let
$$
\mathcal{S} := \bigl\{ f(\mathbf{m}) : \mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}} \bigr\} \;\subset\; \left(\frac{1}{2},\; \frac{5}{8}\right).
$$
GF-432 left completely open which interior values in $(1/2, 5/8)$ belong to $\mathcal{S}$: whether $\mathcal{S}$ has positive measure, contains intervals, has interior gaps, realizes algebraic irrationals, or contains/excludes rationals. Theorems D2.1–D2.4 below resolve these questions.

---

### 2.2 Exact 2-Adic Ruler Law and Lookahead Causality

**Theorem D2.1 (Exact 2-adic ruler law & lookahead causality; Paper proof, verified S3).** For every chain $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$:
1. The series
   $$
   \Omega(\mathbf{m}) := \sum_{j=1}^{\infty} w_j \sum_{i=1}^{m_j - 1} 2^{i a_j}
   $$
   converges in the 2-adic integers $\mathbb{Z}_2$, satisfies $\Omega(\mathbf{m}) \equiv 4 \pmod{16}$, and determines every trailing 1-run length exactly by
   $$
   t_k(\mathbf{m}) = v_2(w_k + 1) = v_2\bigl(k + 1 + \Omega(\mathbf{m})\bigr) \qquad (\forall k \ge 1).
   $$
2. Consequently, for **every** chain $\mathbf{m}$:
   - $t_k = 0$ ($1 - t_k = +1$) for all even $k \ge 2$;
   - $t_k = 1$ ($1 - t_k = 0$) for all $k \equiv 1 \pmod 4$;
   - $t_k = 2$ ($1 - t_k = -1$) for all $k \equiv 7 \pmod 8$;
   - $t_k = 3$ ($1 - t_k = -2$) for all $k \equiv 3 \pmod{16}$ (including $k = 3$);
   - $t_k \ge 4$ for all $k \equiv 11 \pmod{16}$, with $t_{11} = 4$ when $m_1 = 2$ and $t_{11} = 5$ when $m_1 \ge 3$.
3. **Strict lookahead causality:** Define $c_r(\mathbf{m}) := t_{4r+3}(\mathbf{m}) - 1 \ge 1$ for $r \ge 0$. Then $c_0 = 2$, $c_{2s-1} = 1$ for every $s \ge 1$, $c_{4q} = 2$ for every $q \ge 0$, and for every $s \ge 1$, the integer $c_{2s}(\mathbf{m})$ is **completely determined by $(m_1, \dots, m_{8s-5})$** — strictly before block $2s - 1$ begins at step $k = 8s - 4$.

*Proof.* (1) Rewriting the recursion as $w_{j+1} - w_j = 1 + w_j \sum_{i=1}^{m_j - 1} 2^{i a_j}$ and telescoping from $j = 1$ (with $w_1 = 1$) gives
$$
w_k = k + \sum_{j=1}^{k-1} w_j \sum_{i=1}^{m_j - 1} 2^{i a_j}.
$$
Since $a_j \ge 2^j \to \infty$, the series $\Omega(\mathbf{m})$ converges in $\mathbb{Z}_2$ and satisfies
$$
\bigl(k + 1 + \Omega(\mathbf{m})\bigr) - (w_k + 1)
= \sum_{j=k}^{\infty} w_j \sum_{i=1}^{m_j - 1} 2^{i a_j}
\;\equiv\; 0 \pmod{2^{a_k}}.
$$
Because $0 < w_k + 1 < 2^{a_k}$, we have $v_2(w_k + 1) < a_k$, which forces $v_2(w_k + 1) = v_2(k + 1 + \Omega(\mathbf{m}))$. For $j = 1$, $a_1 = 2$, $w_1 = 1$, and $m_1 \ge 2$ give $w_1 \sum_{i=1}^{m_1-1} 2^{2i} = 4 + 16\sum_{i=2}^{m_1-1} 2^{2(i-2)} \equiv 4 \pmod{16}$; for every $j \ge 2$, $a_j \ge a_2 = 2m_1 \ge 4$ gives $2^{i a_j} \equiv 0 \pmod{16}$. Thus $\Omega(\mathbf{m}) \equiv 4 \pmod{16}$.

(2) Immediate from $k + 1 + \Omega(\mathbf{m}) \equiv k + 5 \pmod{16}$. At $k = 11$: when $m_1 = 2$, $a_2 = 4$, $w_2 = 6$, and $a_3 \ge 8$, so $\Omega \equiv 4 + 6 \cdot 16 = 100 \equiv 4 \pmod{32}$, giving $12 + \Omega \equiv 16 \pmod{32}$ and $t_{11} = 4$; when $m_1 \ge 3$, $a_2 \ge 6$, so $\Omega \equiv 4 + 16 = 20 \pmod{64}$, giving $12 + \Omega \equiv 32 \pmod{64}$ and $t_{11} = 5$.

(3) By GF-432, $t_k \le k$ for every $k \ge 1$. For every $s \ge 1$, $a_{8s-4} \ge 2^{8s-4} \ge 8s + 4$ (base $s = 1$: $2^4 = 16 \ge 12$; inductive step: $2^{8(s+1)-4} = 256 \cdot 2^{8s-4} \ge 256(8s+4) > 8(s+1)+4$). Hence for all $j \ge 8s - 4$, $2^{a_j}$ is divisible by $2^{8s+4}$, so $8s + 4 + \Omega(\mathbf{m}) \bmod 2^{8s+4}$ — and therefore $t_{8s+3} = v_2(8s + 4 + \Omega(\mathbf{m})) \le 8s + 3 < 8s + 4$ — depends only on $(m_1, \dots, m_{8s-5})$. $\square$

---

### 2.3 Block Recursion and Full Irrational Surjectivity

Grouping the series $g(\mathbf{m}) := f(\mathbf{m}) - \frac{1}{2} = \sum_{k=1}^\infty \frac{1 - t_k}{a_{k+1}}$ into the initial prefix $k = 1, 2, 3$ (where $1 - t_1 = 0$, $1 - t_2 = +1$, $1 - t_3 = -2$) followed by 4-step blocks $r \ge 1$ ($k = 4r, 4r+1, 4r+2, 4r+3$, where $1 - t_k$ takes the exact sign pattern $+1, 0, +1, -c_r$), define the rescaled block remainders
$$
U_{4r}(\mathbf{m}) := a_{4r} \sum_{k = 4r}^{\infty} \frac{1 - t_k(\mathbf{m})}{a_{k+1}} \qquad (r \ge 1).
$$
Then $g(\mathbf{m}) = \frac{1}{a_3} - \frac{2 - U_4(\mathbf{m})}{a_4}$, and for every $r \ge 1$,
$$
U_{4r} = F_{m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3};\, c_r}(U_{4r+4}),
\qquad
F_{m_0, m_1, m_2, m_3;\, c}(u) := \frac{1}{m_0} + \frac{1}{m_0 m_1 m_2}\left(1 - \frac{c - u}{m_3}\right).
$$
For any integer $c \ge 1$ and subset $E \subseteq \mathbb{R}$, write $T_c(E) := \bigcup_{(m_0, m_1, m_2, m_3) \in \mathbb{Z}_{\ge 2}^4} F_{m_0, m_1, m_2, m_3;\, c}(E)$. Observe the crucial rationality invariance: each $F_{m_0, m_1, m_2, m_3;\, c}$ is an affine bijection $u \mapsto A + Bu$ with $A \in \mathbb{Q}$ and $B \in \mathbb{Q}_{>0}$, so $F(u) \notin \mathbb{Q} \iff u \notin \mathbb{Q}$.

**Lemma D2.2a (Two-block universal irrational covering; Paper proof, verified S4).** Set $J^* := (0, 5/16) \setminus \mathbb{Q}$ and $J_0^* := (0, 1/4) \setminus \mathbb{Q}$. Then:
1. $J^* \subseteq T_1(J_0^*)$ (in particular, $J^* \subseteq T_1(J^*)$).
2. $J_0^* \subseteq T_2(J^*)$.
3. For **every** integer $c \ge 3$, $J_0^* \subseteq T_c(J^*)$.

Consequently, for **every** integer $c \ge 2$, $J^* \subseteq T_1(T_c(J^*))$.

*Proof.* Recall that every composite integer $p \ge 4$ factors as $p = m_1 m_2$ with $m_1, m_2 \ge 2$. Since every even integer $\ge 4$ is composite, consecutive composites $p < p'$ satisfy $p'/p \le 6/4 = 3/2$ for all $p \ge 4$, and $p'/p \le 8/6 = 4/3$ for all $p \ge 6$ (indeed $p' \le p + 2$ for all $p \ge 6$, giving $p'/p \le 1 + 2/6 = 4/3$).

**(1) $J^* \subseteq T_1(J_0^*)$.** Given $x \in J^* = (0, 5/16) \setminus \mathbb{Q}$:
- Choose $m_0 := 4$ if $x > 1/4$, and $m_0 := \lfloor 1/x \rfloor + 1 \ge 5$ if $x < 1/4$. In both cases $u := m_0 x - 1 \in (0, 1/4) \setminus \mathbb{Q}$ (if $x > 1/4$, $4x - 1 \in (0, 1/4)$; if $x < 1/4$, $1/x < m_0 < 1/x + 1 < 5/(4x)$).
- Let $p$ be the largest composite integer $< 1/u$; since $1/u > 4$, $p \ge 4$. Its successor composite $p'$ satisfies $p' > 1/u$, so $v := pu > p/p' \ge 2/3$. Thus $d := 1 - v \in (0, 1/3) \setminus \mathbb{Q}$.
- Set $m_3 := \lfloor 1/d \rfloor \ge 3$. Since $m_3 < 1/d < m_3 + 1$, we have $\frac{m_3}{m_3+1} < m_3 d < 1$, so $y := 1 - m_3 d \in (0, \frac{1}{m_3+1}) \subseteq (0, 1/4)$. Because $y$ is irrational, $y \in J_0^*$, and $F_{m_0, m_1, m_2, m_3;\, 1}(y) = x$.

**(2) $J_0^* \subseteq T_2(J^*)$.** Given $y \in J_0^*$: set $m_0 := \lfloor 1/y \rfloor + 1 \ge 5$ (so $u = m_0 y - 1 \in (0, 1/4) \setminus \mathbb{Q}$), pick the largest composite $p < 1/u$ (so $v = pu \in (2/3, 1)$ and $d = 1 - v \in (0, 1/3) \setminus \mathbb{Q}$), and set $m_3 := \lfloor 2/d \rfloor \ge 6$. Then $m_3 < 2/d < m_3 + 1$ gives
$$
0 < z := 2 - m_3 d < 2 - \frac{2 m_3}{m_3 + 1} = \frac{2}{m_3 + 1} \le \frac{2}{7} < \frac{5}{16}.
$$
Hence $z \in J^*$ and $F_{m_0, m_1, m_2, m_3;\, 2}(z) = y$.

**(3) $J_0^* \subseteq T_c(J^*)$ for every $c \ge 3$.** Given $y \in J_0^* = (0, 1/4) \setminus \mathbb{Q}$, choose $m_0 \ge 4$ according to the six open subintervals with rational cut points covering $(0, 1/4) \setminus \mathbb{Q}$ (ordered $0 < \frac{1}{6} < \frac{59}{320} < \frac{25}{128} < \frac{1}{5} < \frac{59}{256} < \frac{1}{4}$):
- If $y \in (59/256, 1/4)$: $m_0 := 4$, giving $u = 4y - 1 \in (-5/64, 0)$.
- If $y \in (1/5, 59/256)$: $m_0 := 5$, giving $u = 5y - 1 \in (0, 1/6)$ (as $5 \cdot \frac{59}{256} - 1 = \frac{39}{256} < \frac{1}{6}$).
- If $y \in (25/128, 1/5)$: $m_0 := 6$, giving $u = 6y - 1 \in (11/64, 1/5) \subset (11/64, 1/4)$.
- If $y \in (59/320, 25/128)$: $m_0 := 5$, giving $u = 5y - 1 \in (-5/64, -3/128) \subset (-5/64, 0)$.
- If $y \in (1/6, 59/320)$: $m_0 := 6$, giving $u = 6y - 1 \in (0, 17/160) \subset (0, 1/6)$.
- If $y \in (0, 1/6)$: $m_0 := \lfloor 1/y \rfloor + 1 \ge 7$, giving $u = m_0 y - 1 \in (0, y) \subset (0, 1/6)$.

In every case $u \in \bigl((-5/64, 0) \cup (0, 1/6) \cup (11/64, 1/4)\bigr) \setminus \mathbb{Q}$. We invert each of the three cushions directly:
- **Negative cushion $u \in (-5/64, 0)$:** Put $a := -4u \in (0, 5/16) \setminus \mathbb{Q}$ and $q := \lfloor (c - 2)/a \rfloor$. Since $c \ge 3$ and $a < 5/16$, $(c - 2)/a > 16/5$, so $q \ge 3$. Set $(m_1, m_2, m_3) := (2, q, 2)$ and $z := (c - 2) - q a$. Since $q < (c - 2)/a < q + 1$, we have $0 < z < a < 5/16$, so $z \in J^*$ and $\frac{1}{2q}(1 - \frac{c - z}{2}) = -\frac{c - 2 - z}{4q} = -\frac{a}{4} = u$.
- **Positive $p = 4$ cushion $u \in (11/64, 1/4)$:** Set $(m_1, m_2) := (2, 2)$ ($p = 4$) and $d := 1 - 4u \in (0, 5/16) \setminus \mathbb{Q}$. Set $m_3 := \lfloor c/d \rfloor \ge \lfloor 48/5 \rfloor = 9$ and $z := c - m_3 d \in (0, d) \subset J^*$; then $\frac{1}{4}(1 - \frac{c - z}{m_3}) = \frac{1 - d}{4} = u$.
- **Positive $p \ge 6$ cushion $u \in (0, 1/6)$:** Let $p$ be the largest composite integer $< 1/u$; then $p \ge 6$, and its successor composite $p'$ satisfies $p'/p \le 4/3$, so $v := pu > 3/4$ and $d := 1 - v \in (0, 1/4) \setminus \mathbb{Q}$. Set $m_3 := \lfloor c/d \rfloor \ge 12$ and $z := c - m_3 d \in (0, d) \subset J^*$; then $\frac{1}{p}(1 - \frac{c - z}{m_3}) = u$.

Combining (1) with (2)–(3) yields $J^* \subseteq T_1(J_0^*) \subseteq T_1(T_c(J^*))$ for every integer $c \ge 2$. $\square$

**Theorem D2.2 (Full irrational surjectivity of GF-432; Paper proof, constructive examples verified S5).** Every irrational number $y \in (1/2, 5/8) \setminus \mathbb{Q}$ is the exact limiting binary 1-frequency $f(\mathbf{m})$ of a strict divisibility-chain Lambert sum $x(\mathbf{m})$ ($a_1 = 2$). If $y$ is computable, the chain $\mathbf{m}$ is computable. In particular, $\mathcal{S}$ has full Lebesgue measure $1/8$ and is dense in $[1/2, 5/8]$.

*Proof.* Let $g := y - 1/2 \in (0, 1/8) \setminus \mathbb{Q}$.
- **Initial prefix $(m_1, m_2, m_3)$:** Let $p_0$ be the largest composite integer $< 1/(2g)$; since $1/(2g) > 4$, $p_0 \ge 4$. Factor $p_0 = m_1 m_2$ with $m_1, m_2 \ge 2$, and set $a_3 = 2 p_0$. Since the next composite $p_0'$ satisfies $p_0'/p_0 \le 3/2$ and $p_0' > 1/(2g)$, we have $d_0 := 1 - a_3 g \in (0, 1/3) \setminus \mathbb{Q}$. Set $m_3 := \lfloor 2/d_0 \rfloor \ge 6$. Then $m_3 < 2/d_0 < m_3 + 1$ gives
  $$
  u_1 := 2 - m_3 d_0 \;\in\; \left(0,\; \frac{2}{m_3 + 1}\right) \subseteq \left(0,\; \frac{2}{7}\right) \subset \left(0,\; \frac{5}{16}\right),
  $$
  so $u_1 \in J^*$ and $g = \frac{1}{a_3} - \frac{2 - u_1}{a_4}$ with $a_4 = m_3 a_3$.
- **Inductive block-pair construction ($s = 1, 2, \dots$):** Suppose $(m_1, \dots, m_{8s-5})$ have been chosen and $u_{2s-1} \in J^*$. By Theorem D2.1(3), $c_{2s-1} = 1$ and the integer $c_{2s} = t_{8s+3} - 1 \ge 2$ is already uniquely determined by $(m_1, \dots, m_{8s-5})$ independently of all subsequent multipliers. By Lemma D2.2a, there exist explicit tuples $(m_{8s-4}, m_{8s-3}, m_{8s-2}, m_{8s-1})$ and $(m_{8s}, m_{8s+1}, m_{8s+2}, m_{8s+3})$ in $\mathbb{Z}_{\ge 2}^4$ and $u_{2s+1} \in J^*$ such that
  $$
  u_{2s-1} = F_{m_{8s-4},\dots,m_{8s-1};\, 1}\!\bigl(F_{m_{8s},\dots,m_{8s+3};\, c_{2s}}(u_{2s+1})\bigr).
  $$
- **Exact convergence:** By induction on $S \ge 1$, telescoping the block identities gives
  $$
  y = \frac{1}{2} + \sum_{k=1}^{8S+3} \frac{1 - t_k(\mathbf{m})}{a_{k+1}} + \frac{u_{2S+1}}{a_{8S+4}}.
  $$
  Since $0 < u_{2S+1} < 5/16$ and $a_{8S+4} \ge 2^{8S+4} \to \infty$, we obtain $f(\mathbf{m}) = \frac{1}{2} + \sum_{k=1}^\infty \frac{1 - t_k(\mathbf{m})}{a_{k+1}} = y$ exactly. When $y$ is computable (so comparisons of rational affine transforms of $y$ against rationals are decidable, because $y \notin \mathbb{Q}$), every floor and branch test in Lemma D2.2a terminates effectively, yielding a computable chain $\mathbf{m}$. $\square$

*Explicit algebraic-irrational witnesses (Finite certificate, S5).* Running the exact quadratic-field algorithm of Theorem D2.2 through 4 block pairs ($a_{36}$, with exact telescoping remainder $0 < f - \text{partial} < \frac{5}{16 a_{36}}$ verified in $\mathbb{Q}(\sqrt{D})$) gives:
- For the golden-ratio inverse $\phi^{-1} = \frac{\sqrt{5}-1}{2} \in (1/2, 5/8)$: initial multipliers $[2, 2, 35, 21, 5, 5, 273, 397, 2, 401, 4101, 1542, 37, 359, 16079, \dots]$, with denominator $a_{36}$ having 135 decimal digits (error $< 10^{-134}$) and zero telescoping discrepancy in $\mathbb{Q}(\sqrt{5})$.
- For $\frac{1}{\sqrt{3}} \in (1/2, 5/8)$: initial multipliers $[2, 3, 27, 17, 2, 11, 264, 527, 2, 271, 5257, 2272, 2, 9333, 20283, \dots]$, with denominator $a_{36}$ having 127 decimal digits (error $< 10^{-126}$) and zero telescoping discrepancy in $\mathbb{Q}(\sqrt{3})$.

---

### 2.4 Explicit Infinite Rational Family and Exact Rational Exclusions

**Theorem D2.3 (Exact telescoping rational family in $\mathcal{S} \cap \mathbb{Q}$; Paper proof, verified S5).** Let $p_0 = m_1 m_2 \ge 4$ and $p = d_1 d_2 \ge 4$ be any two composite integers ($m_1, m_2, d_1, d_2 \ge 2$), and let $m_3 \ge 2$ be any integer. Define the computable chain $\mathbf{m}$ recursively by starting with $(m_1, m_2, m_3)$ and, for each $r = 1, 2, \dots$, letting $c_r = t_{4r+3} - 1 \ge 1$ (already determined by $m_1, \dots, m_{4r-1}$ since $a_{4r} \ge 2^{4r} \ge 4r + 4$) and setting
$$
(m_{4r},\; m_{4r+1},\; m_{4r+2},\; m_{4r+3}) := \bigl(p + 2,\; d_1,\; d_2,\; (p + 1)c_r - 1\bigr).
$$
Then $U_{4r}(\mathbf{m}) = \frac{1}{p+1}$ for every $r \ge 1$, and the exact limiting binary 1-frequency is the rational number
$$
f(\mathbf{m}) = \frac{1}{2} + \frac{1}{2 p_0} - \frac{2p + 1}{2 p_0 m_3 (p + 1)} \;\in\; \mathcal{S} \cap \mathbb{Q}.
$$

*Proof.* Since $p \ge 4$ and $c_r \ge 1$, we have $(p+1)c_r - 1 \ge 4 \ge 2$, so every multiplier is $\ge 2$. Moreover $2^{4r} \ge 4r + 4$ for every $r \ge 1$ ($r = 1$: $16 \ge 8$), so $c_r$ is determined before step $4r$ by Theorem D2.1(1). For every $r \ge 1$, direct algebra gives the exact fixed-point identity
$$
F_{p+2,\, d_1,\, d_2,\, (p+1)c_r - 1;\, c_r}\!\left(\frac{1}{p+1}\right)
= \frac{1}{p+2} + \frac{1}{(p+2)p}\left(1 - \frac{c_r - \frac{1}{p+1}}{(p+1)c_r - 1}\right)
= \frac{1}{p+2} + \frac{1}{(p+2)p} \cdot \frac{p}{p+1}
= \frac{1}{p+1}.
$$
Telescoping over $r = r_0, \dots, R$ yields exact remainder $\frac{1}{(p+1) a_{4R+4}} \to 0$, giving $U_{4r_0}(\mathbf{m}) = \frac{1}{p+1}$ for every $r_0 \ge 1$ and $f(\mathbf{m}) = \frac{1}{2} + \frac{1}{2p_0} - \frac{2 - 1/(p+1)}{2p_0 m_3} = \frac{1}{2} + \frac{1}{2p_0} - \frac{2p+1}{2p_0 m_3 (p+1)}$. $\square$

For example, choosing $p_0 = 4$ ($m_1 = m_2 = 2$) and $p = 4$ ($d_1 = d_2 = 2$) yields $f(\mathbf{m}) = \frac{3}{5}$ at $m_3 = 9$, $\frac{11}{20}$ at $m_3 = 3$, $\frac{29}{50}$ at $m_3 = 5$, and $\frac{41}{80}$ at $m_3 = 2$ (all verified through 8 blocks in S5).

**Theorem D2.4 (Sharp $U_4$-enclosure and exact rational exclusions $\frac{9}{16}, \frac{7}{12}, \frac{19}{32} \notin \mathcal{S}$; Paper proof, verified S4–S5).** For **every** chain $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$:
1. $U_8(\mathbf{m}) > \frac{10663}{14400\, m_8} > \frac{7}{10\, m_8} > 0$, and $U_{4r}(\mathbf{m}) < \frac{5}{4 m_{4r}} \le \frac{5}{8}$ for every $r \ge 1$.
2. For every $m_4 \ge 2$, $\frac{1}{m_4} < U_4(\mathbf{m}) < \frac{5}{4 m_4}$; consequently,
   $$
   U_4(\mathbf{m}) \;\in\; \left(0, \frac{1}{4}\right) \cup \left(\frac{1}{4}, \frac{5}{16}\right) \cup \left(\frac{1}{3}, \frac{5}{12}\right) \cup \left(\frac{1}{2}, \frac{5}{8}\right).
   $$
   In particular, $U_4(\mathbf{m}) \notin \{0, \frac{1}{4}\} \cup [\frac{5}{16}, \frac{1}{3}] \cup [\frac{5}{12}, \frac{1}{2}] \cup [\frac{5}{8}, \infty)$.
3. None of the three interior rationals $\frac{9}{16}, \frac{7}{12}, \frac{19}{32} \in (\frac{1}{2}, \frac{5}{8})$ belongs to $\mathcal{S}$. Hence $\mathcal{S} \subsetneq (\frac{1}{2}, \frac{5}{8})$.

*Proof.* (1) For any $r \ge 1$, the tail from $k = 4r + 3$ onward starts with $(1 - t_{4r+3})/a_{4r+4} \le -1/a_{4r+4}$, while its only positive terms occur at even $k = 4r + 4 + 2j$ ($j \ge 0$) with numerator $+1$ and $a_{k+1} \ge 2^{1 + 2j} a_{4r+4}$. Thus
$$
\sum_{k = 4r+3}^\infty \frac{1 - t_k}{a_{k+1}} \;\le\; -\frac{1}{a_{4r+4}} + \frac{1}{a_{4r+4}}\sum_{j=0}^\infty \frac{1}{2^{1+2j}} = -\frac{1}{3 a_{4r+4}} < 0,
$$
whence $U_{4r} < \frac{1}{m_{4r}} + \frac{1}{m_{4r} m_{4r+1} m_{4r+2}} \le \frac{5}{4 m_{4r}} \le \frac{5}{8}$.

For the lower bound on $U_8$: by Theorem D2.1(2), $1 - t_8 = +1$, $1 - t_9 = 0$, $1 - t_{10} = +1$, $1 - t_{11} \ge -4$ (as $t_{11} \in \{4, 5\}$), $1 - t_{15} = -1$, $1 - t_{19} = -2$, and for $k = 23 + 4j$ ($j \ge 0$), $1 - t_k \ge -(22 + 4j)$ (by $t_k \le k$). Combining $k = 10, 11$ gives $\frac{1}{a_{11}} - \frac{t_{11}-1}{a_{12}} \ge \frac{1}{a_{11}} - \frac{4}{2 a_{11}} = -\frac{1}{a_{11}} \ge -\frac{1}{4 a_9}$. Bounding all later negative terms via $a_{k+1} \ge 2^{k-8} a_9$ yields
$$
a_9 \sum_{k=8}^\infty \frac{1 - t_k}{a_{k+1}}
\;\ge\; 1 - \frac{1}{4} - \frac{1}{2^7} - \frac{2}{2^{11}} - \sum_{j=0}^\infty \frac{22 + 4j}{2^{15 + 4j}}
= 1 - \frac{1}{4} - \frac{1}{128} - \frac{1}{1024} - \frac{5344}{225 \cdot 32768}
= \frac{10663}{14400} > \frac{7}{10}
$$
(exact rational identity verified in S4; strict inequality holds because the omitted positive even term $k = 12$ contributes strictly $+1/a_{13} > 0$). Dividing by $m_8 = a_9/a_8$ gives $U_8 > \frac{10663}{14400 m_8} > 0$.

(2) Since $c_1 = 1$, $U_4 = \frac{1}{m_4}\!\left(1 + \frac{1}{m_5 m_6}\!\left(1 - \frac{1 - U_8}{m_7}\right)\right)$. By (1), $0 < U_8 < 5/8 < 1$, so $1 - \frac{1 - U_8}{m_7} > 1 - \frac{1}{m_7} \ge \frac{1}{2} > 0$, giving $U_4 > \frac{1}{m_4}$. Combined with $U_4 < \frac{5}{4 m_4}$ from (1), the intervals $(\frac{1}{m_4}, \frac{5}{4 m_4})$ for $m_4 = 2, 3, 4, 5$ and $m_4 \ge 6$ union to $(0, \frac{1}{4}) \cup (\frac{1}{4}, \frac{5}{16}) \cup (\frac{1}{3}, \frac{5}{12}) \cup (\frac{1}{2}, \frac{5}{8})$.

(3) Write $g = f - \frac{1}{2} = \frac{1}{a_3} - \frac{2 - U_4}{a_3 m_3}$, where $a_3 = 2 p_0$ ($p_0 \ge 4$ composite) must satisfy $a_3 < 1/g$ (since $U_4 < 5/8 < 2$), and $U_4 = 2 - m_3(1 - a_3 g)$ must lie in the allowed set of (2):
- **$f = \frac{7}{12}$ ($g = \frac{1}{12}$):** $a_3 < 12$ forces $a_3 = 8$, so $U_4 = 2 - \frac{m_3}{3}$. For $m_3 \le 4$, $U_4 \ge \frac{2}{3} > \frac{5}{8}$; for $m_3 = 5$, $U_4 = \frac{1}{3}$ (excluded); for $m_3 \ge 6$, $U_4 \le 0$ (excluded).
- **$f = \frac{19}{32}$ ($g = \frac{3}{32}$):** $a_3 < \frac{32}{3}$ forces $a_3 = 8$, so $U_4 = 2 - \frac{m_3}{4}$. For $m_3 \le 5$, $U_4 \ge \frac{3}{4} > \frac{5}{8}$; for $m_3 = 6, 7, 8$, $U_4 = \frac{1}{2}, \frac{1}{4}, 0$ (all excluded); for $m_3 \ge 9$, $U_4 < 0$.
- **$f = \frac{9}{16}$ ($g = \frac{1}{16}$):** $a_3 < 16$ forces $a_3 \in \{8, 12\}$. If $a_3 = 8$, $U_4 = 2 - \frac{m_3}{2} \in \{\dots, 1, \frac{1}{2}, 0, \dots\}$ (all excluded). If $a_3 = 12$, $U_4 = 2 - \frac{m_3}{4}$ (same excluded values $\frac{1}{2}, \frac{1}{4}, 0$).

(S5 also checks exhaustively that $\frac{9}{16}, \frac{7}{12}, \frac{19}{32}$ are the only rationals of denominator $\le 120$ excluded by the $U_4$-enclosure alone.) $\square$

**Negative controls for Part 2 (verified S6):** (i) Without the sharp $r = 1$ exclusion $U_4 \ne 1/3$, the triple $(a_3, m_3, U_4) = (8, 5, 1/3)$ formally hits $f = 7/12$. (ii) One cannot replace the explicit $r = 2$ lower bound $U_8 > 0$ by a blanket claim "$U_{4r} > 0$ for all $r$": on the all-2 chain $m_k \equiv 2$, at $r = 550$ ($k = 2203$), $t_{2203} = 12$ ($c_{550} = 11$), forcing $U_{2200} < \frac{5}{8} - \frac{11 - 5/8}{16} = -\frac{3}{128} < 0$ (verified S6).

**Open problem (Part 2).** Determine the complete set of excluded rationals $\bigl((1/2, 5/8) \cap \mathbb{Q}\bigr) \setminus \mathcal{S}$: specifically, whether $\mathcal{S}$ excludes infinitely many rationals inside $(1/2, 5/8)$ (via deeper $U_{4r}$ exclusions) or only a finite/computably enumerable sparse set of rationals.

---

## Milestone Checkpoint Card (for Wave 2)

| Field | Value |
| --- | --- |
| **Lane & Scope** | Phase 47 Wave 1 · Lane D (Transfer synthesis + GF-432 wildcard discovery) |
| **Files Owned & Produced** | [notes/phase47/w1-d-transfer-wildcard-neon.md](w1-d-transfer-wildcard-neon.md), [scripts/phase47_d_transfer_wildcard_neon.py](../../scripts/phase47_d_transfer_wildcard_neon.py) |
| **Part 1 Headline** | **Theorem D1.1** (Paper proof): exact invariance of $\{\mathrm{ac}(\mu)\}$ on fixed residue classes $n \equiv a \pmod t$, word-floor equivalence, and atom-tolerant discrepancy bounds $D^+_{t,a} \le 1-\rho$, $D^-_{t,a} \le 1-\sigma$. **Theorem D1.2** (Lean-supported paper proof, via prior GF-365 + GF-181): full residue-class base-6 word floors $\rho/6^L$, $\sigma/6^L$ and discrepancy bounds for $y = \alpha_{3,5}/7 + \sum_{j \ge 2} 6^{-j!}$. |
| **Part 2 Headline** | **Theorems D2.1–D2.4** (Paper proof + Finite certificate): exact 2-adic ruler law $t_k = v_2(k+1+\Omega(\mathbf{m}))$ with $\Omega \equiv 4 \pmod{16}$; **full irrational surjectivity** $(1/2, 5/8) \setminus \mathbb{Q} \subseteq \mathcal{S}$ (full Lebesgue measure $1/8$, explicit algebraic-irrational chains for $\phi^{-1}$ and $1/\sqrt{3}$); infinite rational fixed-point family $\frac{1}{2} + \frac{1}{2p_0} - \frac{2p+1}{2p_0 m_3(p+1)} \in \mathcal{S}$; exact rational exclusions $\{\frac{9}{16}, \frac{7}{12}, \frac{19}{32}\} \cap \mathcal{S} = \emptyset$ proving $\mathcal{S} \subsetneq (1/2, 5/8)$. |
| **Verification Status** | `python scripts/phase47_d_transfer_wildcard_neon.py` and `python -O scripts/phase47_d_transfer_wildcard_neon.py` both PASS (S1–S6); AST audit confirms `asserts=[]`, `float_constants=[]`, `float_names=[]`. |
| **Wave 2 Lean Formalization Targets** | (1) `NormalityChecker` lemma for **Theorem D2.1** (telescoping $w_k = k + \sum_{j<k} w_j \sum_{i=1}^{m_j-1} 2^{i a_j}$, $\Omega \equiv 4 \pmod{16}$, exact $v_2(w_k+1)$ values for $k \le 11$); (2) **Theorem D2.3** exact rational fixed-point identity $F_{p+2, d_1, d_2, (p+1)c - 1; c}(1/(p+1)) = 1/(p+1)$; (3) **Theorem D2.4** exact rational exclusion of $\frac{9}{16}, \frac{7}{12}, \frac{19}{32}$ from the $U_4$-enclosure; (4) **Lemma D2.2a** exact covering arithmetic inequalities (`invert_T1`, `invert_T2`, `invert_Tc`). |
| **Wave 2 Open Questions** | (1) Complete classification of $(1/2, 5/8) \cap \mathbb{Q} \setminus \mathcal{S}$ (finite vs. infinite excluded rationals); (2) Generalization of Theorem D2.2 to arbitrary $a_1 \ge 3$ and general base $b \ge 3$ divisibility-chain Lambert spectra; (3) Effective quantitative discrepancy rates on residue classes $n \equiv a \pmod t$ for $y = \alpha_{3,5}/7 + \sum_{j\ge 2} 6^{-j!}$ (combining Theorem D1.1 with GF-413 Lemma 5 / GF-181 I2.1). |
