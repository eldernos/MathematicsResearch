# All-gaps obstruction for four minimum-valuation terms in Q(sqrt(7)) trace autocorrelations

**Phase 101 Track C · Paper proof and exact zero-float finite elimination.**

Let $K = \mathbb{Q}(\sqrt{7})$ with nontrivial Galois conjugation $\overline{a + b\sqrt{7}} = a - b\sqrt{7}$ and field norm $\nu(x) = x\bar{x} = a^2 - 7b^2$. For a nonzero Laurent polynomial $g(Y) \in K[Y, Y^{-1}]$, set

~~~math
A(Y) = g(Y)\bar{g}(Y^{-1}), \qquad P(X, Y) = X g(Y) + X^{-1}\bar{g}(Y^{-1}).
~~~

The constant terms of odd powers of $P$ vanish by $X$-parity, while $[X^0 Y^0] P^{2s} = \binom{2s}{s} [Y^0] A^s$. Vanishing of $[Y^0] A^n$ at every odd $n \ge 1$ is the formal mechanism behind the unsteered three-quarter trace ceiling of [GF-715](../../phase98/MixedTraces/README.md) and [Phase 99 Track C/D](../../phase99/TraceClassification/README.md). Phase 99 (`GF-721`, `BA-383`) ruled out one-term, two-term, and equally spaced three-term autocorrelations over $\mathbb{Q}(\sqrt{7})$ via modulo-$7$ descent on rational norms $-1$ and $-2$, explicitly leaving unequal $1:2$-gap three-term supports and nonreciprocal four-term (or larger) supports open.

**Main outcome (frozen budget: at most four minimum-$\sqrt{7}$-valuation terms, arbitrary positive gaps, odd orders $1, 3, 5, 9, 11, 13$).** No $\mathbb{Q}(\sqrt{7})$ construction exists in this class. Instead we prove an unconditional, all-gaps, all-heights obstruction:

> **Main Theorem (`Paper proof` + exhaustive exact finite elimination `Finite certificate`).** *Let $\pi = \sqrt{7}$ and let $v_\pi : K^\times \to \mathbb{Z}$ be the normalized discrete valuation at the unique prime ideal $\mathfrak{p} = (\sqrt{7})$ of $\mathbb{Z}[\sqrt{7}]$ ($v_\pi(\sqrt{7}) = 1$, $v_\pi(7) = 2$). For every nonzero Laurent polynomial $g(Y) \in \mathbb{Q}(\sqrt{7})[Y, Y^{-1}]$ whose minimum-$v_\pi$ terms number at most $4$ — with arbitrary integer exponents and arbitrarily many additional terms of strictly higher $v_\pi$-valuation — at least one odd autocorrelation moment $[Y^0] A(Y)^n$ is nonzero:*
> - *at most $2$ minimum-valuation terms: $[Y^0] A(Y) \ne 0$ (order $1$);*
> - *$3$ minimum-valuation terms (arbitrary gaps, closing the Phase 99 $1:2$-gap open case over $\mathbb{Q}(\sqrt{7})$): $[Y^0] A(Y)^n \ne 0$ for some $n \in \{1, 3, 5\}$;*
> - *$4$ minimum-valuation terms (arbitrary gaps): $[Y^0] A(Y)^n \ne 0$ for some $n \in \{1, 3, 5, 9, 11, 13\}$.*

In addition, we prove the odd-support preliminary exclusion over every real quadratic field $K$ lacking norm $-1$ (Proposition 1), exhibit the exact counterexamples showing why odd support is sufficient but unnecessary for odd-moment vanishing and why naive $2$-compression of $A(Y)$ fails over $\mathbb{Q}(\sqrt{3})$, and prove a $d = 2$ sublattice criterion (Proposition 2) excluding arbitrary-support $g \in \mathbb{Q}(\sqrt{7})[Y, Y^{-1}]$ whenever $A(Y)$ is supported on $d(2\mathbb{Z} + 1)$ with $d \not\equiv 0 \pmod 4$.

### Evidence labels and scope boundaries

| Layer / Claim | Evidence label | Scope / Boundary |
|---|---|---|
| Modulo-$7$ / modulo-$8$ local descents, symmetry normalizations, Proposition 1 (odd-support exclusion), Proposition 2 ($d = 2$ sublattice exclusion), Lemma 3 ($\sqrt{7}$-valuation reduction to $M_n(h)$ over $\mathbb{F}_7$ and Frobenius $M_{7k} = M_k$), coefficient orbit decomposition, and rank-0/1/2 hyperplane completeness reduction | `Paper proof` | Universal over all nonzero $g \in K[Y, Y^{-1}]$ meeting the stated hypothesis; arbitrary integer gaps, arbitrary coefficient heights in $\mathbb{Q}(\sqrt{7})$, and arbitrary extra terms of strictly higher $v_\pi$-valuation. |
| Exhaustive finite case checks over $\mathbb{F}_7$ (192 valid 4-term tuples $\to$ 16 free orbits, $|\mathcal{R}_3| = 20$, $|\mathcal{R}_5| = 95$, rank-0/1 elimination with 95/95 concrete witnesses, 663 primitive positive rank-2 rays, $10{,}608$ independent direct cross-checks, survivor cascade $66 \to 30 \to 8 \to 0$ across orders $3\&5, 9, 11, 13$), exact $K$-arithmetic controls, and 12 fail-closed corruption tests | `Finite certificate` | Replayed by [verify.py](verify.py) matching [expected.txt](expected.txt) byte-for-byte under both `python3 -I -B` and `python3 -I -B -O` with empty stderr. Zero floating-point arithmetic. |
| Five or more minimum-$\sqrt{7}$-valuation terms, lags supported on $4(2\mathbb{Z} + 1)$, general non-autocorrelation trace polynomials, and fixed-base digit bounds | `Open` | Strictly outside the frozen budget; no larger scan was executed. |

- **No fixed-base transfer, no $3/4 + \eta$ claim, and zero benchmark changes:** These obstructions concern formal autocorrelation vanishing over $\mathbb{Q}(\sqrt{7})$. They imply zero fixed-base normality or nonnormality conclusions and change zero statuses in `BC-01`…`BC-50`, `BF`, `EOP`, or `OB`. Cross-model review and automated verification are not independent human peer review.

---

## 1. Normalization and local descents

Let $K = \mathbb{Q}(\sqrt{D})$ ($D > 1$ squarefree), $g(Y) = \sum_{r \in S} c_r Y^r \in K[Y, Y^{-1}] \setminus \{0\}$, and $A(Y) = g(Y)\bar{g}(Y^{-1})$. Since $\bar{A}(Y^{-1}) = A(Y)$, every moment $[Y^0] A^n$ lies in $\mathbb{Q}$.

| Operation on $g(Y)$ | Effect on $A(Y)$ | Effect on $[Y^0] A(Y)^n$ |
|---|---|---|
| Translation $g(Y) \mapsto Y^m g(Y)$ ($m \in \mathbb{Z}$) | Unchanged | Unchanged |
| Dilation / reversal $g(Y) \mapsto g(Y^d)$ ($d \in \mathbb{Z} \setminus \{0\}$) | $A(Y^d)$ ($d = -1$: $A(Y^{-1}) = \bar{A}(Y)$) | Unchanged for every $n \ge 0$ |
| Nonzero field scaling $g(Y) \mapsto \lambda g(Y)$ ($\lambda \in K^\times$) | $\nu(\lambda) A(Y)$ ($\nu(\lambda) \in \mathbb{Q}^\times$) | Multiplied by $\nu(\lambda)^n \ne 0$ (zero set preserved) |
| Field conjugation $g(Y) \mapsto \bar{g}(Y)$ | $\bar{A}(Y) = A(Y^{-1})$ | Unchanged for every $n \ge 0$ |
| Sign twist $g(Y) \mapsto g(-Y)$ | $A(-Y)$ | Unchanged for every $n \ge 0$ |

Translation moves $\min S$ to $0$; dividing by $\gcd(S - \min S)$ sets the common step to $1$; reversal ($d = -1$) followed by translation reverses both the coefficient tuple $(c_0, \dots, c_{k-1})$ and the positive gap tuple $(u_1, \dots, u_{k-1})$.

**Recheck of local descents for $K = \mathbb{Q}(\sqrt{7})$.**
1. *Norms $-1$ and $-2$ (modulo $7$):* A field element of norm $-m$ ($m \in \{1, 2\}$) gives a primitive integer triple solving $X^2 + m Z^2 = 7 Y^2$. Modulo $7$, the squares are $\{0, 1, 2, 4\}$, while $-1 \equiv 6$ and $-2 \equiv 5$ are nonsquares; hence $7 \mid X, Z$ and then $7 \mid Y$, contradicting primitivity. [verify.py](verify.py) confirms this modulo $7$ and exhaustively through height $16$.
2. *Negative sums of two rational squares (modulo $8$):* A field element of norm $-(u^2 + v^2)$ ($u, v \in \mathbb{Q}$ not both zero) yields a primitive integer quadruple solving $X^2 + U^2 + V^2 = 7 Y^2$. Squares modulo $8$ lie in $\{0, 1, 4\}$. If $Y$ is odd, then $7 Y^2 \equiv 7 \pmod 8$, which is not a sum of three elements of $\{0, 1, 4\}$. If $Y$ is even, then $X^2 + U^2 + V^2 \equiv 0 \pmod 4$, forcing $X, U, V$ all even and contradicting primitivity. Thus $\mathbb{Q}(\sqrt{7})$ represents no negative sum of two rational squares as a field norm (rechecked modulo $8$ and through height $12$).

---

## 2. Odd-support exclusion and sublattice compression boundaries

**Proposition 1 (`Paper proof` · Odd-support exclusion).** *Let $K$ be a real quadratic field and $g \in K[Y, Y^{-1}] \setminus \{0\}$. If $A(Y) = g(Y)\bar{g}(Y^{-1})$ has only odd exponents (equivalently $A(-Y) = -A(Y)$), then $K$ contains an element of norm $-1$.*

**Proof.** Multiply $g$ by a power of $Y$ (leaving $A$ unchanged) so $g \in K[Y]$ with $g(0) \ne 0$.
- *Case 1: $g(1) \ne 0$.* Evaluating $A(-Y) = -A(Y)$ at $Y = 1$ gives $g(-1)\bar{g}(-1) = -g(1)\bar{g}(1)$, so $\nu(g(-1)/g(1)) = -1$.
- *Case 2: $g(1) = 0$ or $g(-1) = 0$.* Let $m_+ = \mathrm{ord}_{Y=1}(g)$ and $m_- = \mathrm{ord}_{Y=-1}(g)$. Since $Y \mapsto Y^{-1}$ fixes $\pm 1$ and Galois conjugation fixes $\pm 1$, writing $g(Y) = (Y - 1)^{m_+} q(Y)$ with $q(1) \ne 0$ gives $\bar{g}(Y^{-1}) = (-Y^{-1})^{m_+}(Y - 1)^{m_+} \bar{q}(Y^{-1})$ with $\bar{q}(1) \ne 0$, so $\mathrm{ord}_{Y=1}(\bar{g}(Y^{-1})) = m_+$ and $\mathrm{ord}_{Y=1}(A) = 2 m_+$. Likewise $\mathrm{ord}_{Y=-1}(A) = 2 m_-$. Because $A(-Y) = -A(Y)$, we have $2 m_- = \mathrm{ord}_{Y=1}(A(-Y)) = \mathrm{ord}_{Y=1}(-A(Y)) = 2 m_+$, so $m_+ = m_- =: m \ge 1$. Hence $(Y^2 - 1)^m \mid g(Y)$ in $K[Y]$. Write $g(Y) = (Y^2 - 1)^m g_1(Y)$ with $g_1(1) \ne 0$ and $g_1(-1) \ne 0$. The autocorrelation of the removed factor is

~~~math
B_m(Y) = (Y^2 - 1)^m (Y^{-2} - 1)^m = (2 - Y^2 - Y^{-2})^m,
~~~

which is nonzero and **even** ($B_m(-Y) = B_m(Y)$). With $A_1(Y) = g_1(Y)\bar{g}_1(Y^{-1})$ we have $B_m(Y) A_1(-Y) = B_m(-Y) A_1(-Y) = A(-Y) = -A(Y) = -B_m(Y) A_1(Y)$. Canceling $B_m(Y) \ne 0$ in the integral domain $K[Y, Y^{-1}]$ yields $A_1(-Y) = -A_1(Y)$ with $g_1(1) \ne 0$, reducing to Case 1 and giving $\nu(g_1(-1)/g_1(1)) = -1$. $\square$

### Necessary logical boundaries and counterexamples

1. **Odd support does NOT equal vanishing of all odd moments:** Over $K = \mathbb{Q}(\sqrt{2})$, the Phase 99 cubic control $g(Y) = 1 + Y + (-4 + 3\sqrt{2}) Y^2$ has $A(Y) = (-3 + 3\sqrt{2}) Y + (-4 + 3\sqrt{2}) Y^2 + (-3 - 3\sqrt{2}) Y^{-1} + (-4 - 3\sqrt{2}) Y^{-2}$, whose support $\{-2, -1, 1, 2\}$ contains even lags, yet $[Y^0] A(Y)^{2s+1} = 0$ for every $s \ge 0$. Indeed, with $a=-3+3\sqrt2$, $b=-4+3\sqrt2$, the ratio $a^2/b$ has trace zero. In an odd-length zero sum of steps from $\{\pm1,\pm2\}$ the imbalance of the two-steps is odd. Pair each multinomial term with its reversal. Removing matched opposite steps leaves an odd power of $a^2\bar b$ or its conjugate, whose traces vanish. The direct check runs through order 13. Substituting odd support for odd-moment vanishing is therefore invalid.
2. **Do not apply Proposition 1 to a compressed $A(Y)$ without factoring $g(Y)$:** If $g(Y) = Y^a \tilde{g}(Y^d)$ lies in a single coset of $d\mathbb{Z}$, then $A(Y) = \tilde{A}(Y^d)$ genuinely factors through the autocorrelation $\tilde{A}(W) = \tilde{g}(W)\overline{\tilde{g}}(W^{-1})$, so odd support of $\tilde{A}$ forces norm $-1$. By contrast, when **only** $A(Y)$ is supported on $d\mathbb{Z}$ ($d$ even), $g$ need not factor through $Y^d$, and Proposition 1 fails on the compressed polynomial! Explicit counterexample: over $K = \mathbb{Q}(\sqrt{3})$ (which has **no** rational norm $-1$, proved modulo $3$), $g(Y) = 1 + (1 + \sqrt{3}) Y + (2 + \sqrt{3}) Y^2$ has $A(Y) = (2 + \sqrt{3}) Y^2 + (2 - \sqrt{3}) Y^{-2} = \tilde{A}(Y^2)$ with $\tilde{A}(W)$ odd-supported.
3. **Exact $d = 2$ sublattice criterion (lags $\equiv 2 \pmod 4$):**

**Proposition 2 (`Paper proof` · $d = 2$ sublattice exclusion).** *Let $K$ be a real quadratic field and $g \in K[Y, Y^{-1}] \setminus \{0\}$. If $A(Y)$ is supported on $2(2\mathbb{Z} + 1)$ (equivalently $A(i Y) = -A(Y)$), then $K$ contains an element whose norm is a negative sum of two rational squares $-(u^2 + v^2)$ ($u, v \in \mathbb{Q}$ not both zero). In particular, over $K = \mathbb{Q}(\sqrt{7})$, no nonzero $g$ of arbitrary support size can have $A(Y)$ supported on $d(2\mathbb{Z} + 1)$ for any $d \not\equiv 0 \pmod 4$.*

**Proof.** Normalize $g \in K[Y]$ with $g(0) \ne 0$. Because $K \subset \mathbb{R}$, writing $g(Y) = e(Y^2) + Y o(Y^2)$ ($e, o \in K[W]$) shows $g(i) = 0 \iff e(-1) = o(-1) = 0 \iff g(-i) = 0$, and more generally $\mathrm{ord}_{Y=i}(g) = \mathrm{ord}_{Y=-i}(g)$. Since Galois conjugation fixes $i$ and $Y \mapsto Y^{-1}$ swaps $i \leftrightarrow -i$, $\mathrm{ord}_{Y=i}(\bar{g}(Y^{-1})) = \mathrm{ord}_{Y=-i}(\bar{g}) = \mathrm{ord}_{Y=-i}(g) = \mathrm{ord}_{Y=i}(g)$, giving $\mathrm{ord}_{Y=\pm i}(A) = 2\mathrm{ord}_{Y=\pm i}(g)$ alongside $\mathrm{ord}_{Y=\pm 1}(A) = 2\mathrm{ord}_{Y=\pm 1}(g)$. The identity $A(i Y) = -A(Y)$ equates all four vanishing orders of $A$, hence forces a common multiplicity $m = \mathrm{ord}_{\pm 1}(g) = \mathrm{ord}_{\pm i}(g)$. Factoring $g(Y) = (Y^4 - 1)^m g_1(Y)$ removes the nonzero $i$-invariant autocorrelation $(2 - Y^4 - Y^{-4})^m$ from $A(Y)$, leaving $A_1(i Y) = -A_1(Y)$ with $g_1(1) \ne 0$. Writing $g_1(Y) = e_1(Y^2) + Y o_1(Y^2)$ gives

~~~math
A_1(i) = g_1(i)\bar{g}_1(-i)
= \nu(e_1(-1)) + \nu(o_1(-1)) + i\bigl(o_1(-1)\overline{e_1(-1)} - e_1(-1)\overline{o_1(-1)}\bigr).
~~~

Because $A_1(i) = -A_1(1) = -\nu(g_1(1)) \in \mathbb{Q}^\times$, the imaginary part vanishes, so $o_1(-1)\overline{e_1(-1)} \in \mathbb{Q}$. If either $e_1(-1)$ or $o_1(-1)$ is zero, then the other divided by $g_1(1)$ has norm $-1 = -(1^2 + 0^2)$. Otherwise $r := o_1(-1)/e_1(-1) \in \mathbb{Q}^\times$, giving $(1 + r^2)\nu(e_1(-1)) = -\nu(g_1(1))$, so $\nu\bigl((1 + r^2) e_1(-1) / g_1(1)\bigr) = -(1 + r^2)$. For $d(2\mathbb{Z} + 1)$ with $d$ odd, $A$ has only odd lags (Proposition 1); for $d \equiv 2 \pmod 4$, $A(iY) = -A(Y)$ holds; by §1's modulo-$8$ descent both are impossible in $\mathbb{Q}(\sqrt{7})$. (Supports in $4(2\mathbb{Z} + 1)$ introduce $\zeta_8$ outside $\mathbb{Q}(i)$ and are not claimed.) $\square$

---

## 3. Scaling by $\sqrt{7}$ and reduction modulo $\sqrt{7}$

**Lemma 3 (`Paper proof` · $\sqrt{7}$-valuation reduction and Frobenius periodicity).** *Let $K = \mathbb{Q}(\sqrt{7})$, $\pi = \sqrt{7}$, $\mathfrak{p} = (\pi)$, and $v_\pi(x) = v_7(\nu(x))$ for $x \in K^\times$. For any nonzero $g(Y) = \sum_{r \in S} c_r Y^r \in K[Y, Y^{-1}]$, set $m := \min_{r \in S} v_\pi(c_r)$, $\tilde{g}(Y) := \pi^{-m} g(Y) \in \mathcal{O}_{K,\mathfrak{p}}[Y, Y^{-1}]$, and $h(Y) := \tilde{g}(Y) \bmod \mathfrak{p} \in \mathbb{F}_7[Y, Y^{-1}]$. Then:*

1. *$h(Y)$ is nonzero, supported precisely on $\{r \in S : v_\pi(c_r) = m\}$ (every term of valuation $> m$ vanishes modulo $\mathfrak{p}$).*
2. *$\tilde{A}(Y) := \tilde{g}(Y)\overline{\tilde{g}}(Y^{-1}) = (-7)^{-m} A(Y)$, so $[Y^0]\tilde{A}(Y)^n = (-7)^{-mn}[Y^0] A(Y)^n \in \mathbb{Z}_{(7)}$ for all $n \ge 1$.*
3. *Galois conjugation acts trivially on $\mathcal{O}_{K,\mathfrak{p}}/\mathfrak{p} \cong \mathbb{F}_7$, so $\tilde{A}(Y) \equiv h(Y) h(Y^{-1}) \pmod{\mathfrak{p}}$ and for every $n \ge 1$,*
   ~~~math
   [Y^0]\tilde{A}(Y)^n \equiv M_n(h) := \sum_{e \in \mathbb{Z}} \bigl([Y^e] h(Y)^n\bigr)^2 \pmod{7}.
   ~~~
   *In particular, $M_n(h) \ne 0$ in $\mathbb{F}_7$ implies $[Y^0] A(Y)^n \ne 0$ in $\mathbb{Q}$.*
4. *(Frobenius) For every $k \ge 1$, $M_{7k}(h) = M_k(h)$ in $\mathbb{F}_7$; hence $M_1(h) = 0 \implies M_7(h) = 0$.*

**Proof.** Every $x \in \mathcal{O}_{K,\mathfrak{p}}$ writes as $(a + b\sqrt{7})/c$ with $a, b, c \in \mathbb{Z}$, $7 \nmid c$. Then $x - \bar{x} = (2b/c)\pi \in \mathfrak{p}\mathcal{O}_{K,\mathfrak{p}}$, so conjugation is the identity modulo $\mathfrak{p}$, and $\nu(x) = (a^2 - 7b^2)/c^2 \equiv (a/c)^2 = (x \bmod \mathfrak{p})^2 \pmod 7$. Since $\nu(\pi) = -7$, $\tilde{A} = \nu(\pi^{-m}) A = (-7)^{-m} A$. Expanding $\tilde{A}^n = \tilde{g}^n \overline{\tilde{g}^n}(Y^{-1})$ yields $[Y^0]\tilde{A}^n = \sum_e \nu([Y^e] \tilde{g}^n) \in \mathbb{Z}_{(7)}$; reducing modulo $7$ gives $\sum_e ([Y^e] h^n)^2 = M_n(h)$ (equivalently $[Y^0](h(Y)^n h(Y^{-1})^n)$). Finally, in $\mathbb{F}_7[Y, Y^{-1}]$, $(h(Y)^k)^7 = h(Y^7)^k$ has the identical multiset of nonzero coefficients as $h(Y)^k$, so $M_{7k}(h) = M_k(h)$. $\square$

*(Implication direction: $M_n(h) \ne 0$ certifies $[Y^0] A^n \ne 0$, whereas $M_n(h) = 0$ only says $7 \mid [Y^0]\tilde{A}^n$ in $\mathbb{Z}_{(7)}$.)*

---

## 4. Complete obstruction for $k \le 3$ minimum-valuation terms

Write $h(Y) = \sum_{j=0}^{k-1} c_j Y^{e_j}$ with $c_j \in \mathbb{F}_7^\times$ and $0 = e_0 < e_1 < \dots < e_{k-1}$ after translation. The nonzero squares in $\mathbb{F}_7$ are $(\mathbb{F}_7^\times)^2 = \{1, 2, 4\}$.

- **$k = 1$ and $k = 2$:** $M_1(h) = \sum_{j=0}^{k-1} c_j^2$ is a sum of $1$ or $2$ elements of $\{1, 2, 4\}$. No such sum is $0 \pmod 7$, so $[Y^0] A(Y) \ne 0$ unconditionally (even with arbitrary extra terms of higher $v_\pi$-valuation).
- **$k = 3$ (arbitrary positive gaps $z = (u, v) \in \mathbb{Z}_{>0}^2$, closing the Phase 99 $1:2$-gap open case over $\mathbb{Q}(\sqrt{7})$):**
  Among multisets of $3$ squares from $\{1, 2, 4\}$, only $\{1, 2, 4\}$ sums to $0 \pmod 7$, giving $48$ valid coefficient tuples in $(\mathbb{F}_7^\times)^3$. For any order $n$ and composition $i = (i_0, i_1, i_2) \in \mathcal{C}_3(n)$, the exponent of $Y$ in $h^n$ is $i_1 u + i_2(u + v) = x_i \cdot z$ with injective $x_i = (n - i_0, i_2)$. Grouping ordered pairs $(i, j)$ by primitive sign-normalized mixed-sign difference $r = \mathrm{prim}(x_i - x_j)$ yields $|\mathcal{R}_3| = 3$ keys (`(1,-2)`, `(1,-1)`, `(2,-1)`) and $|\mathcal{R}_5| = 9$ keys with $\mathcal{R}_3 \subset \mathcal{R}_5$.
  - *Rank 0 ($r \cdot z \ne 0$ for all $r \in \mathcal{R}_5$):* $M_3(c, z) = D_3(c) = 5 \ne 0 \pmod 7$ for all $48$ tuples ($0/48$ survive $n = 3$).
  - *Rank 1 ($r \cdot z = 0$ for a unique $r \in \mathcal{R}_5$, fixing the primitive positive ray $z = (-r_2, r_1)$):* Across all $48 \times 9 = 432$ pairs, exactly $24$ vanish at $n = 3$, lying **strictly** on the unequal $1:2$ and $2:1$ rays $z \in \{(1, 2), (2, 1)\}$, and **$0/432$** vanish at both $n = 3$ and $n = 5$ (all cross-checked by direct Laurent expansion).

**Sharpness witness for the $1:2$ unequal gap.** In $\mathbb{Z}[\sqrt{7}][Y]$,

~~~math
g_{1:2}(Y) = (3 + 3\sqrt{7}) + 9 Y + (-1 - 2\sqrt{7}) Y^3
~~~

has norms $\nu = (-54, 81, -27)$ summing to $0$, reduction $h(Y) = 3 + 2 Y - Y^3 \pmod{\sqrt{7}}$, and exact rational moments

~~~math
[Y^0] A_{1:2} = 0, \qquad [Y^0] A_{1:2}^3 = 0, \qquad [Y^0] A_{1:2}^5 = -44{,}768{,}589{,}840 \equiv 5 \pmod 7.
~~~

This proves that Phase 99's cubic obstruction genuinely could not eliminate the $1:2$ unequal-gap three-term family over $\mathbb{Q}(\sqrt{7})$, and that order $5$ mod $\sqrt{7}$ closes it completely.

---

## 5. Complete all-gaps obstruction for $k = 4$ minimum-valuation terms

Freeze the budget at $k = 4$ minimum-valuation terms, arbitrary gaps $z = (u, v, w) \in \mathbb{Z}_{>0}^3$, and odd orders $n \in \{1, 3, 5, 9, 11, 13\}$.

### 5.1 Coefficient normalization

Any $4$-element multiset from $\{1, 2, 4\}$ summing to $0 \pmod 7$ (hence $7$ or $14$) is one of $\{4, 1, 1, 1\}$, $\{1, 2, 2, 2\}$, or $\{2, 4, 4, 4\}$. These three multisets form a **single** scaling orbit under multiplication of $h$ by $\lambda \in \mathbb{F}_7^\times$ ($\lambda^2 \in \{1, 2, 4\}$). Across $(\mathbb{F}_7^\times)^4$ there are $3 \times 4 \times 2^4 = 192$ tuples with $M_1 = 0$. The group $\mathbb{F}_7^\times \times C_2$ (nonzero scaling and reversal $(c_0, c_1, c_2, c_3) \mapsto (c_3, c_2, c_1, c_0)$, paired with $(u, v, w) \mapsto (w, v, u)$) acts **freely** on these $192$ tuples, since reversal moves the unique distinct-square index ($0 \leftrightarrow 3$, $1 \leftrightarrow 2$) and $\lambda \ne 1$ changes every nonzero entry. Thus the $192$ tuples partition into exactly $192 / 12 = 16$ orbits, represented canonically by

~~~math
(2, \pm 1, \pm 1, \pm 1) \quad (8 \text{ tuples}) \qquad\text{and}\qquad (1, \pm 2, \pm 1, \pm 1) \quad (8 \text{ tuples}).
~~~

### 5.2 Composition geometry and hyperplane-arrangement completeness

Write $h(Y) = c_0 + c_1 Y^u + c_2 Y^{u+v} + c_3 Y^{u+v+w}$ with $z = (u, v, w) \in \mathbb{Z}_{>0}^3$. For any $n \ge 1$ and composition $i = (i_0, i_1, i_2, i_3) \in \mathcal{C}_4(n)$ ($\sum i_j = n$), the multinomial weight is $w_i(c) = \binom{n}{i_0, i_1, i_2, i_3} c_0^{i_0} c_1^{i_1} c_2^{i_2} c_3^{i_3} \in \mathbb{F}_7$ and the exponent of $Y$ is

~~~math
i_1 u + i_2(u + v) + i_3(u + v + w) = (n - i_0) u + (i_2 + i_3) v + i_3 w = x_i \cdot z,
\qquad x_i := (n - i_0,\, i_2 + i_3,\, i_3).
~~~

The map $i \mapsto x_i$ is injective on $\mathcal{C}_4(n)$ (recovering $i_0 = n - x_{i,1}$, $i_3 = x_{i,3}$, $i_2 = x_{i,2} - x_{i,3}$, $i_1 = x_{i,1} - x_{i,2}$). Expanding $M_n(c, z) = \sum_e (\sum_{x_i \cdot z = e} w_i(c))^2$ gives

~~~math
M_n(c, z) = \sum_{i \in \mathcal{C}_4(n)} w_i(c)^2
+ \sum_{\substack{(i, j) \in \mathcal{C}_4(n)^2 \\ i \ne j,\; (x_i - x_j) \cdot z = 0}} w_i(c) w_j(c) \pmod 7.
~~~

Group all ordered pairs $(i, j) \in \mathcal{C}_4(n)^2$ by the difference $d = x_i - x_j \in \mathbb{Z}^3$:
1. $d = (0, 0, 0)$ ($i = j$): separated as the diagonal term $D_n(c) = \sum_i w_i(c)^2 \in \mathbb{F}_7$.
2. Nonmixed-sign nonzero $d$ (all coordinates $\ge 0$ or all $\le 0$): discarded losslessly, because $z \in \mathbb{Z}_{>0}^3$ implies $d \cdot z \ne 0$.
3. Mixed-sign $d$: divide by $\gcd(|d_1|, |d_2|, |d_3|)$ and choose sign so the first nonzero coordinate is positive, obtaining a unique primitive sign-normalized key $r = \mathrm{prim}(d) \in \mathbb{Z}^3$. **Keep all mixed-sign keys even when their summed weight $W_{n, r}(c) = \sum_{\mathrm{prim}(x_i - x_j) = r} w_i(c) w_j(c)$ vanishes modulo $7$**, so the hyperplane arrangement is purely geometric and independent of $c$.

For $n = 3$ ($|\mathcal{C}_4(3)| = 20$) and $n = 5$ ($|\mathcal{C}_4(5)| = 56$), this yields $|\mathcal{R}_3| = 20$ keys and $|\mathcal{R}_5| = 95$ keys with $\mathcal{R}_3 \subset \mathcal{R}_5$, hence $|\mathcal{R}| = |\mathcal{R}_3 \cup \mathcal{R}_5| = 95$ (preserving zero-weight-for-all-$c$ keys `(1,0,-1)` in $\mathcal{R}_3$ — which has nonzero weight at $n = 5$! — and `(1,0,-2), (1,2,-2)` in $\mathcal{R}_5$).

For **every** positive gap vector $z \in \mathbb{Z}_{>0}^3$, let $S(z) := \{r \in \mathcal{R} : r \cdot z = 0\}$ and $V(z) := \mathrm{span}_{\mathbb{Q}}(S(z)) \subseteq \mathbb{Q}^3$. Since $z \ne 0$ and $z \perp V(z)$, we have $\mathrm{rank}(S(z)) = \dim_{\mathbb{Q}} V(z) \in \{0, 1, 2\}$, partitioning all of $\mathbb{Z}_{>0}^3$ exhaustively:

- **Rank 0 ($S(z) = \emptyset$):** $M_n(c, z) = D_n(c)$ for $n = 3, 5$. Since $D_n(c)$ depends only on the square multiset $\{4, 1, 1, 1\}$, every one of the $16$ coefficient vectors has $D_3(c) = 2 \ne 0$ and $D_5(c) = 6 \ne 0$ ($0/16$ survive; cross-checked by direct expansion on the concrete rank-0 witness $z_\emptyset = (1, 7, 53)$).
- **Rank 1 ($\dim V(z) = 1$):** Because all keys in $\mathcal{R}$ are primitive and sign-normalized, $S(z) = \{r\}$ for a unique $r \in \mathcal{R}$, and $M_n(c, z) = D_n(c) + W_{n, r}(c)$ ($n = 3, 5$). Across all $16 \times 95 = 1{,}520$ pairs, $40$ vanish at $n = 3$ and **$0/1{,}520$** vanish at both $n = 3$ and $n = 5$. Moreover, [verify.py](verify.py) constructs an explicit integer witness $z_r \in \mathbb{Z}_{>0}^3$ with exact active set $S(z_r) = \{r\}$ for **all $95/95$ keys** and cross-checks all $1{,}520$ pairs against independent direct Laurent expansion.
- **Rank 2 ($\dim V(z) = 2$):** Any two linearly independent keys $r_1, r_2 \in S(z)$ fix the orthogonal line $V(z)^\perp = \mathbb{Q}(r_1 \times r_2)$. Because $z \in V(z)^\perp \cap \mathbb{Z}_{>0}^3$, $r_1 \times r_2$ has all three coordinates nonzero of the same sign, and $z$ is a positive integer multiple of the unique primitive strictly positive ray $z_0 = \mathrm{prim}(\pm(r_1 \times r_2))$. Since dilation $z = \lambda z_0$ leaves every moment $M_n(c, \lambda z_0) = M_n(c, z_0)$ unchanged for **all** $n \ge 1$, every rank-2 gap vector in $\mathbb{Z}_{>0}^3$ reduces to one of the finitely many primitive positive cross-product rays of $\mathcal{R}$.

### 5.3 Exact rank-2 survivor cascade

Forming all unordered pairs from $\mathcal{R}$ produces exactly **663** distinct primitive strictly positive rays ($16 \times 663 = 10{,}608$ coefficient–ray pairs). Every one of the $10{,}608$ pairs is evaluated at $n = 3, 5$ via the relation table and cross-checked against independent direct sparse Laurent multiplication over $\mathbb{F}_7$. The survivors are then evaluated through $n = 7, 9, 11, 13$ by two independent direct $\mathbb{F}_7$ evaluators (sparse iterative multiplication and dense binary exponentiation):

| Stage | Tested pairs | Survivors | Notes |
|---|---:|---:|---|
| Rank 0 (all $z$ with $S(z) = \emptyset$) | $16$ | **$0$** | $D_3 = 2$, $D_5 = 6$ for all $16$ reps |
| Rank 1 (all $z$ with $S(z) = \{r\}$) | $1{,}520$ | **$0$** | $40$ vanish at $n = 3$, $0$ survive $n = 3 \& 5$ |
| Rank 2 after $n \in \{1, 3, 5\}$ | $10{,}608$ | **$66$** | All $66$ also have Frobenius $M_7 = 0$ |
| Rank 2 after $n = 9$ | $66$ | **$30$** | Independent sparse & dense evaluators agree |
| Rank 2 after $n = 11$ | $30$ | **$8$** | 4 exact sign-twist pairs under $Y \mapsto -Y$ |
| Rank 2 after $n = 13$ | $8$ | **$0$** | Complete all-gaps elimination |

The $8$ survivors through order $11$ and their nonzero $M_{13} \in \mathbb{F}_7^\times$ are:

| Normalized $c \pmod 7$ | Primitive gap ray $(u, v, w)$ | Exponents $(0, u, u+v, u+v+w)$ | $M_{13} \pmod 7$ | $Y \mapsto -Y$ partner |
|---|---|---|---:|---|
| $(2, 1, 6, 1)$ | $(4, 2, 9)$ | $(0, 4, 6, 15)$ | $6$ | $(2, 1, 6, 6)$ |
| $(2, 1, 6, 6)$ | $(4, 2, 9)$ | $(0, 4, 6, 15)$ | $6$ | $(2, 1, 6, 1)$ |
| $(2, 1, 6, 6)$ | $(1, 3, 5)$ | $(0, 1, 4, 9)$ | $4$ | $(2, 6, 6, 1)$ |
| $(2, 6, 6, 1)$ | $(1, 3, 5)$ | $(0, 1, 4, 9)$ | $4$ | $(2, 1, 6, 6)$ |
| $(1, 2, 1, 6)$ | $(5, 6, 3)$ | $(0, 5, 11, 14)$ | $1$ | $(1, 5, 6, 6)$ |
| $(1, 5, 6, 6)$ | $(5, 6, 3)$ | $(0, 5, 11, 14)$ | $1$ | $(1, 2, 1, 6)$ |
| $(1, 2, 6, 6)$ | $(1, 1, 2)$ | $(0, 1, 2, 4)$ | $4$ | $(1, 5, 6, 6)$ |
| $(1, 5, 6, 6)$ | $(1, 1, 2)$ | $(0, 1, 2, 4)$ | $4$ | $(1, 2, 6, 6)$ |

Because every positive gap vector $z \in \mathbb{Z}_{>0}^3$ falls into rank $0$, rank $1$, or a positive dilation of one of the $663$ rank-$2$ rays, **no** $4$-term $h \in \mathbb{F}_7[Y, Y^{-1}]$ satisfies $M_n(h) = 0$ for all $n \in \{1, 3, 5, 9, 11, 13\}$. Combined with Lemma 3 and §4, this completes the proof of the Main Theorem. $\square$

---

## 6. Owner-readable worked example

Take the smallest-degree order-11 survivor $h(Y) = 1 + 2 Y - Y^2 - Y^4 \in \mathbb{F}_7[Y]$ ($c = (1, 2, 6, 6)$, gaps $z = (1, 1, 2)$), and lift it to an exact four-term polynomial in $\mathbb{Z}[\sqrt{7}][Y]$ whose constant lag vanishes **exactly in $\mathbb{Q}$**:

~~~math
g_*(Y) = 1 + 2 Y - Y^2 + (-1 + \sqrt{7}) Y^4.
~~~

- **Universal step (Lemma 3 + Main Theorem):** All four coefficients have $v_\pi = 0$ ($\nu = (1, 4, 1, -6)$, summing to $0$), so $\tilde{g}_* = g_*$ reduces modulo $\sqrt{7}$ to $h(Y) = 1 + 2 Y - Y^2 - Y^4$. By the Main Theorem, $[Y^0] A_*^n$ cannot vanish across $n \in \{1, 3, 5, 9, 11, 13\}$; specifically $M_{13}(h) = 4 \not\equiv 0 \pmod 7$ forces $[Y^0] A_*^{13} \ne 0$.
- **Finite exact check ([verify.py](verify.py)):** Computing $[Y^0] A_*^n$ in exact $\mathbb{Q}(\sqrt{7})$ arithmetic (checked by both convolution of $A_*$ and direct norm-sum of $g_*^n$) gives $[Y^0] A_* = 0$, $[Y^0] A_*^3 = -42$, $[Y^0] A_*^5 = 16{,}800$, residues modulo $7$ equal to $[0, 0, 0, 0, 0, 0, 4]$ at $n = 1, 3, 5, 7, 9, 11, 13$, and exact $[Y^0] A_*^{13} = 44{,}496{,}683{,}462{,}088 \equiv 4 \pmod 7$.
- **Higher-valuation invariance witness (5 total terms, 4 minimum-valuation terms):** Adding a strictly higher-valuation fifth term in
  ~~~math
  g_5(Y) = 1 + 2 Y + (-1 + 2\sqrt{7}) Y^2 + (-1 + 2\sqrt{7}) Y^4 + 7 Y^5
  ~~~
  ($\nu = (1, 4, -27, -27, 49)$, sum $0$; $v_\pi(7) = 2 > 0$) still has exact $[Y^0] A_5 = 0$ and the identical mod-$7$ residue sequence $[0, 0, 0, 0, 0, 0, 4]$ at $n = 1, 3, 5, 7, 9, 11, 13$, confirming that higher-valuation terms cannot bypass the obstruction.

---

## 7. Controls, corruption tests, and first unresolved step

### Exact controls verified in [verify.py](verify.py)

Every $K$-arithmetic control is cross-checked by two independent evaluators: **Method A** (form $A(Y) = g(Y)\bar{g}(Y^{-1})$, compute $A^n$ by convolution, extract $[Y^0] A^n$) and **Method B** (expand $g(Y)^n$ directly and sum field norms $\sum_e \nu([Y^e] g^n)$).

1. **Norm $-1$ positive control ($\mathbb{Q}(\sqrt{34})$):** $g(Y) = 5 + (3 + \sqrt{34}) Y$, all odd moments $n = 1, 3, \dots, 13$ vanish; all five symmetry operations verified.
2. **Norm $-2$ positive control & $2$-compression counterexample ($\mathbb{Q}(\sqrt{3})$):** $g(Y) = 1 + (1 + \sqrt{3}) Y + (2 + \sqrt{3}) Y^2$ has $A(Y) = (2 + \sqrt{3}) Y^2 + (2 - \sqrt{3}) Y^{-2}$, all odd moments $1, 3, \dots, 13$ vanish, while $\mathbb{Q}(\sqrt{3})$ has no rational norm $-1$.
3. **Non-odd-support odd-moments control ($\mathbb{Q}(\sqrt{2})$):** $g(Y) = 1 + Y + (-4 + 3\sqrt{2}) Y^2$ has lags $\{-2, -1, 1, 2\}$, yet all odd moments $1, 3, \dots, 13$ vanish.
4. **Proposition 1 vanishing-factor control ($\mathbb{Q}(\sqrt{2})$):** $g(Y) = (Y^2 - 1)(1 + (1 + \sqrt{2}) Y)$ has only odd lags in $A(Y)$, $(Y^2 - 1)(Y^{-2} - 1) = 2 - Y^2 - Y^{-2}$ is even, and $\nu(g_1(-1)/g_1(1)) = -1$.
5. **Nonvanishing reciprocal 4-term control ($\mathbb{Q}(\sqrt{2})$):** $g(Y) = 1 + (1 + \sqrt{2}) Y + (1 + \sqrt{2}) Y^2 + Y^3$ has exact moments $[0, 12, 36, 428, 2400]$ at $n = 1, \dots, 5$.
6. **Previously missed signed four-step Sidon resonance control:** $P(Z) = 5(Z^{10} + Z^{-10}) + 3(Z - Z^{-1}) + 4(Z^3 - Z^{-3})$ has $[Z^0] P^2 = 0$ and $[Z^0] P^4 = -6636$, differing from the uncorrected $-5772$ by $-8 \cdot 3^3 \cdot 4 = -864$ from $1 + 1 + 1 - 3 = 0$.
7. **Fail-closed corruption suite (`--self-test`, 12 mutations):** Rejects reversal-only, conjugation-only, odd-support-substituted-for-odd-moments, naive $2$-compression asserting norm $-1$ in $\mathbb{Q}(\sqrt{3})$, uncorrected Sidon quartic $-5772$, wrong local exclusion (norm $-3$ mod $7$), incomplete coefficient normalization (8 instead of 16 orbits), wrong composition vector $x_i = (i_1, i_2, i_3)$, corrupted relation weight vs. direct $\mathbb{F}_7$ expansion, dropped $\mathcal{R}_5$ keys, dropped zero-weight keys, and truncated order budget stopping at $n = 11$.

### First unresolved structural step (stop boundary)

Per the frozen budget, work stops here with no larger scan. The exact first unresolved structural steps for $\mathbb{Q}(\sqrt{7})$ are:

1. **Five or more minimum-$\sqrt{7}$-valuation terms ($k \ge 5$):** Over $\mathbb{F}_7$, $M_1(h) = \sum_{j=0}^{k-1} c_j^2 \equiv 0 \pmod 7$ admits multiple square-multiset orbits and $\ge 4$-dimensional positive gap cones $z \in \mathbb{Z}_{>0}^{k-1}$; whether every $k \ge 5$ polynomial over $\mathbb{Q}(\sqrt{7})$ still fails at some odd moment $M_{2s+1}(h) \not\equiv 0 \pmod 7$ (or fails at a higher $\pi$-adic level when $M_{2s+1}(h) = 0$ for all $s$) is open.
2. **Lags supported on $4(2\mathbb{Z} + 1)$ and non-autocorrelation trace mechanisms:** Proposition 2 stops at $d \not\equiv 0 \pmod 4$, and general conjugate-reflection Laurent polynomials $P(Z) \in \mathcal{O}_K[Z, Z^{-1}]$ not arising from $X g(Y) + X^{-1}\bar{g}(Y^{-1})$ lie outside the present autocorrelation framework.

---

## Replay

From this directory, run the following isolated commands. The first two must exit with status $0$, empty stderr, and stdout matching [expected.txt](expected.txt) byte for byte. The third appends the 12-mutation self-test line.

~~~sh
python3 -I -B verify.py
python3 -I -B -O verify.py
python3 -I -B -O verify.py --self-test
~~~
