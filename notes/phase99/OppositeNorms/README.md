# Three-quarter changing-base discrepancy via opposite norms and norm-`(-2)` Galois autocorrelation

**Phase 99 Track C · Independent proof, blind-pass reconciliation, zero-float certificate, and Lean 4 formalization.**

Fix a real quadratic field $K \subset \mathbb{R}$ in a chosen real embedding, with nontrivial Galois automorphism $\alpha \mapsto \bar{\alpha}$ and field norm $\mathrm{N}_{K/\mathbb{Q}}(\alpha) = \alpha \bar{\alpha} \in \mathbb{Q}$. Phase 98's changing-base three-quarter construction ([GF-715](../../phase98/MixedTraces/README.md)) required a **unit** $u \in \mathcal{O}_K^\times$ of norm $-1$ and left unit-norm-$+1$-only fields capped at $1/2$ for purely unit-power symmetric Laurent polynomials (`BA-381`). Here we prove independently, challenge against the frozen blind derivations ([C0-blind.md](../../../reviews/phase99/C0-blind.md) and [C1-blind.md](../../../reviews/phase99/C1-blind.md)), verify in zero-float arithmetic ([verify.py](verify.py), [expected.txt](expected.txt)), and formalize in Lean 4 ([Phase99OppositeNorms.lean](../../../NormalityChecker/Phase99OppositeNorms.lean)) that a norm-$-1$ unit is **unnecessary**:

1. **General conjugate-coefficient Laurent engine (`Kernel-verified` in `Phase99OppositeNorms.lean`):** Taking **only** a positive norm-$+1$ unit $u \in \mathcal{O}_K^\times$ ($u > 1$, $z = u^k$) and placing arithmetic norm information inside algebraic-integer Laurent coefficients $P(Z) = \sum_j c_j Z^j \in \mathcal{O}_K[Z, Z^{-1}]$ satisfying conjugate reflection $c_{-j} = \bar{c}_j$ guarantees $P(z) \in \mathbb{Z}$. If $P$ is **nonconstant**, then after leading-sign normalization one has $b = A q P(z) \ge 2$ for explicit $k$. Exact integer-trace subtraction leaves $(A q)^i c_{i,0} x + (A q)^i (x - \bar{x}) \sum_{j > 0} d_{-j} z^{-j}$, and the uniform error modulus is at most $|x - \bar{x}| (A q H)^N / z$ for all $1 \le i < N$. At $i = 0$ both low-frequency coefficients vanish, so the signed-error statements below apply on $1 \le i < N$.
2. **C0 — Rational norm $-1$ with denominators (`ACCEPTED`; $\mathbb{Q}(\sqrt{34})$ and general $\mathrm{N}_{K/\mathbb{Q}}(\eta) = -1$):** Clearing a positive integer denominator $d \ge 1$ of a field element $\eta \in K^\times$ of norm $-1$ gives $\alpha = d \eta \in \mathcal{O}_K$ with $\mathrm{N}_{K/\mathbb{Q}}(\alpha) = -d^2$. Setting $P(Z) = \alpha Z + \bar{\alpha} Z^{-1} + d(Z^N + Z^{-N})$ forces $[Z^0] P^i = 0$ whenever $4 \nmid i$ ($0 \le i < N$), $[Z^0] P^{2s} = d^{2s} \binom{2s}{s} [v^s] (1 - v^2)^s$, and $[Z^0] P^4 = -12 d^4$ ($N \ge 5$). For every fixed irrational $x \in K \setminus \mathbb{Q}$, unsteered evaluation ($q = 1$, $N \ge 2$) gives $D_N(x; b_N) > \frac{3}{4} - \frac{13}{16 N}$ in $O_x(N^2)$ bits (`Kernel-verified` existence), and steering $-12 d^4 A^4 x q^4$ into $(0, \frac{1}{32 N})$ gives $D_N(x; b_N) > \frac{3}{4} + \frac{1}{8 N}$ for all $N \ge 5$ in $O_x(N^2 \log N)$ bits (`Kernel-verified` conditional on $q$; `Paper proof` unconditionally via [GF-714 Lemma D1](../../phase98/HalfThreshold/README.md#21-statement-and-independent-proof-weyl-differencing--triangular-tent) **or** via `C0-blind`'s search-free quartic identity below).
3. **Audit of `C0-blind.md` and its search-free quartic steering (`CONFIRMED` on the identities, finite orbits, and search-free construction checked below):** In $\mathbb{Q}(\sqrt{34})$ ($\mathcal{O}_K = \mathbb{Z}[\sqrt{34}]$, fundamental unit $u = 35 + 6\sqrt{34}$ of norm $+1$, no unit of norm $-1$), the identity $3^2 + 5^2 = 34$ yields both $d = 3$ ($a = 5 + \sqrt{34}$, minimal denominator, $[Z^0] P^4 = -972$) and $d = 5$ ($\alpha = 3 + \sqrt{34}$, $[Z^0] P^4 = -7500$). Furthermore, `C0-blind.md` §4's inner polynomial $P_{\mathrm{sf}}(X) = c(1 + X - X^2) + a X^5$ ($\mathrm{N}(a) = -\nu_0$, $\mathrm{N}(c) = +\nu_0$) satisfies the exact self-conjugate quartic norm cancellation $[X^0]\bigl(P_{\mathrm{sf}}(X)^2 \bar{P}_{\mathrm{sf}}(X^{-1})^2\bigr) = (11 - 12 + 1)\nu_0^2 = 0$ (`Kernel-verified` as `searchFree_quartic_central_zero`). Substituting $(a p, c p)$ with $p = P_{\mathrm{sf}}(u^r)$ eliminates Lemma D1 completely on all norm-$-1$ fields and reduces deterministic runtime from $O_x(N^{24} \log^2 N)$ to $O_x(N^4 \log^2 N)$ bit operations.
4. **C1 — Rational norm $-2$ and Galois autocorrelation (`ACCEPTED`; $\mathbb{Q}(\sqrt{3})$, $\mathbb{Q}(\sqrt{219})$, and general $\mathrm{N}_{K/\mathbb{Q}}(t) = -2$):** Even when $K$ has **no** rational element of norm $-1$ at all (as in $\mathbb{Q}(\sqrt{3})$, where $p^2 + r^2 = 3 q^2$ has no nontrivial integer solution), any $t \in K^\times$ with $\mathrm{N}_{K/\mathbb{Q}}(t) = -2$ and $h := -t / \bar{t} = t^2 / 2 > 0$ satisfies the exact two-term Galois autocorrelation identity
   ~~~math
   g(Y)\,\bar{g}(Y^{-1}) = h Y^2 + \bar{h} Y^{-2}, \qquad g(Y) := 1 + t Y + h Y^2
   ~~~
   (`Kernel-verified` as `c1G_autocorrelation` and `c1G_autocorrelation_of_div`). Clearing denominators of $1, t, h$ by $d \in \mathbb{Z}_{\ge 1}$ and setting $P(Z) = d\bigl(Z g(Z^N) + Z^{-1}\bar{g}(Z^{-N})\bigr)$ gives separate balance $j + N \ell = 0 \iff j = \ell = 0$ for $|j| \le i < N$, $[Z^0] P^{2s} = d^{2s} \binom{2s}{s} [Y^0] (h Y^2 + \bar{h} Y^{-2})^s$, vanishing for all $4 \nmid i < N$, and **positive** $[Z^0] P^4 = +12 d^4$ ($N \ge 5$). Unsteered and conditional-steered extreme discrepancy bounds match C0 (`Kernel-verified`), and Lemma D1 closes $D_N(x; b_N) > \frac{3}{4} + \frac{1}{8 N}$ for all $N \ge 5$ (`Paper proof`).
5. **Critical challenge of `C1-blind.md`'s one-sided star-discrepancy claim (`CONFIRMED` on the binomial formulae, sign conditions, anti-aliasing margin, and finite orbit brackets checked below; then generalized):** `C1-blind.md` works on $\mathbb{Q}(\sqrt{3})$ via $\tilde{h}(W_1, W_2) = (W_1 + W_1^{-1})(W_2 + W_2^{-1}) - \sqrt{2}(W_1 - W_1^{-1})$ at odd half-unit powers $W_1 = w^r, W_2 = w^{r m_N}$ ($w = \sqrt{2 + \sqrt{3}}$, $m_N \ge N + 3$ odd) and claims **strict one-sided star discrepancy** $D_N^\star(x; b_N) > \frac{3}{4} + \frac{3}{16 N}$ for all $N \ge 5$. The independent check below confirms those listed ingredients. The size enclosure in `C1-blind.md` that writes $14 \le w^{r(m+1)}$ is replaced here by $T_2 = 14$ together with the positive remainder $T_{r(m-1)/2} - S_r > 0$, since $w^4 = 7 + 4\sqrt{3} < 14$. Establishing the exact bivariate scale duality between C1 and `C1-blind.md` reveals why C1's own denominator-cleared polynomial $P(Z) = d\bigl(Z g(Z^N) + Z^{-1}\bar{g}(Z^{-N})\bigr)$ **also** has strictly positive leading negative-power coefficients ($d_{-1} > 0$ for odd $i$ with $1 \le i < N$ and $d_{-1} = 0, d_{-2} > 0$ for even $i$ with $1 \le i < N$, with zero aliasing even at $m = N$), extending one-sided star discrepancy $D_N^\star(x; b_N) > \frac{3}{4} + \frac{3}{16 N}$ to **every** real quadratic field with a rational element of norm $-2$ (including $\mathbb{Q}(\sqrt{219})$, where $\mathcal{O}_K = \mathbb{Z}[\sqrt{219}]$ has no integral element of norm $-1$ or $\pm 2$, while $1$ and $74 + 5\sqrt{219}$ have norm $+1$).

### Strict evidence separation and scope boundaries

| Layer / Claim | Evidence label | Exact boundary / remaining hypothesis |
|---|---|---|
| `ConjugateLaurent` trace expansion, uniform error bound, C0 & C1 `[Z^0] P^{2s}` and `∓12 d^4`, `C0-blind` `[X^0] R(X) = 0`, `√34` & `√3` unsteered $D_N > \frac{3}{4} - \frac{13}{16N}$ ($N \ge 2$), `√34` & `√3` conditional-steered $D_N > \frac{3}{4} + \frac{1}{8N}$ ($N \ge 5$), `ℚ(√3)` norm-`(-1)` impossibility, `ℤ[√34]` norm-`(-1)` unit impossibility, and negative controls | `Kernel-verified` | Proved in [Phase99OppositeNorms.lean](../../../NormalityChecker/Phase99OppositeNorms.lean) on standard axioms `{propext, Classical.choice, Quot.sound}` only. Conditional-steered theorems take `q ≥ 1` with `0 < Int.fract (∓12 d^4 A^4 x q^4) < 1/(32N)` as an explicit hypothesis. |
| Unconditional $D_N(x; b_N) > \frac{3}{4} + \frac{1}{8N}$ ($N \ge 5$) via Lemma D1 (`C0` & `C1`) or search-free quartic steering (`C0`), one-sided star upgrade $D_N^\star(x; b_N) > \frac{3}{4} + \frac{3}{16N}$ (`C1`), bit-operation bounds, and `GF-697 §4` single-permutation compilation | `Paper proof` | Uses [GF-714 Lemma D1](../../phase98/HalfThreshold/README.md) ($d = 4, c = 32$) for D1-steered routes and [GF-697 §4](../../phase96/BinarySearch/README.md) for permutation compilation. Fixed source/field data $x \in K \setminus \mathbb{Q}$ (not uniform in varying discriminant $\Delta_K$). |
| 30 recomputed original orbits, `C0-blind` $d = 3$ & search-free orbits, `C1-blind` $-S_r / +S_r$ star checks, $\mathbb{Q}(\sqrt{219})$ denominator-$25$ orbits, and 7 fail-closed negative controls | `Finite certificate` | Replayed by [verify.py](verify.py) matching [expected.txt](expected.txt) byte-for-byte under `python -I -B` and `python -I -B -O` on Windows and Linux. The parity control requires `s_odd_sqrt3(2)` to raise `r_must_be_odd`. The time-4 sign control keeps magnitude $|12|$ and switches only the steering side. Finite computations certify only their stated finite inputs. |

- **No height cap, no fixed gain above $3/4$, no all-quadratic claim, and zero fixed-base transfer:** Emitted bases have $O_x(N^2)$ bits unsteered and $O_x(N^2 \log N)$ bits steered ($b_N \gg 2^N$, leaving linear-cap questions untouched). The strict excess over $3/4$ is $\Theta(1/N)$ and gives no fixed $3/4 + \delta$ threshold. Real quadratic fields lacking both rational norm $-1$ and rational norm $-2$—such as $\mathbb{Q}(\sqrt{7})$ (§1.1)—do **not** qualify for either C0 or C1. Changing-base concentration $b_N \to \infty$ transfers zero information to any fixed radix $b_0 \ge 2$ (§5.4) and changes **zero** benchmark statuses in `BC-01`…`BC-50`, `BF`, `EOP`, or `OB` (`BC-02` $\sqrt{3}$ remains `Open`). Cross-model review and formal proof checking are not independent human peer review.

---

## 1. Four-tier norm hierarchy and relation to existing literature

### 1.1 Distinguishing order units, maximal-order integers, and rational field norms

In a real quadratic field $K = \mathbb{Q}(\sqrt{D})$ ($D > 1$ squarefree), four progressively broader negative-norm conditions must be kept strictly distinct:

1. **Unit of norm $-1$ in a specific order $\mathcal{O} \subseteq \mathcal{O}_K$:** Even when $\mathcal{O}_K^\times$ contains a norm-$-1$ unit, a non-maximal order $\mathcal{O}$ can exclude it. For $K = \mathbb{Q}(\sqrt{2})$, $\mathcal{O}_K = \mathbb{Z}[\sqrt{2}]$ has fundamental unit $1 + \sqrt{2}$ of norm $-1$, whereas the suborder $\mathcal{O} = \mathbb{Z}[2\sqrt{2}]$ has elements $a + 2 b \sqrt{2}$ of norm $a^2 - 8 b^2 \equiv a^2 \not\equiv -1 \pmod 8$, so $\mathcal{O}^\times$ has only norm-$+1$ units (generated by $3 + 2\sqrt{2}$).
2. **Unit (equivalently algebraic integer) of norm $-1$ in $\mathcal{O}_K$ vs. rational field element of norm $-1$ in $K^\times$:** Any $\alpha \in \mathcal{O}_K$ with $\mathrm{N}_{K/\mathbb{Q}}(\alpha) = -1$ has inverse $-\bar{\alpha} \in \mathcal{O}_K$ and is automatically a unit, which is what [GF-715](../../phase98/MixedTraces/README.md) used. By contrast, $\eta \in K^\times$ satisfies $\mathrm{N}_{K/\mathbb{Q}}(\eta) = -1$ if and only if $p^2 - D q^2 = -r^2$ has a nontrivial integer solution ($r \ne 0$), i.e. $D = (p/q)^2 + (r/q)^2$ is a sum of two rational squares. In $K = \mathbb{Q}(\sqrt{34})$, $34 = 3^2 + 5^2$ supplies rational norm-$-1$ elements $\frac{5 + \sqrt{34}}{3}$ and $\frac{3 + \sqrt{34}}{5}$, yet $\mathcal{O}_K = \mathbb{Z}[\sqrt{34}]$ contains **no** unit of norm $-1$ (Proposition 1 below; the fundamental unit $35 + 6\sqrt{34}$ has norm $+1$).
3. **Algebraic integer of norm $-2$ in $\mathcal{O}_K$ vs. rational field element of norm $-2$ in $K^\times$:** In $K = \mathbb{Q}(\sqrt{3})$, $p^2 + r^2 = 3 q^2$ is locally obstructed at $3$, so $K^\times$ has **no** rational element of norm $-1$ even with arbitrary denominators, yet $\pi = 1 + \sqrt{3} \in \mathcal{O}_K = \mathbb{Z}[\sqrt{3}]$ has $\mathrm{N}_{K/\mathbb{Q}}(\pi) = -2$. Strictly beyond integral norm-$-2$ witnesses, consider $K = \mathbb{Q}(\sqrt{219})$ ($219 = 3 \cdot 73 \equiv 3 \pmod 4$, so $\mathcal{O}_K = \mathbb{Z}[\sqrt{219}]$):
   - Since $3 \mid 219$, $p^2 + r^2 = 219 q^2$ forces $3 \mid p, r$ and $3 \mid q$, so $K^\times$ has **no** rational element of norm $-1$.
   - The fundamental norm-$+1$ unit is $u_{219} = 74 + 5\sqrt{219}$ ($74^2 - 219 \cdot 5^2 = 5476 - 5475 = 1$), and $1$ likewise has norm $+1$. Any $\alpha = a + b\sqrt{219} \in \mathbb{Z}[\sqrt{219}]$ of norm $\in \{-2, -1, +1, +2\}$ can be multiplied by a power of $u_{219}$ into $1 \le |\alpha| < u_{219} < 148$, where $|\bar{\alpha}| \le 2 / |\alpha| \le 2$ forces $2 |b| \sqrt{219} \le |\alpha| + |\bar{\alpha}| < 150$, hence $|b| \le 5$. Exhaustive inspection of $219 b^2 + \delta$ for $0 \le b \le 5$ and $\delta \in \{-2, -1, +1, +2\}$ finds only $b = 0, \delta = 1$ ($\pm 1$) and $b = 5, \delta = 1$ ($\pm u_{219}$). Thus $\mathcal{O}_K = \mathbb{Z}[\sqrt{219}]$ contains **no** algebraic integer of norm $-1$ or $\pm 2$.
   - Nevertheless, $13^2 - 219 \cdot 1^2 = -50 = -2 \cdot 5^2$, so $t = \frac{13 + \sqrt{219}}{5} \in K^\times$ has **rational field norm $-2$**, $h = -\frac{t}{\bar{t}} = \frac{194 + 13\sqrt{219}}{25}$, and denominator $d = 25$ clears $g(Y) = 1 + t Y + h Y^2$ into $\mathbb{Z}[\sqrt{219}][Y]$.
4. **Fields lacking both rational norm $-1$ and rational norm $-2$:** In $K = \mathbb{Q}(\sqrt{7})$, nonzero squares modulo $7$ lie in $\{1, 2, 4\}$, whereas $-r^2 \bmod 7 \in \{3, 5, 6\}$ and $-2 r^2 \bmod 7 \in \{3, 5, 6\}$ for $7 \nmid r$. By descent modulo $7$, neither $p^2 - 7 q^2 = -r^2$ nor $p^2 - 7 q^2 = -2 r^2$ has any nontrivial integer solution. Hence neither C0 nor C1 applies to $\mathbb{Q}(\sqrt{7})$.

### 1.2 Literature check

We checked whether either C0 or C1 follows directly from standard published results on fractional parts of powers, normal numbers, or polynomial autocorrelation:

- **Pisot–Vijayaraghavan sequences vs. integer bases:** Classical theorems of Pisot (1938), Vijayaraghavan (1940), and Dubickas (see Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge Univ. Press, 2012, Ch. 3) analyze $\{\xi \alpha^n\}$ for a fixed **irrational** algebraic Pisot base $\alpha$ (where $\mathrm{Tr}(\xi \alpha^n) \in \mathbb{Z}$ drives $\|\xi \alpha^n\| \to 0$). When the radix $b \in \mathbb{Z}_{\ge 2}$ must be a **rational integer** and $x$ is a quadratic irrational, a single rational convergent denominator $q$ with $\|q x\| \asymp 1/q$ loses localization already at $i = 2$ ($q \|q x\| \asymp 1$), while fixed-base theorems of Ridout / Kaneko bound nonzero digit counts along one fixed radix $b_0$ rather than constructing horizon-dependent bases $b_N$.
- **Indefinite Galois autocorrelation vs. complex Hermitian autocorrelation:** In classical harmonic analysis and sequence design (Barker sequences, Golay complementary pairs), the complex-conjugate autocorrelation $g(Y) g^*(Y^{-1})$ of any nonzero polynomial $g(Y) = \sum_j g_j Y^j \in \mathbb{C}[Y]$ has strictly positive constant term $[Y^0]\bigl(g(Y) g^*(Y^{-1})\bigr) = \sum_j |g_j|^2 > 0$. C1's identity $g(Y)\bar{g}(Y^{-1}) = h Y^2 + \bar{h} Y^{-2}$ with **zero** central term $1 + t \bar{t} + h \bar{h} = 1 - 2 + 1 = 0$ exists solely because real-quadratic Galois conjugation $\alpha \mapsto \bar{\alpha}$ induces an **indefinite** norm form $a^2 - D b^2$ on $K \subset \mathbb{R}$.
- **Relation to Phase 98 `GF-715` and `BA-381`:** `BA-381` proves that any **nonzero** Laurent polynomial $f(Z) \in \mathbb{Z}[Z, Z^{-1}]$ taking integer values at infinitely many powers of a norm-$+1$ unit $u$ satisfies $f(Z^{-1}) = f(Z)$ and hence $[Z^0] f^{2s} = \sum_j ([Z^j] f^s)^2 \ge 1$, capping formal cancellation at $\lfloor N/2 \rfloor$. The constant zero polynomial has sum of squares $0$ and is excluded from that lower bound. C0 and C1 evade `BA-381` without needing a norm-$-1$ unit by enlarging the coefficient ring from $\mathbb{Z}$ to $\mathcal{O}_K$ under the conjugate-reflection law $c_{-j} = \bar{c}_j$. No priority claim over outside mathematical literature is made.

---

## 2. General conjugate-coefficient Laurent engine

**Theorem 1 (`Kernel-verified` in `Phase99OppositeNorms.lean` as `QuadraticOrderData.eval_int`, `evalFirst_ge_two`, `conjugate_trace_expansion`, `abs_conjugate_error_le`).** *Let $K \subset \mathbb{R}$ be a real quadratic field, $x \in K \setminus \mathbb{Q}$, $A \in \mathbb{Z}_{\ge 1}$ with $A x \in \mathcal{O}_K$, and $u \in \mathcal{O}_K^\times$ a norm-$+1$ unit with $u > 1$ (so $\bar{u} = u^{-1}$). Let $P(Z) = \sum_{j = -L}^{L} c_j Z^j \in \mathcal{O}_K[Z, Z^{-1}]$ satisfy conjugate reflection $c_{-j} = \bar{c}_j$ for all $j \in \mathbb{Z}$, and let $H \ge \max\bigl(1, \sum_{j = -L}^L |c_j|\bigr)$ in the chosen real embedding. Set $z = u^k$ ($k \in \mathbb{Z}_{\ge 1}$) and $b = A q P(z)$ ($q \in \mathbb{Z}_{\ge 1}$).*

1. **Rational integrality and explicit base threshold:** *$c_0 = \bar{c}_0 \in \mathbb{Z}$, and*
   ~~~math
   P(z) = c_0 + \sum_{j = 1}^{L} \mathrm{Tr}_{K/\mathbb{Q}}(c_j u^{k j}) \in \mathbb{Z}.
   ~~~
   *If $P$ is nonconstant with top positive index $L \ge 1$ and $c_L > 0$ (achieved after replacing $P$ by $-P$ if $c_L < 0$), then every $k \ge 1$ satisfying $z = u^k \ge (H + 2) / c_L$ yields $P(z) \ge 2$ and hence $b = A q P(z) \ge 2$.*
2. **Exact conjugate trace subtraction:** *For every integer $i \ge 1$, $P(Z)^i = \sum_j d_j Z^j$ satisfies $d_j \in \mathcal{O}_K$, $d_{-j} = \bar{d}_j$, and $d_0 \in \mathbb{Z}$. Defining the rational integer*
   ~~~math
   M_i := A^{i - 1} q^i \sum_{j > 0} \mathrm{Tr}_{K/\mathbb{Q}}\bigl((A x) d_j u^{k j}\bigr) \in \mathbb{Z},
   ~~~
   *one has the exact identity*
   ~~~math
   b^i x - M_i = (A q)^i d_0 x + (A q)^i (x - \bar{x}) \sum_{j > 0} d_{-j} z^{-j}.
   ~~~
3. **Uniform-in-$N$ error bound:** *For every horizon $N \ge 2$ and every $1 \le i < N$,*
   ~~~math
   \left|(A q)^i (x - \bar{x}) \sum_{j > 0} d_{-j} z^{-j}\right|
   \le |x - \bar{x}| \frac{(A q H)^i}{z}
   \le |x - \bar{x}| \frac{(A q H)^N}{z}.
   ~~~

**Proof.**
(1) Since $c_{-j} = \bar{c}_j$, $c_0 = \bar{c}_0 \in \mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$. For $j \ge 1$, $\overline{c_j z^j} = \bar{c}_j \bar{u}^{k j} = c_{-j} z^{-j}$, so $c_j z^j + c_{-j} z^{-j} = \mathrm{Tr}_{K/\mathbb{Q}}(c_j u^{k j}) \in \mathbb{Z}$ because $c_j, u^{k j} \in \mathcal{O}_K$. When $L \ge 1$, $c_L > 0$, and $c_j = 0$ for $j > L$, we have $\sum_{j < L} |c_j| = \|P\|_1 - c_L < H$, so for $z \ge (H + 2)/c_L > 1$:
~~~math
P(z) \ge c_L z^L - \sum_{j = -L}^{L - 1} |c_j| z^{L - 1} \ge z^{L - 1}(c_L z - H) \ge 1 \cdot 2 = 2.
~~~

(2) Conjugation $\sum c_j Z^j \mapsto \sum \bar{c}_j Z^{-j}$ is a ring endomorphism of $\mathcal{O}_K[Z, Z^{-1}]$ fixing $P$, so it fixes $P^i = \sum_j d_j Z^j$, giving $d_{-j} = \bar{d}_j$ and $d_0 \in \mathbb{Z}$. Because $A x, d_j, u^{k j} \in \mathcal{O}_K$ and $i \ge 1$, $M_i \in \mathbb{Z}$ and
~~~math
A(d_j z^j + d_{-j} z^{-j}) x - \mathrm{Tr}_{K/\mathbb{Q}}\bigl((A x) d_j z^j\bigr)
= (A d_j z^j x + A d_{-j} z^{-j} x) - (A x d_j z^j + A \bar{x} \bar{d}_j z^{-j})
= A(x - \bar{x}) d_{-j} z^{-j},
~~~
since $\bar{d}_j = d_{-j}$. Multiplying by $A^{i-1} q^i$ and summing over $j > 0$ adds $(A q)^i d_0 x$ to yield the exact decomposition.

(3) Viewed in $\mathbb{R}[Z, Z^{-1}]$ via the chosen embedding, submultiplicativity of the $\ell^1$ norm gives $\sum_{j > 0} |d_{-j}| \le \sum_{t \in \mathbb{Z}} |d_t| \le \bigl(\sum_{t \in \mathbb{Z}} |c_t|\bigr)^i \le H^i$. Since $z > 1$ implies $z^{-j} \le z^{-1}$ for $j \ge 1$ and $A q H \ge 1$ implies $(A q H)^i \le (A q H)^N$ for $1 \le i < N$, the bound follows immediately. $\square$

---

## 3. C0 · Rational norm $-1$ with denominators, $\mathbb{Q}(\sqrt{34})$, and search-free quartic steering

### 3.1 Arithmetic of $\mathbb{Q}(\sqrt{34})$ and reconciliation of $d = 3$ vs. $d = 5$

**Proposition 1 (`Paper proof`; negative-Pell impossibility `Kernel-verified` as `sqrt34_no_norm_neg_one_unit`).** *Let $K = \mathbb{Q}(\sqrt{34})$.*

1. **Full ring of integers:** $\mathcal{O}_K = \mathbb{Z}[\sqrt{34}]$.
   *Proof.* Any $\beta \in \mathcal{O}_K$ has rational trace and norm, so $\beta = (a + b\sqrt{34})/2$ with $a, b \in \mathbb{Z}$ ($34$ is squarefree) and $(a^2 - 34 b^2)/4 \in \mathbb{Z}$. Thus $a^2 \equiv 2 b^2 \pmod 4$. Squares modulo $4$ are $0$ or $1$, forcing $2 \mid a$ and then $4 \mid 2 b^2 \implies 2 \mid b$, so $\beta \in \mathbb{Z}[\sqrt{34}]$. $\square$
2. **Minimal positive norm-$+1$ unit and absence of a norm-$-1$ unit:** *The fundamental positive unit of $\mathcal{O}_K$ is $u = 35 + 6\sqrt{34}$ ($\mathrm{N}(u) = 35^2 - 34 \cdot 6^2 = 1225 - 1224 = +1$), and $a^2 - 34 b^2 = -1$ has **no** integer solution.*
   *Proof.* Any unit $v = a + b\sqrt{34} \in (1, u]$ has $\bar{v} = \pm v^{-1} \in [-1, 1)$, so $0 < 2 b \sqrt{34} = v - \bar{v} < u + 1 < 72$, giving $1 \le b \le 6$. For $b = 1, \dots, 5$, $34 b^2 \in \{34, 136, 306, 544, 850\}$ has no square neighbor $34 b^2 \pm 1$; at $b = 6$, $34 \cdot 36 = 1224$ has $1223$ non-square and $1225 = 35^2$. Since every unit $\pm w \ne \pm 1$ shifts by a power of $u$ into $(1, u]$, $\mathcal{O}_K^\times = \{\pm u^n : n \in \mathbb{Z}\}$ and every unit has norm $+1$. (In Lean, `sqrt34_no_norm_neg_one_unit` proves $a^2 - 34 b^2 \ne -1$ directly by Fermat descent $(a, b) \mapsto (|35 a - 204 b|, 35 b - 6 a)$, which strictly decreases $b \ge 2$ since $(34 b)^2 < 36(34 b^2 - 1) = (6 a)^2 < (35 b)^2$.) $\square$
3. **Rational norm-$-1$ witnesses ($d = 3$ minimal vs. $d = 5$):** *From $3^2 + 5^2 = 34$, both*
   ~~~math
   \eta_3 := \frac{5 + \sqrt{34}}{3} \quad (\alpha_3 = 5 + \sqrt{34},\ \mathrm{N}(\alpha_3) = -3^2 = -9,\ d = 3)
   ~~~
   *and*
   ~~~math
   \eta_5 := \frac{3 + \sqrt{34}}{5} \quad (\alpha_5 = 3 + \sqrt{34},\ \mathrm{N}(\alpha_5) = -5^2 = -25,\ d = 5)
   ~~~
   *satisfy $\mathrm{N}_{K/\mathbb{Q}}(\eta_3) = \mathrm{N}_{K/\mathbb{Q}}(\eta_5) = -1$. Denominator $d = 3$ (found in [C0-blind.md](../../../reviews/phase99/C0-blind.md)) is minimal: $d = 1$ is excluded by (2), and $a^2 - 34 b^2 = -4$ forces $2 \mid a \implies 4 a_0^2 - 34 b^2 = -4 \implies 2 \mid b$, reducing to $d = 1$.*

### 3.2 Two-scale constant-term theorem for C0

**Theorem 2 (`Kernel-verified` as `c0Poly_even_central`, `c0Poly_central_zero_of_not_dvd`, `c0Poly_central_four`).** *Let $\alpha \in \mathcal{O}_K$ and $d \in \mathbb{Z}_{\ge 1}$ satisfy $\alpha \bar{\alpha} = -d^2$, and for $m \in \mathbb{Z}_{\ge 2}$ set*

~~~math
P(Z) := \alpha Z + \bar{\alpha} Z^{-1} + d(Z^m + Z^{-m}).
~~~

*Then $P$ satisfies $c_{-j} = \bar{c}_j$ with $\|P\|_1 = |\alpha| + |\bar{\alpha}| + 2 d$ independent of $m$, and for every $0 \le i < m$:*

1. *If $i$ is odd, $[Z^0] P(Z)^i = 0$.*
2. *If $i = 2s < m$,*
   ~~~math
   [Z^0] P(Z)^{2s}
   = d^{2s} \binom{2s}{s} \sum_{r = 0}^{s} (-1)^r \binom{s}{r}^2
   = d^{2s} \binom{2s}{s} [v^s] (1 - v^2)^s,
   ~~~
   *which equals $0$ when $s$ is odd ($4 \nmid i$) and $(-1)^{s/2} d^{2s} \binom{2s}{s}\binom{s}{s/2}$ when $s$ is even ($4 \mid i$).*
3. *In particular, for $0 \le i < m$, $[Z^0] P(Z)^i = 0$ whenever $4 \nmid i$, and for $m \ge 5$, $[Z^0] P(Z)^4 = -12 d^4$ (`-972` for $d = 3$, `-7500` for $d = 5$).*

**Proof.** Expand $P(Z)^i = \sum_{k = 0}^i \binom{i}{k} (\alpha Z + \bar{\alpha} Z^{-1})^k \bigl(d(Z^m + Z^{-m})\bigr)^{i - k}$. Any monomial from $(\alpha Z + \bar{\alpha} Z^{-1})^k$ has $Z$-exponent $j = 2a - k$ with $|j| \le k \le i < m$, while any monomial from $(Z^m + Z^{-m})^{i - k}$ has exponent $m \ell$ ($\ell = 2b - (i - k)$). Since $|j| < m$, $j + m \ell = 0$ forces $\ell = 0$ and $j = 0$ separately. When $i$ is odd, $k$ and $i - k$ have opposite parity, so $2a = k$ and $2b = i - k$ cannot hold simultaneously and $[Z^0] P^i = 0$. When $i = 2s < m$, balance requires $k = 2r$, $a = r$, and $b = s - r$ ($0 \le r \le s$), contributing
~~~math
\sum_{r = 0}^s \binom{2s}{2r} \binom{2r}{r} (\alpha \bar{\alpha})^r \binom{2(s - r)}{s - r} d^{2(s - r)}
= d^{2s} \sum_{r = 0}^s \frac{(2s)!}{(r!)^2 ((s - r)!)^2} (-1)^r
= d^{2s} \binom{2s}{s} \sum_{r = 0}^s (-1)^r \binom{s}{r}^2.
~~~
Comparing $[v^s]$ on both sides of $(1 - v)^s (1 + v)^s = (1 - v^2)^s$ identifies $\sum_{r = 0}^s (-1)^r \binom{s}{r}^2 = [v^s] (1 - v^2)^s$, which vanishes for odd $s$ and equals $(-1)^{s/2}\binom{s}{s/2}$ for even $s$. Setting $s = 2$ gives $d^4 \binom{4}{2}(-2) = -12 d^4$. $\square$

### 3.3 Independent verification of `C0-blind.md`'s search-free quartic steering

In [C0-blind.md](../../../reviews/phase99/C0-blind.md) §4, instead of invoking Lemma D1 to steer $-12 d^4 A^4 x q^4 \pmod 1$, the blind pass introduced an algebraic inner trace polynomial. We independently verify every step:

**Proposition 2 (`Paper proof`; formal quartic cancellation `Kernel-verified` as `searchFree_quartic_central_zero`).** *Let $a, c \in \mathcal{O}_K$ satisfy $a > 0, c > 0$ in the chosen embedding with $\mathrm{N}_{K/\mathbb{Q}}(a) = -\nu_0 < 0$ and $\mathrm{N}_{K/\mathbb{Q}}(c) = +\nu_0 > 0$ (for example $a = d \eta > 0, c = d \in \mathbb{Z}_{\ge 1}, \nu_0 = d^2$). Define*

~~~math
P_{\mathrm{sf}}(X) := c(1 + X - X^2) + a X^5, \qquad R(X) := P_{\mathrm{sf}}(X)^2 \bar{P}_{\mathrm{sf}}(X^{-1})^2.
~~~

1. **Exact quartic norm cancellation:** *Expanding $P_{\mathrm{sf}}(X)^2 = c^2(1 + 2 X - X^2 - 2 X^3 + X^4) + 2 a c (X^5 + X^6 - X^7) + a^2 X^{10}$ gives three disjoint exponent blocks $\{0..4\}$, $\{5..7\}$, $\{10\}$. Summing the norms of all coefficients yields*
   ~~~math
   [X^0] R(X) = \sum_{j = 0}^{10} \mathrm{N}_{K/\mathbb{Q}}\bigl([X^j] P_{\mathrm{sf}}(X)^2\bigr)
   = (1 + 4 + 1 + 4 + 1)\nu_0^2 + (1 + 1 + 1)(-4 \nu_0^2) + 1 \cdot \nu_0^2
   = (11 - 12 + 1)\nu_0^2 = 0.
   ~~~
2. **Search-free time-four steering:** *For $Y = u^r$ ($r \ge 1$), put $p := P_{\mathrm{sf}}(Y) \in \mathcal{O}_K$ and $S := \mathrm{N}_{K/\mathbb{Q}}(p) = p \bar{p} = P_{\mathrm{sf}}(Y) \bar{P}_{\mathrm{sf}}(Y^{-1}) \in \mathbb{Z}$, so $R(Y) = S^2$. Since $R_{-j} = \bar{R}_j$ and $[X^0] R = 0$, Theorem 1(2) applied to $R(Y)$ gives an integer $M_{\mathrm{in}} = \sum_{j = 1}^{20} \mathrm{Tr}_{K/\mathbb{Q}}((A^4 x) R_j Y^j) \in \mathbb{Z}$ with*
   ~~~math
   -12 \nu_0^2 A^4 x S^2 - (-12 \nu_0^2 M_{\mathrm{in}}) = -12 \nu_0^2 A^4 (x - \bar{x}) \sum_{j = 1}^{20} \bar{R}_j Y^{-j}.
   ~~~
   *Because $a > 0$ and $\bar{c} = \nu_0 / c > 0$, as $Y = u^r \to \infty$ we have $p / Y^5 \to a > 0$ and $\bar{p} = \bar{P}_{\mathrm{sf}}(Y^{-1}) \to \bar{c} > 0$, so $p > 0$ and $S = p \bar{p} \in \mathbb{Z}_{\ge 1}$ for all $r \ge r_0$. Choosing $r = \Theta_x(\log N)$ so $Y > 32 N \cdot 12 \nu_0^2 A^4 |x - \bar{x}| J^4$ (where $J > \max(3c + a, 3\bar{c} + |\bar{a}|)$) forces $\|-12 \nu_0^2 A^4 x S^2\| < \frac{1}{32 N}$ with **zero search**.*
3. **Outer substitution without exponent mismatch:** *Replacing $(a, c)$ inside $F_{\mathrm{out}}(Z) = (a p) Z + (\overline{a p}) Z^{-1} + (c p) Z^N + (\overline{c p}) Z^{-N}$ scales the common norm magnitude from $\nu_0$ to $\nu_1 = \nu_0 S$ (first power of $S$, whereas an external multiplier $q = S$ would produce $S^4$!). Hence $[Z^0] F_{\mathrm{out}}^i$ still vanishes for all $4 \nmid i < N$, while $[Z^0] F_{\mathrm{out}}^4 = -12 \nu_1^2 = -12 \nu_0^2 S^2$. Since $\max(|p|, |\bar{p}|) < J Y^5$, taking $k = 5 r N + \Theta_x(N) = \Theta_x(N \log N)$ cancels $Y^{5 N}$ identically in $(A H J Y^5)^N / u^k$ and yields $D_N(x; b_N) > \frac{3}{4} + \frac{1}{8 N}$ for all $N \ge 5$ in $O_x(N^2 \log N)$ bits and $O_x(N^4 \log^2 N)$ bit operations.*

---

## 4. C1 · Rational norm $-2$, Galois autocorrelation, and reconciliation with `C1-blind` star discrepancy

### 4.1 Arithmetic of $\mathbb{Q}(\sqrt{3})$ and global exclusion of rational norm $-1$

**Proposition 3 (`Paper proof`; rational norm-$-1$ impossibility `Kernel-verified` as `sqrt3_no_rational_norm_neg_one`).** *In $K = \mathbb{Q}(\sqrt{3})$:*

1. **Ring of integers and fundamental unit:** *$\mathcal{O}_K = \mathbb{Z}[\sqrt{3}]$ (since $a^2 - 3 b^2 \equiv 0 \pmod 4 \implies a^2 + b^2 \equiv 0 \pmod 4 \implies 2 \mid a, b$), and the fundamental positive unit is $u = 2 + \sqrt{3}$ ($\mathrm{N}(u) = 4 - 3 = +1$, $\mathcal{O}_K^\times = \{\pm u^n : n \in \mathbb{Z}\}$).*
2. **Global absence of rational norm $-1$ (including denominators):** *For all $p, q, r \in \mathbb{Z}$ with $r \ne 0$, $p^2 - 3 q^2 \ne -r^2$. Consequently no element of $\mathbb{Q}(\sqrt{3})$ has norm $-1$, and C0 cannot apply to $\mathbb{Q}(\sqrt{3})$.*
   *Proof.* If $p^2 + r^2 = 3 q^2$ with $r \ne 0$, reducing modulo $3$ (where squares are $0$ or $1$) forces $3 \mid p$ and $3 \mid r$. Writing $p = 3 p'$, $r = 3 r'$ gives $3(p'^2 + r'^2) = q^2$, so $3 \mid q$, $q = 3 q'$, and $p'^2 + r'^2 = 3 q'^2$ with $0 < |r'| < |r|$, impossible by infinite descent on $|r|$. $\square$
3. **Norm-$-2$ witness:** *The algebraic integer $t = 1 + \sqrt{3} \in \mathbb{Z}[\sqrt{3}]$ satisfies $\mathrm{N}_{K/\mathbb{Q}}(t) = 1 - 3 = -2$ and $h := -t / \bar{t} = t^2 / 2 = (4 + 2\sqrt{3})/2 = 2 + \sqrt{3} = u$ ($d = 1$).*

### 4.2 Two-term Galois autocorrelation and separate-balance constant terms

**Theorem 3 (`Kernel-verified` as `c1G_autocorrelation`, `c1G_autocorrelation_of_div`, `c1Poly_even_central`, `c1Poly_central_zero_of_not_dvd`, `c1Poly_central_four`).** *Let $K \subset \mathbb{R}$ contain $t \in K^\times$ with $\mathrm{N}_{K/\mathbb{Q}}(t) = t \bar{t} = -2$, put $h := -t / \bar{t} = t^2 / 2 > 0$, define $g(Y) := 1 + t Y + h Y^2 \in K[Y]$, and let $d \in \mathbb{Z}_{\ge 1}$ clear all coefficients so $d, d t, d h \in \mathcal{O}_K$.*

1. **Formal Galois autocorrelation identity:** *In $K[Y, Y^{-1}]$, where $\bar{g}(Y^{-1}) = 1 + \bar{t} Y^{-1} + \bar{h} Y^{-2}$,*
   ~~~math
   g(Y)\,\bar{g}(Y^{-1}) = h Y^2 + \bar{h} Y^{-2}, \qquad h \bar{h} = 1.
   ~~~
2. **Both symmetry operations are indispensable (`Paper proof` in general; `Kernel-verified` as the concrete $\sqrt{3}$ controls `conjugate_without_reverse_control` and `reverse_without_conjugate_control`):**
   - *Conjugating coefficients without reversing $Y$ fails:* $g(Y)\bar{g}(Y) = 1 + \mathrm{Tr}(t) Y + (\mathrm{Tr}(h) - 2) Y^2 - \mathrm{Tr}(t) Y^3 + Y^4$ has $[Y^0]\bigl(g(Y)\bar{g}(Y)\bigr) = 1 \ne 0$.
   - *Reversing $Y$ without conjugating coefficients fails:* $g(Y)g(Y^{-1})$ has $[Y^0]\bigl(g(Y)g(Y^{-1})\bigr) = 1 + t^2 + h^2 > 0$ for every nonzero such $g$ (equal to $12 + 6\sqrt{3}$ for $t = 1 + \sqrt{3}$). The Lean controls instantiate this second identity on $\sqrt{3}$.
3. **Outer polynomial and constant terms:** *For $m \in \mathbb{Z}_{\ge 1}$, define*
   ~~~math
   P(Z) := d\bigl(Z g(Z^m) + Z^{-1}\bar{g}(Z^{-m})\bigr)
   = d Z + (d t) Z^{m+1} + (d h) Z^{2m+1} + d Z^{-1} + (d \bar{t}) Z^{-(m+1)} + (d \bar{h}) Z^{-(2m+1)}.
   ~~~
   *Then $P \in \mathcal{O}_K[Z, Z^{-1}]$ satisfies $c_{-j} = \bar{c}_j$, top degree $2m + 1$ with positive leading coefficient $c_{2m+1} = d h = d t^2 / 2 > 0$, and fixed $\ell^1$ norm $\|P\|_1 = d(2 + |t| + |\bar{t}| + h + \bar{h})$ independent of $m$. For every $0 \le i < m$:*
   - *If $i$ is odd, $[Z^0] P(Z)^i = 0$.*
   - *If $i = 2s < m$,*
     ~~~math
     [Z^0] P(Z)^{2s}
     = d^{2s} \binom{2s}{s} [Y^0]\bigl(h Y^2 + \bar{h} Y^{-2}\bigr)^s,
     ~~~
     *which equals $0$ when $s$ is odd ($4 \nmid i$) and $+d^{2s} \binom{2s}{s}\binom{s}{s/2} > 0$ when $s$ is even ($4 \mid i$).*
   - *In particular, $[Z^0] P(Z)^i = 0$ for all $0 \le i < m$ with $4 \nmid i$, and $[Z^0] P(Z)^4 = +12 d^4$ for $m \ge 5$ (positive sign, opposite to C0's $-12 d^4$).*

**Proof.**
(1) Expanding $(1 + t Y + h Y^2)(1 + \bar{t} Y^{-1} + \bar{h} Y^{-2})$ term by term: the $Y^2$ and $Y^{-2}$ coefficients are $h$ and $\bar{h}$; the $Y^1$ coefficient is $t + h \bar{t} = t + (-t/\bar{t})\bar{t} = 0$ (and its conjugate at $Y^{-1}$ is $0$); since $h \bar{h} = (-t/\bar{t})(-\bar{t}/t) = 1$, the $Y^0$ coefficient is $1 + t \bar{t} + h \bar{h} = 1 - 2 + 1 = 0$.

(3) Write $P(Z) = \mathcal{P}(Z, Z^m)$ where $\mathcal{P}(X, Y) = d\bigl(X g(Y) + X^{-1}\bar{g}(Y^{-1})\bigr)$. In $\mathcal{P}(X, Y)^i = d^i \sum_{a = 0}^i \binom{i}{a} X^{2a - i} g(Y)^a \bar{g}(Y^{-1})^{i - a}$, every $X$-exponent $j = 2a - i$ satisfies $|j| \le i < m$. Under $X = Z, Y = Z^m$, $j + m \ell = 0$ forces $\ell = 0$ and $j = 0$ separately (`coeff_single_mul_substPow_zero`). Odd $i$ never satisfies $2a - i = 0$. For $i = 2s < m$, only $a = s$ survives, giving
~~~math
[Z^0] P(Z)^{2s} = d^{2s} \binom{2s}{s} [Y^0]\bigl(g(Y)^s \bar{g}(Y^{-1})^s\bigr)
= d^{2s} \binom{2s}{s} [Y^0]\bigl(h Y^2 + \bar{h} Y^{-2}\bigr)^s.
~~~
Expanding $(h Y^2 + \bar{h} Y^{-2})^s = \sum_{r = 0}^s \binom{s}{r} h^r \bar{h}^{s - r} Y^{2(2r - s)}$, $2(2r - s) = 0$ has no solution for odd $s$ and unique solution $r = s/2$ for even $s$, where $h^{s/2} \bar{h}^{s/2} = (h \bar{h})^{s/2} = 1$. At $s = 2$, $d^4 \binom{4}{2}\binom{2}{1} = +12 d^4$. $\square$

### 4.3 Critical challenge and reconciliation of `C1-blind.md` (one-sided star discrepancy $> 3/4 + 3/(16N)$)

In [C1-blind.md](../../../reviews/phase99/C1-blind.md), the blind author worked on $\mathbb{Q}(\sqrt{3})$ via $w = \sqrt{u} = (1 + \sqrt{3})/\sqrt{2}$ ($\pi^2 = 2 u$) and the coupled bivariate polynomial
~~~math
\tilde{h}(W_1, W_2) := (W_1 + W_1^{-1})(W_2 + W_2^{-1}) - \sqrt{2}(W_1 - W_1^{-1}),
\qquad
\tilde{f}_{m_N}(Z) := \tilde{h}(Z, Z^{m_N}),
~~~
evaluated at $Z = w^{r_N}$ with $r_N \ge 1$ odd and $m_N = 2\lfloor(N+1)/2\rfloor + 3 \in \{N+3, N+4\}$ odd, asserting **strict one-sided star discrepancy** $D_N^\star(x; b_N) > \frac{3}{4} + \frac{3}{16 N}$ for every irrational $x \in \mathbb{Q}(\sqrt{3})$ and every $N \ge 5$.

We challenged the binomial formulae, sign conditions, anti-aliasing margin $m_N \ge N + 3$, and direct orbit brackets of `C1-blind.md`, and we record the exact algebraic duality with Theorem 3. The checked results are those listed below; the size comparison $14 \le w^4$ is corrected by $T_2 = 14$ and the positive remainder:

1. **Verification of `C1-blind.md` Theorem 1(1)–(2) and anti-aliasing bound $m_N \ge N + 3$:**
   - Under $W_1 = Z, W_2 = Z^{m_N}$ ($m_N \ge N + 3$ odd), any monomial with nonzero $W_2$-degree $b \ne 0$ has $|a + m_N b| \ge m_N - i \ge 4$ for all $1 \le i < N$. Hence $c_{i, E} = [Z^E]\tilde{f}_{m_N}(Z)^i$ is completely free of $W_2$-aliasing across $E \in \{0, 1, 2, 3\}$. (This padding is genuinely needed for `C1-blind`'s slow-scale placement: at $N = 8, i = 7$, $m = 9 = N + 1$ leaks $c_{7, 2} = +931 \ne 0$ before $E_* = 3$, whereas $m = 11 = N + 3$ isolates $c_{7, 3} = -336\sqrt{2}$.)
   - Direct sparse convolution in $\mathbb{Z}[\sqrt{2}][Z, Z^{-1}]$ through $i = 20$ ([verify.py](verify.py) Stage 2d) and our independent derivation confirm all four residue formulas for the lowest surviving positive exponent $E_*(i)$ and signed conjugate-error weight $(-1)^{E_*(i)} c_{i, E_*(i)}$:
     - $i = 4q + 1$: $E_* = 1$, $(-1)^1 c_{4q+1, 1} = +\sqrt{2}\binom{4q+1}{2q}\binom{2q}{q} > 0$;
     - $i = 4q + 2$: $E_* = 2$, $(-1)^2 c_{4q+2, 2} = +\binom{4q+2}{2q+1}\binom{2q+2}{q+1} > 0$;
     - $i = 4q + 3$: $E_* = 3$, $(-1)^3 c_{4q+3, 3} = +\sqrt{2}\binom{4q+4}{2q+3}\binom{2q+2}{q+1} > 0$;
     - $i = 4q \ge 4$: $E_* = 2$, $(-1)^2 c_{4q, 2} = +\binom{4q}{2q+1}\binom{2q}{q} > 0$.
   - Flipping $-S_r$ to $+S_r$ replaces $Z \mapsto -Z$, reversing the odd-$E_*$ signs at $i \equiv 1, 3 \pmod 4$ while preserving the even-$E_*$ signs at $i \equiv 2, 0 \pmod 4$; at $N = 16$ ([verify.py](verify.py) Stage 5a), $+S_r$ keeps $D_{16}(\sqrt{3}; b) \in [0.811757, 0.811758]$ while collapsing $D_{16}^\star(\sqrt{3}; b)$ to $[0.499999, 0.500000] \le 1/2$.
2. **Exact bivariate scale duality and extension of one-sided star discrepancy to all rational norm-$-2$ fields:**
   On $\mathbb{Q}(\sqrt{3})$ ($t = \sqrt{2} w$, $h = w^2$), substituting $W_1 = w Z^m$ and $W_2 = w Z^{m+1}$ into Theorem 3's polynomial gives
   ~~~math
   Z g(Z^m) + Z^{-1}\bar{g}(Z^{-m}) = (W_1 + W_1^{-1})(W_2 + W_2^{-1}) + \sqrt{2}(W_2 - W_2^{-1}).
   ~~~
   Thus Theorem 3 and `C1-blind.md` evaluate the **same** coupled bivariate polynomial under dual scale assignments: `C1-blind.md` places the coupled odd mode on the **slow** scale $Z^1$ (halving the top unit exponent on $\mathbb{Q}(\sqrt{3})$, e.g. $9{,}753$ bits vs. $21{,}867$ bits at $N = 32$, but requiring integral ramified $\pi^2 = 2u$ and $m_N \ge N + 3$), whereas Theorem 3 places the coupled mode on the **fast** scale $Z^{m+1}$ and works for **every** rational norm-$-2$ field element $t \in K^\times$ with denominator $d \ge 1$!

**Proposition 4 (`Paper proof` · Uniform positive leading error weights in C1 across all rational norm-$-2$ fields).** *Let $P(Z) = d\bigl(Z g(Z^m) + Z^{-1}\bar{g}(Z^{-m})\bigr)$ be as in Theorem 3 with $m = N \ge 2$. For every $1 \le i < N$, write $P(Z)^i = \sum_j d_j Z^j$:*

1. *If $i = 2b + 1 < N$ is odd, then $d_{-1} = d^i \binom{i}{b + 1}\binom{b}{\lfloor b/2 \rfloor} \in \mathbb{Z}_{\ge 1}$ is strictly positive.*
2. *If $i = 2b + 2 < N$ is even, then $d_{-1} = 0$, while $d_{-2}$ is strictly positive for both parities of $b$: for $b = 2q$ ($i \equiv 2 \pmod 4$) and $b = 2q + 1$ ($i \equiv 0 \pmod 4$) respectively,*
   ~~~math
   d_{-2} = d^i \binom{i}{b + 2}\binom{2q + 1}{q} \ge 1,
   \qquad
   d_{-2} = 4 d^i \binom{i}{b + 2}\binom{2q + 1}{q} \ge 4.
   ~~~
3. *Consequently, the leading-sign comparison $z = u^k > \|P\|_1^N$ yields $\mathrm{sgn}(\delta_i) = \mathrm{sgn}(x - \bar{x})$ for every $1 \le i < N$. After selecting the steering denominator $q \ge 1$, fix $H \ge \max\bigl(1, \|P\|_1\bigr)$ and $B > \max\bigl(1, |x - \bar{x}|\bigr)$, and require the size guard*
   ~~~math
   z > \max\Bigl(\frac{H + 2}{c_L},\ H^N,\ 32 N B (A q H)^N\Bigr),
   ~~~
   *where $c_L = d h > 0$ is the leading coefficient of $P$. Theorem 1 then gives $|\delta_i| < \frac{1}{32 N}$ for every $1 \le i < N$. The sign comparison alone is insufficient: on $\sqrt{3}$ with $N = 5$, $q = 47$ and $k = 10$ one has $z > 10^5$, yet the star bracket is $741599$–$741600$ ppm, below $\frac{3}{4} + \frac{3}{16 \cdot 5}$. The retained certificate uses $k = 33$ with $H = 22$ and $B = 12$. Steering $0 < \{12 s d^4 A^4 x q^4\} < \frac{1}{32 N}$ ($s = \mathrm{sgn}(x - \bar{x})$) for $N \ge 5$ aligns $\theta_4$ and $\delta_4$. For $x > \bar{x}$ the designated samples lie in $[0, \rho)$; for $x < \bar{x}$ they lie in $[1 - \rho, 1)$, and the star deficit is measured on $[0, 1 - \rho)$, with $\rho$ strictly between the largest designated distance and $\frac{1}{16 N}$. This certifies strict **one-sided star and extreme discrepancy***
   ~~~math
   D_N(x; b_N) \ge D_N^\star(x; b_N) > \frac{N - \lceil N/4 \rceil + 1}{N} - \frac{1}{16 N} \ge \frac{3}{4} + \frac{3}{16 N} > \frac{3}{4} + \frac{1}{8 N}
   ~~~
   *for every irrational $x \in K \setminus \mathbb{Q}$ in any real quadratic field $K$ admitting a rational element of norm $-2$. At $i = 0$ one has $d_{-1} = d_{-2} = 0$, so the signed-error claim is restricted to $1 \le i < N$.*

**Proof.** Since $d_{-e} = \bar{d}_e$, inspect $d_e = [Z^e] P(Z)^i$ for $e \in \{1, 2\}$ and $1 \le i \le N - 1$ ($m = N$). In $P(Z)^i = d^i \sum_{a = 0}^i \binom{i}{a} Z^{2a - i} g(Z^N)^a \bar{g}(Z^{-N})^{i - a}$, an exponent $j + N \ell = e$ ($j = 2a - i$, $|j| \le i \le N - 1$) cannot have $\ell \le -1$ ($j = e - N \ell \ge N + 1 > N - 1$) or $\ell \ge 2$ ($j = e - N \ell \le 2 - 2N < -(N - 1)$). If $\ell = 1$, $j = e - N$ with $|j| \le i \le N - 1$ forces either $(e = 1, i = N - 1, j = -(N - 1), a = 0)$ or $(e = 2, i = N - 2, j = -(N - 2), a = 0)$ (since $j \equiv i \pmod 2$ excludes $j = -(N-2)$ at $i = N-1$); in both $a = 0$ cases the $Y$-factor is $\bar{g}(Y^{-1})^i$, which contains only nonpositive powers of $Y$, so $[Y^1]\bar{g}(Y^{-1})^i = 0$! Hence **only $\ell = 0$ ($j = e$) contributes, even at $m = N$ without padding**.
- For odd $i = 2b + 1$: $j = 2$ is impossible by parity, and $j = 1$ ($a = b + 1$) extracts $[Y^0]\bigl(g(Y)(h Y^2 + \bar{h} Y^{-2})^b\bigr) = [Y^0]\bigl((1 + t Y + h Y^2)(h Y^2 + \bar{h} Y^{-2})^b\bigr)$, which picks $1 \cdot \binom{2q}{q}$ when $b = 2q$ and $h Y^2 \cdot \binom{2q+1}{q} h^q \bar{h}^{q+1} Y^{-2} = \binom{2q+1}{q}$ when $b = 2q + 1$.
- For even $i = 2b + 2$: $j = 1$ is impossible by parity ($d_{-1} = 0$), and $j = 2$ ($a = b + 2$) extracts $[Y^0]\bigl(g(Y)^2 (h Y^2 + \bar{h} Y^{-2})^b\bigr)$. Using $t^2 = 2 h$, $g(Y)^2 = 1 + 2 t Y + 4 h Y^2 + 2 t h Y^3 + h^2 Y^4$. When $b = 2q$, $1 \cdot \binom{2q}{q} + h^2 \cdot \binom{2q}{q-1} h^{q-1}\bar{h}^{q+1} = \binom{2q+1}{q}$; when $b = 2q + 1$, $4 h \cdot \binom{2q+1}{q} h^q \bar{h}^{q+1} = 4\binom{2q+1}{q}$.
Since $d_{-E_*(i)} \in \mathbb{Z}_{\ge 1}$ is already rational, $\bar{d}_{E_*(i)} = d_{-E_*(i)} \ge 1$, and $|\sum_{j > E_*(i)} d_{-j} z^{-j}| \le \|P\|_1^i z^{-(E_*(i)+1)} < z^{-E_*(i)}$ once $z > \|P\|_1^N$, forcing $\sum_{j > 0} d_{-j} z^{-j} > 0$ for every $1 \le i < N$. After $q$ is chosen, the size guard $z > \max\bigl((H + 2)/c_L,\ H^N,\ 32 N B (A q H)^N\bigr)$ with $H \ge \max(1, \|P\|_1)$ and $B > \max(1, |x - \bar{x}|)$ upgrades the same comparison, via Theorem 1(3), to $|\delta_i| < \frac{1}{32 N}$. The concrete values $H = 22$ and $B = 12$ retain $k = 33$ on $\sqrt{3}$, $N = 5$, $q = 47$, while $k = 10$ fails the guard. All $H_{\mathrm{st}} = N - \lceil N/4 \rceil + 1$ controlled samples then lie strictly inside $[0, \rho)$ for $s = +1$ and inside $[1 - \rho, 1)$ for $s = -1$, with $\rho$ strictly between the largest designated distance to the nearest integer and $\frac{1}{16 N}$. In the negative case the star deficit is measured on $[0, 1 - \rho)$. This gives $D_N^\star(x; b_N) > \frac{H_{\mathrm{st}}}{N} - \frac{1}{16 N} \ge \frac{3}{4} + \frac{3}{16 N}$ (tightest at $N \equiv 1 \pmod 4$, starting at $N = 5$ where $\frac{4}{5} - \frac{1}{80} = \frac{63}{80} = \frac{3}{4} + \frac{3}{80}$). $\square$

---

## 5. Common endpoint decisions, true-frequency costs, `GF-697 §4`, and fixed-base boundary

### 5.1 Four-residue margin verification (`N ≥ 2` unsteered and `N ≥ 5` steered)

Let $H_0 = N - \lceil N/4 \rceil = \lfloor 3N/4 \rfloor$ be the **growing hit count** of $i \in \{0, \dots, N - 1\}$ with $4 \nmid i$ ($0$ is excluded since $4 \mid 0$), and for $N \ge 5$ let $H_1 = H_0 + 1 = N - \lceil N/4 \rceil + 1$ include $i = 4$. These counts are distinct from the fixed coefficient bounds $\Lambda_0$ and $\Lambda_1$ used in the bit estimates of §5.2. Writing $N = 4a + \rho$ ($\rho \in \{0, 1, 2, 3\}$):

| $\rho = N \bmod 4$ | First $N \ge 5$ | Unsteered hit count $H_0$ ($N \ge 2$) | Circular unsteered $\frac{H_0}{N} - \frac{1}{16N}$ | Steered hit count $H_1$ ($N \ge 5$) | Circular steered $\frac{H_1}{N} - \frac{1}{8N}$ (`C0`, `C1`) | One-sided star $\frac{H_1}{N} - \frac{1}{16N}$ (`C1`) |
|---:|---:|---:|---:|---:|---:|---:|
| $0$ | $8$ | $3a$ | $\frac{3}{4} - \frac{1}{16N}$ | $3a + 1$ | $\frac{3}{4} + \frac{7}{8N}$ | $\frac{3}{4} + \frac{15}{16N}$ |
| $1$ | **$5$** | $3a$ | **$\frac{3}{4} - \frac{13}{16N}$** | $3a + 1$ | **$\frac{3}{4} + \frac{1}{8N}$** | **$\frac{3}{4} + \frac{3}{16N}$** |
| $2$ | $6$ | $3a + 1$ | $\frac{3}{4} - \frac{9}{16N}$ | $3a + 2$ | $\frac{3}{4} + \frac{3}{8N}$ | $\frac{3}{4} + \frac{7}{16N}$ |
| $3$ | $7$ | $3a + 2$ | $\frac{3}{4} - \frac{5}{16N}$ | $3a + 3$ | $\frac{3}{4} + \frac{5}{8N}$ | $\frac{3}{4} + \frac{11}{16N}$ |

In every case, because the finite set of designated observations satisfies strict inequality $\|b_N^i x\| < r$ ($r = \frac{1}{32N}$ unsteered, $r = \frac{1}{16N}$ steered), shrinking $r$ to $r' \in (\max_{i \in S} \|b_N^i x\|, r)$ makes the discrepancy inequality **strict** (`strict_circular_discrepancy` in Lean), which is essential at the tight residue $N \equiv 1 \pmod 4$ starting at $N = 5$.

### 5.2 Fixed vs. variable field data and exact bit costs through the true top frequency

All asymptotic bounds $O_x(\cdot)$ treat the field $K$, the target $x \in K \setminus \mathbb{Q}$, the integer $A \ge 1$ ($A x \in \mathcal{O}_K$), the norm-$+1$ unit $u > 1$ ($t_1 = \mathrm{Tr}(u) \ge 3$), and the norm witness $(\alpha, d)$ or $(t, h, d)$ as **fixed source constants**. No polynomial bound uniform in a variable discriminant $\Delta_K$ is claimed (fundamental regulators $\log u$ can grow exponentially in $\log \Delta_K$).

For each fixed $\gamma \in \mathcal{O}_K$, $W_n = \mathrm{Tr}_{K/\mathbb{Q}}(\gamma u^n) \in \mathbb{Z}$ obeys $W_{n+2} = t_1 W_{n+1} - W_n$ from $(W_0, W_1) = (\mathrm{Tr}(\gamma), \mathrm{Tr}(\gamma u))$. Take $k$ to be the **first adequate trace index**: the least integer such that $z = u^k$ meets the size threshold of Theorem 1, or of Proposition 4 after $q$ is chosen. Then $k \log_2 u = N \log_2(A q H) + O_x(\log N)$ for the corresponding fixed coefficient bound $H$. Write $\Lambda_0 \ge \max\bigl(1, \|P\|_1\bigr)$ for the C0 polynomial and $\Lambda_1 \ge \max\bigl(1, \|P\|_1\bigr)$ for the C1 polynomial. Both $\ell^1$ norms are independent of $m$, hence independent of $N$, so the unsteered leading factors $A \Lambda_0$ and $A \Lambda_1$ are constant in $N$. Iterating through the **true top unit exponent** $K_{\max}$ performs $K_{\max}$ fixed-multiplier integer steps on $O_x(K_{\max})$-bit integers, costing $O_x(K_{\max}^2)$ bit operations by linear iteration:

| Family & mode | Top frequency in $Z = u^k$ | True top recurrence index $K_{\max}$ | Output bit length $\ell(b_N)$ | Deterministic generation bit ops | Steering dependency |
|---|---|---|---|---|---|
| **C0 unsteered** ($q = 1, N \ge 2$) | $m = N$ | $k N = O_x(N^2)$ | $N^2 \log_2(A \Lambda_0) + O_x(N \log N) = O_x(N^2)$ | $O_x(N^4)$ | None (`Kernel-verified` bound) |
| **C0 + Lemma D1** ($N \ge 5$) | $m = N$ | $k N = O_x(N^2 \log N)$ | $\le 24 N^2 \log_2 N + O_x(N^2) = O_x(N^2 \log N)$ | $O_x(N^{24} \log^2 N)$ | Lemma D1 on $\beta = -12 d^4 A^4 x$ |
| **C0 search-free** (`C0-blind` §4, $N \ge 5$) | $m = N$ (inner $5 r$) | $k N = O_x(N^2 \log N)$ | $O_x(N^2 \log N)$ | **$O_x(N^4 \log^2 N)$** (`0` search) | None (pure trace algebra) |
| **C1 unsteered** ($q = 1, N \ge 2$) | **$2 m + 1 = 2 N + 1$** | $(2 N + 1) k = O_x(N^2)$ | $2 N^2 \log_2(A \Lambda_1) + O_x(N \log N) = O_x(N^2)$ | $O_x(N^4)$ | None (`Kernel-verified` bound) |
| **C1 + Lemma D1** ($N \ge 5$) | **$2 m + 1 = 2 N + 1$** | $(2 N + 1) k = O_x(N^2 \log N)$ | $\le 48 N^2 \log_2 N + O_x(N^2) = O_x(N^2 \log N)$ | $O_x(N^{24} \log^2 N)$ | Lemma D1 on $\beta = +12 s d^4 A^4 x$ |
| **`C1-blind` slow-scale $\sqrt{3}$** ($N \ge 5$) | $\frac{m_N + 1}{2}$ in $u = w^2$ | $\frac{r_N(m_N + 1)}{2} = O_x(N^2 \log N)$ | $\le 24 N^2 \log_2 N + O_x(N^2) = O_x(N^2 \log N)$ | $O_x(N^{24} \log^2 N)$ | Lemma D1 on $\beta = +12 s A^4 x$ |

*(Note on Lemma D1's parameter $\beta$:* Because $A x \in \mathcal{O}_K$ and $d, A \in \mathbb{Z}_{\ge 1}$, $\beta = \mp 12 d^4 A^4 x = (\mp 12 d^4 A^3)(A x) \in \mathcal{O}_K \setminus \mathbb{Z}$ is automatically an **algebraic integer**—monic quadratic irrational with $a_2 = 1$—and is completely independent of $N$.)

### 5.3 Compilation to a single binary polynomial-time permutation (`GF-697 §4`)

Feed the singleton list generator $G(1) = \dots = G(4) = []$, $G(N) = [b_N]$ ($N \ge 5$) into [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists). Let us check every hypothesis of `GF-697 §4`:
1. $G(N)$ is deterministic, stateless, uses zero digit-oracle queries to $x$, runs in polynomial time in $N$, and outputs canonical binary bases of polynomial bit length $\ell(b_N) = O_x(N^2 \log N)$ (`GF-697 §4` requires neither $b_N \le 2^N$ nor distinctness across $N$).
2. Request $u = N - 4 \ge 1$ ($N \ge 5$) receives the strictly increasing even slot $s_u = 2(N - 4) 2^{\lceil \sqrt{N} \rceil} \ge 16 u \ge 4 u$. Since $N > \ell(V)^2 \implies \lceil \sqrt{N} \rceil \ge \ell(V) + 1 \implies s_u > 4 V > V$, evaluating $\pi(j)$ (cutoff $V = 4 j$) or $\pi^{-1}(b)$ (cutoff $V = 2(b - 1)$) invokes $G(N)$ only for $5 \le N \le \ell(V)^2$.

Therefore `GF-697 §4` yields a single stateless binary polynomial-time bijection $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ with binary polynomial-time inverse $\pi^{-1}(b) \le 2(b - 1)$ (ordinary outputs $\pi(j) \le 2 j$, promoted outputs $O_x(\ell(j)^4 \log \ell(j))$ bits) such that:
- **For C0 ($K$ with rational norm $-1$, e.g. $\sqrt{34}$):** Defeats the exact threshold $\varepsilon = 3/4$ for instantaneous and persistent **extreme** discrepancy (`E`, `PE`):
  ~~~math
  1 \le J_{\mathrm{PE}, \pi}(x; N, 3/4) \le J_{\mathrm{E}, \pi}(x; N, 3/4) \le 2(N - 4) 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 5),
  \qquad
  \lim_{N \to \infty} \frac{\ln J_{\mathrm{E}, \pi}(x; N, 3/4)}{N} = 0 < I(3/4).
  ~~~
- **For C1 with one-sided steering ($K$ with rational norm $-2$, e.g. $\sqrt{3}$):** Defeats the exact threshold $\varepsilon = 3/4$ across **all four** discrepancy scans (`S`, `E`, `PS`, `PE`) simultaneously:
  ~~~math
  1 \le J_{\mathrm{PE}, \pi}(x; N, 3/4) \le J_{\mathrm{E}, \pi}(x; N, 3/4) \le J_{\mathrm{S}, \pi}(x; N, 3/4) \le 2(N - 4) 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 5).
  ~~~

### 5.4 Fixed-base neutrality and comparison with Phase 88 (`SharedFibre.md`)

As established in [Phase 88 SharedFibre.md](../../phase88/Radices/SharedFibre.md) and [Phase 98 MixedTraces](../../phase98/MixedTraces/README.md#fixed-base-bridge), exhibiting a horizon-dependent sequence $b_N$ ($\ell(b_N) = O_x(N^2 \log N)$) bounds the least failing base from **above** ($F(N, 3/4) \le b_N$). At any fixed base $b_0 \ge 2$, the changing-base error estimate of Theorem 1 no longer applies, and the argument supplies no transfer of the designated-arc conclusion to $\{b_0^i x\}_{i \to \infty}$. This is a loss of the estimate and a lack of fixed-base transfer; it is not a claim that the actual fixed-base remainder exceeds $1/2$. Zero benchmark changes follow.

---

## 6. Lean 4 formalization (`NormalityChecker/Phase99OppositeNorms.lean`)

[Phase99OppositeNorms.lean](../../../NormalityChecker/Phase99OppositeNorms.lean) (namespace `NormalityChecker.Phase99OppositeNorms`, importing `Phase98QuadraticTrace` and `Phase99StrictHalf`) kernel-verifies:

- **General `ConjugateLaurent` engine (`QuadPair = ℝ × ℝ`):** `InOrder`, `IntegralCoeffs`, `conjRev`, `substPow`, `ConjReflected`, `l1First_pow_le`, `evalFirst_ge_two`, `abs_conjugate_error_le`, `QuadraticOrderData.eval_int`, `QuadraticOrderData.conjugate_trace_expansion`, `coeff_single_mul_substPow_zero`, and `strict_circular_discrepancy`.
- **C0 (Norm $-1$ with denominators & `√34`):** `c0Poly_even_central` (`[Z^0] P^{2s} = d^{2s} C(2s, s) [v^s] (1 - v^2)^s`), `c0Poly_central_zero_of_not_dvd`, `c0Poly_central_four` (`-12 d^4`), `searchFree_quartic_central_zero` (`C0-blind` `[X^0] R(X) = 0`), `OppositeNormData.unsteered_discrepancy`, `OppositeNormData.conditional_steered_discrepancy`, `sqrt34UnitData` (`u = 35 + 6√34`), `sqrt34OppNormFive` (`α = 3 + √34, d = 5`), `sqrt34OppNormThree` (`α = 5 + √34, d = 3`), `sqrt34_unsteered_discrepancy`, `sqrt34_conditional_steered_five`, `sqrt34_conditional_steered_three`, and `sqrt34_no_norm_neg_one_unit` (`∀ a b : ℤ, a^2 - 34 * b^2 ≠ -1`).
- **C1 (Norm $-2$ autocorrelation & `√3`):** `c1G_autocorrelation`, `c1G_autocorrelation_of_div`, `c1Poly_even_central` (`[Z^0] P^{2s} = d^{2s} C(2s, s) [Y^0] (h Y^2 + \bar{h} Y^{-2})^s`), `c1Poly_central_zero_of_not_dvd`, `c1Poly_central_four` (`+12 d^4`), `NormNegTwoData.unsteered_discrepancy`, `NormNegTwoData.conditional_steered_discrepancy`, `sqrt3UnitData` (`u = 2 + √3`), `sqrt3NormNegTwo` (`t = 1 + √3, h = 2 + √3, d = 1`), `sqrt3_unsteered_discrepancy`, `sqrt3_conditional_steered`, and `sqrt3_no_rational_norm_neg_one` (`∀ p q r : ℤ, r ≠ 0 → p^2 - 3 * q^2 ≠ -r^2`).
- **Negative controls:** `conjugate_without_reverse_control` (`[Y^0] (g(Y)\bar{g}(Y)) = 1 \ne 0`), `reverse_without_conjugate_control` (`[Y^0] (g(Y)g(Y^{-1})) = 12 + 6\sqrt{3} \ne 0`), and `unmatched_norms_control` (`[Z^0] P^2 = -18 \ne 0` for $\alpha = 3 + \sqrt{34}, d = 4$).

---

## 7. Independent zero-float finite certificate (`verify.py` & `expected.txt`)

Run both commands from the repository root and compare stdout byte-for-byte against [expected.txt](expected.txt) (both exit `0` with empty `stderr`). The verifier writes UTF-8 stdout through `sys.stdout.buffer` with LF line endings, so the byte contract is identical on Windows and Linux under both ordinary and optimized mode:

~~~sh
python -I -B notes/phase99/OppositeNorms/verify.py
python -I -B -O notes/phase99/OppositeNorms/verify.py
~~~

[verify.py](verify.py) enforces zero floating-point literals or calls via AST self-inspection, computes bases via companion-matrix Lucas trace recurrences cross-checked against $\mathbb{Z}[\sqrt{D}]$, and measures actual $N$-point orbits $\{b^i x\}_{0 \le i < N}$ directly by dyadic `isqrt` open-interval propagation at precision $P = (N + 1)\ell(b) + 96$ bits (without using trace error formulas):

1. **All 30 recomputed original examples ($N \in \{5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 21, 24, 25, 32\}$):**
   - **15 examples on $\sqrt{34}$ ($\alpha = 3 + \sqrt{34}, d = 5$):** $q = 68$ for $5 \le N \le 24$, $q = 847$ at $N = 25$, $q = 967$ at $N = 32$; base sizes `346` to `15,311` bits; every row certifies $D_N(\sqrt{34}; b_N) > \frac{3}{4} + \frac{1}{8N}$ (e.g. `829,685..829,686` ppm at $N = 5$, `803,144..803,145` ppm at $N = 32$), while two-sided sign splitting keeps $D_N^\star < 3/4$ throughout (and $D_8^\star \in [0.498734, 0.498735] < 1/2$).
   - **15 examples on $\sqrt{3}$ ($t = 1 + \sqrt{3}, h = 2 + \sqrt{3}, d = 1$):** $q = 47$ across all $5 \le N \le 32$; base sizes `698` to `21,867` bits; consistent with Proposition 4, **every** row certifies **both** $D_N(\sqrt{3}; b_N)$ **and** one-sided star discrepancy $D_N^\star(\sqrt{3}; b_N) > \frac{3}{4} + \frac{3}{16N}$ (`799,257..799,258` ppm at $N = 5$, `759,257..759,258` ppm at $N = 25$, `780,507..780,508` ppm at $N = 32$). All $30$ exact integer floor sequences hash to SHA-256 `bf5c49243591b567541a5bd342c15d96266fdc2bbe57060b632adca5c7e0ef00`.
2. **Blind-pass reconciliations and denominator-$-2$ witness:** Replays `C0-blind`'s $d = 3$ ($q = 91$) orbits (`N = 5..9, 17`), `C0-blind`'s search-free orbits (`N = 5..9`, $r = 39$, $\ell(S) = 1201$, base lengths `32,734` to `102,917` bits, all certifying $D_N > \frac{3}{4} + \frac{1}{8N}$), non-monic $-\sqrt{34}/2$ ($A = 2$), `C1-blind`'s $-S_r$ star orbits on the checked horizons $N \in \{5, 6, 7, 8, 9, 12, 16, 24, 32\}$ (`434` to `9,753` bits) vs. $+S_r$ at $N = 16$, negative non-monic $-\sqrt{3}/2$ and $(1 - \sqrt{3})/2$, rational norm-$-2$ denominator-$25$ orbits on $\sqrt{219}$ ($N = 4, 5$), and `GF-697 §4` round-trip bijectivity across $256$ trials. The four slot requests $N = 5, 6, 7, 8$ use the synthetic targets $t_N = 2^{20+N} - 1$, which are artificial large integers rather than emitted discrepancy bases.
3. **Seven fail-closed negative controls:** Rejects wrong time-4 sign (same magnitude $|12|$ on $\sqrt{3}$, opposite steering side, $q = 75$ on the terminal arc, while $q = 47$ passes the one-sided initial-arc test), wrong time-4 scale (omitting $d^4 = 625$ on $\sqrt{34}$), unmatched norms ($\alpha = 3 + \sqrt{34}$ with $d = 4$), wrong even parity (`s_odd_sqrt3(2)` raises `r_must_be_odd`, while the odd neighbors $1$ and $3$ return $2$ and $10$), inadequate frequency ($m = 6 < N = 8$ aliasing at $i = 7$, with resonant coefficient $21(\alpha^6 + \bar{\alpha}^6) = 33901518$ for $\alpha = 5 + \sqrt{34}$), conjugating $g$ without reversing $Y$, and reversing $Y$ without conjugating $g$.
