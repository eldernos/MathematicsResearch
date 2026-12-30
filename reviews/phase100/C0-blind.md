# Independent Blind Review C0: Statement-First Mathematical Challenge of Flagship B

- **Date:** 2026-12-30
- **Review Pass:** C0 (Strictly Blind Statement-First Challenge)
- **Base Commit (`HEAD`):** `65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8`
- **Inspected Candidate Source:** Flagship B statement-only extract (`C0-statements-only.md`, lines 1-39; working title: *Exceptional Radix Representations of Quadratic Irrationals*).
- **Blind Protocol Attestation:** No candidate proof bodies, Lean implementation modules, or internal phase notes were read prior to or during this review. Every mathematical deduction, counterexample, and literature comparison below is derived strictly from the 39-line statement-only extract and classical published mathematics.

---

## 1. Exact Scope and Locators

The sole candidate text evaluated in this report is `C0-statements-only.md` (lines 1-39), organized into:

1. **Title and Scope Header** (lines 1-3): Working title *Exceptional Radix Representations of Quadratic Irrationals*, restricted to quadratic theorem statements without proof bodies.
2. **Common Conventions** (lines 5-8):
   - Integer bases $b \ge 2$, horizon $N \ge 1$, fractional parts $\{b^i x\}$ for $0 \le i < N$ including $i = 0$ (line 6).
   - Star discrepancy $D_N^*(x; b)$ on initial intervals $[0, v)$ and extreme discrepancy $D_N(x; b)$ on arbitrary intervals $[u, v)$, annotated parenthetically as *"positive excess on circular arcs"* (line 7).
   - Horizon-dependent changing base $b = b(N)$; disclaimer that no fixed-base normality or fixed-base digit density is claimed (line 8).
3. **Proposed Statements 1-4** (lines 10-32):
   - **Statement 1(a)** (line 13): Single Lucas-trace recurrence $b_k = A T_k$ for $A x^2 + B x + C = 0$ ($A \ge 1$) giving $D_N(x; b) \ge D_N^*(x; b) > \varepsilon$ (specifically $\ge \lfloor N/2 \rfloor / N - 1/(4N)$) for every $0 < \varepsilon < 1/2$ and sufficiently large $N$.
   - **Statement 1(b)** (line 14): Height-capped monic trace bases $b \le 2^N$ for $x = \sqrt{2}$ ($N \ge 145$) and $x = \phi$ ($N \ge 113$) giving $D_N \ge D_N^* > 7/16$ and passing a *"two-gap approximate surrogate test at explicit precision"*, paired with the rational counterexample $(x, b, N) = (1/5, 2, 4)$.
   - **Statement 2** (lines 16-19): For every real quadratic irrational $x$ and every $N \ge 3$, $\exists b \ge 2$ with $D_N^*(x; b) > (\lfloor N/2 \rfloor + 1)/N - 1/(4N) > 1/2$, annotated parenthetically with *"zero extra hypotheses for $\sqrt{2}$ and $\phi$; search-free construction using $O_x(N \log N)$ bits, vs. Weyl-steered construction giving $-1/(8N)$"*.
   - **Statement 3(a)** (line 22): For real quadratic irrationals in fields with a norm-($-1$) unit and every $N \ge 5$, $\exists b \ge 2$ with $D_N(x; b) > 3/4 + 1/(8N)$, annotated parenthetically with *"paper resource bound $O_x(N^2 \log N)$ bits, polynomial time"*.
   - **Statement 3(b)** (line 23): Extension of $D_N(x; b) > 3/4 + 1/(8N)$ ($N \ge 5$) to fields admitting a rational element of norm $-1$ (exemplified by $\mathbb{Q}(\sqrt{34})$), with search-free construction in $O_x(N^2 \log N)$ bits and deterministic time $O_x(N^4 \log^2 N)$.
   - **Statement 3(c)** (line 24): Extension of $D_N(x; b) > 3/4 + 1/(8N)$ ($N \ge 5$) to fields admitting a rational element of norm $-2$ (exemplified by $\mathbb{Q}(\sqrt{3})$ and $\mathbb{Q}(\sqrt{219})$), with no bit or runtime bound stated, plus a parenthetical paper claim $D_N^*(x; b) > 3/4 + 3/(16N)$ *"under a post-$q$ size guard"*.
   - **Statement 4** (lines 26-32): Five-bullet classification of short conjugate autocorrelations $A(Y) = g(Y)\bar{g}(Y^{-1})$ over a real quadratic field $K$ (1-term, 2-term norm $-1$, 3-contiguous-term norm $-2$, $\bmod\text{-}7$ exclusion of $\mathbb{Q}(\sqrt{7})$, and a $3/4$ formal-zero ceiling for *"reciprocal 4-term autocorrelations"*).

---

## 2. Strongest Objection: Bare Existential Statements Are Trivialized by Simultaneous Polynomial Weyl Equidistribution (1916)

### 2.1 Statement of the Objection

Whenever the integer base $b \ge 2$ is existentially quantified without an explicit height bound, explicit algebraic ansatz membership, or deterministic polynomial-time complexity inside the formal theorem predicate — as occurs in the main syntactic clauses of **Statement 2** (lines 17-18), **Statement 3(a)** (line 22, where the bit bound is marked *"paper resource bound"*), and **Statement 3(c)** (line 24, where **no** height or runtime bound is given at all) — **the resulting existential inequalities are strictly weaker than an elementary five-line corollary of Weyl's 1916 polynomial equidistribution theorem that holds unconditionally for every real number $x \in \mathbb{R}$** (with no restriction to quadratic irrationals and no norm-($-1$) or norm-($-2$) field hypothesis).

Specifically, publishing a formal theorem whose top-level predicate reads
$$\text{"Assume } \mathbb{Q}(x) \text{ admits a rational element of norm } -1 \text{ (or } -2\text{). Then for every } N \ge 5, \; \exists b \ge 2 \text{ with } D_N(x; b) > \frac{3}{4} + \frac{1}{8N}\text{"}$$
attaches a restrictive algebraic-number-theoretic hypothesis to an unrestricted existential conclusion that is **already true with $3/4 + 1/(8N)$ replaced by $1 - \delta$ (for arbitrary $\delta > 0$ and all $N \ge 1$) for every $x \in \mathbb{R}$**, including $\sqrt{7}$, $\sqrt[3]{2}$, $\pi$, $e$, and every rational number.

### 2.2 Self-Contained Proof of the Unrestricted Supremum for All $x \in \mathbb{R}$

Let $\{y\} := y - \lfloor y \rfloor \in [0, 1)$, and recall the standard discrepancy definitions:
$$D_N^*(x; b) := \sup_{0 < v \le 1} \left| \frac{\#\{0 \le i < N : \{b^i x\} \in [0, v)\}}{N} - v \right|,$$
$$D_N(x; b) := \sup_{0 \le u \le v \le 1} \left| \frac{\#\{0 \le i < N : \{b^i x\} \in [u, v)\}}{N} - (v - u) \right| = \sup_{C \subset \mathbb{R}/\mathbb{Z}\text{ arc}} \left( \frac{\#\{0 \le i < N : \{b^i x\} \in C\}}{N} - \lambda(C) \right).$$
(The equality between linear two-sided extreme discrepancy and positive excess over circular arcs $C \subset \mathbb{R}/\mathbb{Z}$ holds identically because a negative discrepancy $-\delta$ on $[u, v)$ equals a positive excess $+\delta$ on the complementary wrapping arc $[v, 1) \cup [0, u)$.)

**Proposition (Classical Unrestricted Base Supremum).**
1. *For every irrational $x \in \mathbb{R} \setminus \mathbb{Q}$, the sequence of $(N-1)$-tuples*
   $$\mathbf{u}(b) := \big(\{b x\}, \{b^2 x\}, \dots, \{b^{N-1} x\}\big) \in [0, 1)^{N-1}, \qquad b = 2, 3, 4, \dots$$
   *is uniformly distributed in $[0, 1)^{N-1}$ for every fixed $N \ge 2$.*
2. *Consequently, for every irrational $x \in \mathbb{R} \setminus \mathbb{Q}$:*
   $$\sup_{b \ge 2} D_N(x; b) = 1 \quad (\forall N \ge 1), \qquad \sup_{b \ge 2} D_N^*(x; b) = \max\!\left( \frac{N-1}{N}, \, \{x\}, \, 1 - \{x\} \right) \quad (\forall N \ge 2).$$
3. *For every rational $x = p/q \in \mathbb{Q}$ ($\gcd(p, q) = 1, q \ge 1$), $\sup_{b \ge 2} D_N(x; b) = 1$ ($\forall N \ge 1$, realized at $b = q + 1 \ge 2$) and $\sup_{b \ge 2} D_N^*(x; b) \ge \frac{N-1}{N}$ ($\forall N \ge 2$, realized at $b = \max(q, 2)$).*

*Proof.*
For (1), fix $N \ge 2$ and let $\mathbf{h} = (h_1, \dots, h_{N-1}) \in \mathbb{Z}^{N-1} \setminus \{\mathbf{0}\}$. Let $d = \max\{1 \le i \le N-1 : h_i \ne 0\} \ge 1$. Then
$$Q_{\mathbf{h}}(b) := \mathbf{h} \cdot (b x, b^2 x, \dots, b^{N-1} x) = \sum_{i=1}^{d} (h_i x) b^i$$
is a real polynomial in $b$ of degree $d \ge 1$ whose leading coefficient $h_d x$ is irrational (since $h_d \in \mathbb{Z} \setminus \{0\}$ and $x \notin \mathbb{Q}$). By Weyl's polynomial equidistribution theorem (Weyl, *Math. Ann.* **77**, 1916, pp. 313-352, Satz 9), $\lim_{B \to \infty} B^{-1} \sum_{b=2}^{B} e^{2\pi i Q_{\mathbf{h}}(b)} = 0$. By the multidimensional Weyl criterion on $(\mathbb{R}/\mathbb{Z})^{N-1}$ (Weyl 1916, Satz 7; Kuipers & Niederreiter 1974, Ch. 1, Theorem 6.2), $(\mathbf{u}(b))_{b \ge 2}$ is uniformly distributed in $[0, 1)^{N-1}$.

For (2), let $u_0 = \{x\} \in (0, 1)$ (strictly interior since $x \notin \mathbb{Q}$).
- **Extreme discrepancy $D_N$:** For any $0 < \delta < 1 - u_0$, the open cube $U_\delta = (u_0, u_0 + \delta)^{N-1} \subset [0, 1)^{N-1}$ has measure $\delta^{N-1} > 0$. By (1), the set of integers $b \ge 2$ with $\mathbf{u}(b) \in U_\delta$ has positive natural density $\delta^{N-1} > 0$ (hence is infinite). For every such $b$, **all $N$ points** $u_0 = \{x\}$ and $u_1, \dots, u_{N-1}$ lie in the single non-wrapping interval $[u_0, u_0 + \delta) \subset [0, 1)$, so $D_N(x; b) \ge N/N - \delta = 1 - \delta$. Letting $\delta \to 0^+$ yields $\sup_{b \ge 2} D_N(x; b) = 1$.
- **Star discrepancy $D_N^*$:** For *arbitrary* $u_1, \dots, u_{N-1} \in [0, 1)$ and fixed $u_0 \in (0, 1)$:
  - If $0 < v \le u_0$, then $u_0 \notin [0, v)$, so $0 \le A([0, v); N) \le N - 1$, giving $N^{-1} A([0, v); N) - v < (N-1)/N$ and $v - N^{-1} A([0, v); N) \le v \le u_0$.
  - If $u_0 < v \le 1$, then $u_0 \in [0, v)$, so $1 \le A([0, v); N) \le N$, giving $N^{-1} A([0, v); N) - v < 1 - u_0$ and $v - N^{-1} A([0, v); N) \le v - 1/N \le (N-1)/N$.
  Hence $D_N^*(u_0, u_1, \dots, u_{N-1}) \le \max\big((N-1)/N, u_0, 1 - u_0\big)$ identically. Conversely, by density of $(\mathbf{u}(b))_{b \ge 2}$ in $[0, 1)^{N-1}$, choosing $\mathbf{u}(b) \in (0, \delta)^{N-1}$ and testing $v = \delta$ and $v = u_0 + \delta$ achieves $\max\big((N-1)/N, 1 - u_0\big) - \delta$, while choosing $\mathbf{u}(b) \in (1 - \delta, 1)^{N-1}$ and testing $v = u_0$ and $v = 1 - \delta$ achieves $\max\big((N-1)/N, u_0\big) - \delta$.

For (3), if $x \in \mathbb{Z}$, $b = 2$ gives $\{2^i x\} = 0$ for all $i \ge 0$, so $D_N(x; 2) = D_N^*(x; 2) = 1$. If $x = p/q$ with $q \ge 2$, then $b = q + 1$ satisfies $(q+1)^i p \equiv p \pmod q$ for all $i \ge 0$, so $\{(q+1)^i x\} = \{p/q\}$ for all $0 \le i < N$ and $D_N(x; q+1) = 1$; meanwhile $b = q \ge 2$ gives $\{q^i x\} = 0$ for all $1 \le i < N$, so $D_N^*(x; q) \ge (N-1)/N$. $\square$

### 2.3 Quantitative Domination Over Bare Existential Clauses in Statements 2 and 3

| Proposed Statement (Existential Clause Only) | Proposed Threshold | Classical Weyl (1916) Supremum ($\forall x \in \mathbb{R} \setminus \mathbb{Q}$) | Margin by Which Weyl Dominates Bare Existence |
| :--- | :--- | :--- | :--- |
| **Statement 2** ($D_N^*$, $N \ge 3$) | $\frac{\lfloor N/2 \rfloor + 1}{N} - \frac{1}{4N}$ (or $-\frac{1}{8N}$) | $\max\!\left(\frac{N-1}{N}, \{x\}, 1 - \{x\}\right) \ge \frac{N-1}{N}$ | At $N=3$: $\frac{2}{3} > \frac{2}{3} - \frac{1}{24} > \frac{7}{12}$; as $N \to \infty$: $1 - \frac{1}{N} \to 1$ vs. $\frac{1}{2} + O(\frac{1}{N}) \to \frac{1}{2}$ |
| **Statement 3(a)-(c)** ($D_N$, $N \ge 5$) | $\frac{3}{4} + \frac{1}{8N}$ | $1$ (clustering at $\{x\}$), or $\frac{N-1}{N}$ (clustering at $0$) | Even clustering at $0$ gives $\frac{N-1}{N} - \left(\frac{3}{4} + \frac{1}{8N}\right) = \frac{1}{4} - \frac{9}{8N} \ge \frac{1}{40} > 0$ ($\forall N \ge 5$); clustering at $\{x\}$ gives $1 > \frac{31}{40}$ |
| **Statement 3(c) paper** ($D_N^*$, $N \ge 5$) | $\frac{3}{4} + \frac{3}{16N}$ | $\max\!\left(\frac{N-1}{N}, \{x\}, 1 - \{x\}\right) \ge \frac{N-1}{N}$ | At $N=5$: $\frac{4}{5} = \frac{64}{80} > \frac{63}{80} = \frac{3}{4} + \frac{3}{80}$; for all $N \ge 5$: $\frac{N-1}{N} - \left(\frac{3}{4} + \frac{3}{16N}\right) \ge \frac{1}{80} > 0$ |

**Additional Observation on "Weyl-Steered" Construction in Statement 2 (line 19):**
Line 19 contrasts *"search-free construction using $O_x(N \log N)$ bits, vs. Weyl-steered construction giving $-1/(8N)$"*. If the *"Weyl-steered"* variant invokes qualitative non-effective polynomial Weyl equidistribution without an effective bit bound on $b$, then using qualitative Weyl equidistribution merely to improve $\frac{1}{2} + O(1/N) - \frac{1}{4N}$ to $\frac{1}{2} + O(1/N) - \frac{1}{8N}$ is mathematically self-defeating: once non-effective polynomial Weyl equidistribution is permitted, one already obtains $D_N^*(x; b) > \frac{N-1}{N} - \delta$ for all $N \ge 2$. A Weyl-steered variant is nontrivial *only* if it steers a 1-dimensional Kronecker rotation (via continued fractions / three-distance theorem) with an explicit effective bit bound on $b$ stated in the theorem.

### 2.4 Even Height-Bounded Existence for $D_N$ Must Be Distinguished from Schmidt-Baker Simultaneous Polynomial Inequalities

For **extreme/circular discrepancy $D_N(x; b)$**, even asserting the mere *existence* of a height-bounded base $2 \le b \le B(N)$ (without specifying explicit polynomial-time constructibility or small degree-$O(N^2 \log N)$ bit complexity) encounters classical analytic number theory:

- By W. M. Schmidt (*Small Fractional Parts of Polynomials*, CBMS Vol. 32, AMS, 1977) and R. C. Baker (*Diophantine Inequalities*, Oxford Univ. Press, 1986, Chs. 4-5; sharpened in modern work via Vinogradov mean-value / Wooley / Bourgain-Demeter-Guth 2016), for every $k = N - 1 \ge 1$ and $\delta > 0$ there exists an effective threshold $B'(N, \delta)$ **completely uniform in $x \in \mathbb{R}$** such that for the monomial system $\alpha_i m^i = (2^i x) m^i$ ($1 \le i < N$), some integer $1 \le m \le B'(N, \delta)$ satisfies $\max_{1 \le i < N} \|(2m)^i x\| < \delta$.
- Setting $b = 2m \in [2, 2 B'(N, \delta)]$, **none** of the $N - 1$ points $\{b^i x\}$ ($1 \le i < N$) lie in the middle interval $[\delta, 1 - \delta)$. Thus $[\delta, 1 - \delta)$ contains at most $u_0 = \{x\}$, yielding deficit $(1 - 2\delta) - 1/N = (N-1)/N - 2\delta$ (equivalently, positive excess $\ge (N-1)/N - 2\delta$ on the wrapping circular arc $[1 - \delta, 1) \cup [0, \delta)$). Choosing $\delta = 1/160$ gives $D_N(x; b) > 3/4 + 1/(8N)$ for all $N \ge 5$ and **all $x \in \mathbb{R}$** within a finite bound $b \le 2 B'(N, 1/160)$.

Where Schmidt-Baker-Wooley bounds **do not** reach — and where Flagship B's genuine contribution resides — is: (i) **search-free closed-form or deterministic $\operatorname{poly}(N)$-time construction** of $b$ (vs. non-constructive exponential-sum/pigeonhole existence requiring $2^{\Omega(\text{bits})}$ search), (ii) **explicit low bit complexity** ($b \le 2^N$ in 1(b), $O_x(N \log N)$ bits in 2, $O_x(N^2 \log N)$ bits in 3(b)), and (iii) **one-sided star discrepancy $D_N^*$**, which two-sided $\|b^i x\| < \delta$ cannot control.

---

## 3. Exact Role of the Fixed $i = 0$ Sample and Signed ($D_N^*$) vs. Circular ($D_N$) Concentration

1. **Hard Geometric Ceiling on $D_N^*$ vs. Translation Freedom in $D_N$:**
   Because $b^0 x = x$ is independent of $b$, $u_0 = \{x\}$ is immovable.
   - For $D_N$, shifting the test interval to $[u_0, u_0 + \delta)$ absorbs $u_0$ at zero cost ($\sup_{b \ge 2} D_N = 1$), whereas trace recurrences that cluster $\{b^i x\}$ ($1 \le i < N$) near $0 \in \mathbb{R}/\mathbb{Z}$ leave $u_0 = \{x\}$ outside $(-\delta, \delta) \bmod 1$, capping $(N-1)$-point zero-clustering at $(N-1)/N$.
   - For $D_N^*$, anchoring test intervals at $0$ enforces $D_N^*(x; b) \le \max\big((N-1)/N, \{x\}, 1 - \{x\}\big) < 1$ for every $x \notin \mathbb{Q}$ and every $b \ge 2$.
2. **Sharpness of the Horizon Thresholds $N \ge 3$ (Statement 2) and $N \ge 5$ (Statement 3):**
   - **Why $N = 2$ fails Statement 2:** At $N = 2$, Statement 2's formula evaluates to $(\lfloor 2/2 \rfloor + 1)/2 - 1/8 = 7/8$. Yet for $x = \sqrt{2}$, $\{x\} = \sqrt{2} - 1 \approx 0.41421$, so for **every** $b \ge 2$, $D_2^*(\sqrt{2}; b) \le \max(1/2, \sqrt{2}-1, 2-\sqrt{2}) = 2 - \sqrt{2} \approx 0.58579 < 7/8$. Moreover, as $\{x\} \to 1/2$ among quadratic irrationals, $\sup_{b \ge 2} D_2^*(x; b) = \max(\{x\}, 1 - \{x\}) \to 1/2$, so no uniform $x$-independent gap above $1/2$ exists at $N = 2$. At $N = 3$, $(N-1)/N = 2/3 > 1/2$ restores a uniform gap.
   - **Why $N = 4$ fails $D_N^* > 3/4$ (Statement 3(c)) and zero-centered $D_N > 3/4$:** Whenever $\{x\} \in [1/4, 3/4]$ — which includes $x = \sqrt{2}$ ($\{x\} \approx 0.4142$), $x = \phi$ ($\{x\} \approx 0.6180$), and $x = \sqrt{3}$ ($\{x\} \approx 0.7321$) — the exact ceiling gives $D_4^*(x; b) \le \max(3/4, \{x\}, 1 - \{x\}) = 3/4$ for **every** integer $b \ge 2$. Likewise, any trace mechanism clustering $\{b^i x\}$ ($1 \le i \le 3$) near $0 \in \mathbb{R}/\mathbb{Z}$ places at most $3$ of $4$ points near $0$, giving $D_4 \le 3/4$ unless $u_0 = \{x\}$ is simultaneously captured. Hence $N \ge 5$ is structurally sharp for zero-centered trace concentration above $3/4$.
3. **Two-Sided Circular Concentration vs. One-Sided Signed Concentration:**
   - If $\approx \alpha N$ powers satisfy $\|b^i x\| < \delta$ but alternate in sign (half in $(0, \delta)$ near $0^+$, half in $(1 - \delta, 1)$ near $1^-$), then **extreme/circular discrepancy $D_N$** combines both halves in the single circular arc $[1 - \delta, 1) \cup [0, \delta)$ (equivalently, tests the deficit on $[\delta, 1 - \delta)$) to achieve $D_N \gtrsim \alpha$.
   - By contrast, **star discrepancy $D_N^*$** cannot wrap around $0$: testing $v = \delta$ sees only the $0^+$ half ($\approx \alpha/2$), and testing $v = 1 - \delta$ sees a deficit from only the $1^-$ half ($\approx \alpha/2$). Achieving $D_N^* \gtrsim \alpha$ requires **same-side sign coherence** (all $\approx \alpha N$ powers landing on the *same* side of $\mathbb{Z}$, either all $0^+$ or all $1^-$). This makes $D_N^* > 1/2$ in Statement 2 and $D_N^* > 3/4 + 3/(16N)$ in Statement 3(c) strictly more delicate than $D_N$ bounds — provided they are stated constructively with explicit bit bounds!
4. **Definitional Ambiguity in Line 7 and Line 24:**
   - Line 7 writes: *"extreme discrepancy $D_N(x; b)$ tests arbitrary intervals $[u, v)$ (positive excess on circular arcs)"*. While $\sup_{0 \le u \le v \le 1} |N^{-1} A([u, v); N) - (v - u)|$ equals positive excess over **all** circular arcs (wrapping included), positive excess restricted to **non-wrapping** intervals $[u, v) \subset [0, 1)$ is strictly smaller (unable to merge $0^+$ and $1^-$ clusters).
   - Line 24 writes *"one-sided star discrepancy $D_N^*(x; b) > 3/4 + 3/(16N)$"*. Standard $D_N^*$ takes $|\cdot|$ on $[0, v)$ (so pure $1^-$ concentration already yields large $D_N^*$ via deficit at $v = 1 - \delta$), whereas positive-excess-only star discrepancy $\sup_v (N^{-1} A([0, v); N) - v)$ requires $0^+$ concentration specifically. Both symbols must be fixed by explicit equations.

---

## 4. What Is Genuinely Nontrivial vs. What Is Overclaimed

Evaluating the five mathematical dimensions of `C0-statements-only.md` separates genuine algebraic/algorithmic novelty from existential overclaim:

### (a) Bare Existence (`∃ b ≥ 2`) — **Overclaimed / Trivialized**
As proved in Section 2, any theorem statement whose formal conclusion is merely $\exists b \ge 2$ achieving $D_N^* > 1/2 + c/N$ or $D_N > 3/4 + c/N$ is strictly weaker than Weyl (1916) and carries superfluous quadratic/norm hypotheses.

### (b) Explicit Lucas / Mixed-Trace Constructions Under Explicit Bit Budgets — **Genuinely Nontrivial**
When $b$ is produced in closed form or from a single algebraic trace recurrence under explicit bit caps, the algebraic mechanism is genuinely nontrivial:
- **Algebraic mechanism vs. binomial explosion:** For an integer trace base $b_k = \operatorname{Tr}_{K/\mathbb{Q}}(\eta_k) = \eta_k + \bar{\eta}_k$ with totally positive unit $\eta_k > 1$ ($\bar{\eta}_k = \eta_k^{-1}$), binomial expansion of $b_k^i x = (\eta_k + \eta_k^{-1})^i x$ cancels the non-decaying constant lag $\eta_k^0$ for all **odd** exponents $i = 2m + 1$ ($\lfloor N/2 \rfloor$ indices), leaving fractional error bounded by $\sum_{j=0}^{m} \binom{2m+1}{j} \eta_k^{-(2m+1-2j)} |x - \bar{x}| \asymp \binom{i}{\lfloor i/2 \rfloor} |x - \bar{x}| \eta_k^{-1} \le 2^{i-1} |x - \bar{x}| \eta_k^{-1}$, while **even** exponents $i = 2m$ retain the non-decaying central term $\binom{2m}{m} x \bmod 1$.
- **Why Statement 1(b) ($b \le 2^N$, $D_N^* > 7/16$) is immune to generic analytic methods:** Under the hard $N$-bit cap $b \le 2^N$ ($\log_2 B = N$), the horizon $\log_2 B = N$ equals the polynomial degree $d = N - 1$ of the system $(b x, \dots, b^{N-1} x)$. Classical Weyl-differencing and Vinogradov mean-value bounds yield non-trivial exponential-sum savings only when $\log B \gg d \log d$ or $d^2$, failing completely at $B = 2^N$. By contrast, choosing a monic unit trace $\eta_k \le 2^N$ keeps $2^{i-1} \eta_k^{-1}$ exponentially small for all odd indices up to $i \le \frac{7}{8} N$ — directly collapsing $\frac{1}{2} \cdot \frac{7}{8} = \frac{7}{16}$ of all $N$ powers into a tiny one-sided neighborhood of $0$ without search. The accompanying counterexample $(x, b, N) = (1/5, 2, 4)$ ($\{2^i / 5\}_{i=0}^3 = \{0.2, 0.4, 0.8, 0.6\}$, where $D_4^* = 0.2$ and $D_4 = 0.4 \le 1/2$) cleanly documents why approximate two-gap surrogate tests cannot blindly certify $> 1/2$.
- **Rational norm $-1$ and $-2$ vs. integral units (Statements 3(b)-(c)):** Replacing an integral unit of norm $-1$ in $\mathcal{O}_K^\times$ by a *rational* element $\alpha \in K^\times$ of norm $-1$ or $-2$ strictly enlarges the covered quadratic fields:
  - In $K = \mathbb{Q}(\sqrt{34})$, $\sqrt{34} = [5; \overline{1, 4, 1, 10}]$ has even continued-fraction period $4$, so $a^2 - 34 b^2 = -1$ has **no integer solution** (fundamental unit $35 + 6\sqrt{34}$ has norm $+1$), yet $\alpha = \frac{5 + \sqrt{34}}{3}$ has $N_{K/\mathbb{Q}}(\alpha) = \frac{25 - 34}{9} = -1$.
  - In $K = \mathbb{Q}(\sqrt{219})$ ($219 = 3 \cdot 73$), $3 \mid 219$ obstructs rational norm $-1$ ($\bmod\text{-}3$ descent), and $\sqrt{219} = [14; \overline{1, 3, 1, 28}]$ has principal continued-fraction norms $(-23, +6, -23, +1)$, so $a^2 - 219 b^2 = -2$ has **no integer solution** either; yet $\alpha = \frac{13 + \sqrt{219}}{5}$ satisfies $N_{K/\mathbb{Q}}(\alpha) = \frac{169 - 219}{25} = -2$.
  Clearing these fixed rational denominators across $N$ powers (together with auxiliary steering parameters) naturally explains the $O_x(N^2 \log N)$ bit budget, provided that bit budget is part of the theorem statement.

### (c) Deterministic Polynomial-Time & Search-Free Quartic Steering — **Genuinely Nontrivial**
A purely arithmetic counting identity proves that **collapsing $i \not\equiv 0 \pmod 4$ exponents alone can never yield $D_N > 3/4$**:
$$\#\{0 \le i < N : i \not\equiv 0 \pmod 4\} = N - \left\lceil \frac{N}{4} \right\rceil = \left\lfloor \frac{3N}{4} \right\rfloor \le \frac{3}{4} N \qquad (\forall N \ge 1).$$
At $N = 5$, $i \not\equiv 0 \pmod 4$ comprises only $\{1, 2, 3\}$ — **three out of five samples ($3/5 = 0.60 < 3/4 + 1/40 = 0.775$)**; at $N = 8$, six out of eight samples ($6/8 = 0.75 < 3/4 + 1/64$). Therefore, crossing $3/4$ strictly to $3/4 + 1/(8N)$ for *all* $N \ge 5$ requires deterministically steering the non-vanishing quartic subsequence $i \equiv 0 \pmod 4$ ($\{u_0, u_4, u_8, \dots\}$) without exponential search. Executing this search-free steering in $O_x(N^2 \log N)$ bits and deterministic time $O_x(N^4 \log^2 N)$ (Statement 3(b)) is a genuine algorithmic Diophantine achievement.

### (d) Short Conjugate Autocorrelation Classification (Statement 4) — **Genuinely Nontrivial, With Two Critical Statement Defects Uncovered**

Let $K = \mathbb{Q}(\sqrt{D})$ ($D > 1$ squarefree) with Galois conjugation $z \mapsto \bar{z}$, and $A(Y) = g(Y)\bar{g}(Y^{-1}) = \sum_{\ell \in \mathbb{Z}} a_\ell Y^\ell \in K[Y, Y^{-1}]$. Then $a_{-\ell} = \bar{a}_\ell$ and $a_0 = \sum_r N_{K/\mathbb{Q}}(c_r) \in \mathbb{Q}$. While the norm-($-1$) and norm-($-2$) classification and $\bmod\text{-}7$ exclusion of $\mathbb{Q}(\sqrt{7})$ ($-1 \equiv 6$ and $-2 \equiv 5$ are both quadratic non-residues $\bmod\, 7$) are algebraically sound, **two rigorous defects appear in the wording of Statement 4**:

1. **Defect in Statement 4, Bullet 3 (line 30 — missing non-vanishing hypothesis on all 3 contiguous coefficients):**
   Line 30 states: *"3 contiguous terms cancel lag 0 and lags $+/-1$ iff $K$ has a rational element of norm $-2$ (equal outer norms)"* — omitting the word **nonzero** (unlike Bullet 1 on line 28, which specifies *"1 nonzero term"*).
   - **Counterexample if $c_1 = 0$ is permitted:** Take $K = \mathbb{Q}(\sqrt{5})$ and $g(Y) = c_0 + c_1 Y + c_2 Y^2$ with $c_0 = 1$, $c_1 = 0$, $c_2 = \frac{1 + \sqrt{5}}{2}$ ($N_{K/\mathbb{Q}}(c_2) = -1$). Then lag $0$ is $a_0 = 1 + 0 + (-1) = 0$ and lags $\pm 1$ are $a_{\pm 1} = 0$, **yet $K = \mathbb{Q}(\sqrt{5})$ admits NO rational element of norm $-2$** (reducing $u^2 - 5 v^2 = -2 w^2 \pmod 5$ gives $u^2 \equiv 3 w^2 \pmod 5$, impossible since $3$ is a non-residue $\bmod\, 5$, and $N(c_0) = 1 \ne -1 = N(c_2)$).
   - **Fix:** Explicitly require **three nonzero contiguous terms** ($c_0, c_1, c_2 \in K^\times$). Once $c_0 c_1 c_2 \ne 0$, $a_1 = c_1 \bar{c}_0 + c_2 \bar{c}_1 = 0$ implies $N(c_2) N(c_1) = N(c_1) N(c_0) \implies N(c_2) = N(c_0)$ (equal outer norms), and $a_0 = 2 N(c_0) + N(c_1) = 0 \iff N(c_1 / c_0) = -2$.

2. **Defect / Scope Hazard in Statement 4, Bullet 5 (line 32 — the $3/4$ ceiling holds ONLY under artificial reciprocity $A(Y^{-1}) = A(Y)$, NOT for general 4-term conjugate autocorrelations over real quadratic fields):**
   Line 32 states: *"Reciprocal 4-term autocorrelations have strictly positive even moments, capping formal zeros at $3/4$."*
   - Over a real quadratic field $K = \mathbb{Q}(\sqrt{D})$, conjugate autocorrelations $A(Y) = g(Y)\bar{g}(Y^{-1})$ satisfy **Galois-Hermitian symmetry** $\overline{A(Y^{-1})} = A(Y)$ ($a_{-\ell} = \bar{a}_\ell$), **not** reciprocity $A(Y^{-1}) = A(Y)$ ($a_{-\ell} = a_\ell$). Indeed, even the 2-term norm-($-1$) autocorrelation $A_1(Y) = (1+\sqrt{2})Y + (1-\sqrt{2})Y^{-1}$ is non-reciprocal and has **strictly negative** second power moment $\mu_2(A_1) = \operatorname{coeff}_{Y^0}(A_1(Y)^2) = 2 N(1+\sqrt{2}) = -2 < 0$.
   - Because $N_{K/\mathbb{Q}}(u + v\sqrt{D}) = u^2 - D v^2$ is **indefinite** on real quadratic fields, **dropping reciprocity breaks the $3/4$ formal-zero ceiling at 4 terms and reaches $7/8$**!
   - **Explicit 4-term counterexample reaching $7/8 > 3/4$ formal zeros:** Let $K = \mathbb{Q}(\sqrt{145})$ ($145 = 5 \cdot 29$ squarefree) and $\varepsilon = \frac{1 + \sqrt{145}}{12} \in K^\times$, which satisfies $N_{K/\mathbb{Q}}(\varepsilon) = \frac{1 - 145}{144} = -1$ and $\operatorname{Tr}_{K/\mathbb{Q}}(\varepsilon) = \frac{1}{6}$. Define the **4-term contiguous nonzero polynomial**
     $$G(Y) := Y^{10}(1 + \varepsilon Y)(1 + 2\varepsilon Y^2) = Y^{10} + \varepsilon Y^{11} + 2\varepsilon Y^{12} + 2\varepsilon^2 Y^{13} \in K[Y].$$
     Its conjugate autocorrelation $A(Y) = G(Y)\bar{G}(Y^{-1})$ also has **4 nonzero terms**:
     $$A(Y) = (\varepsilon Y + \bar{\varepsilon} Y^{-1})(-3 + 2\varepsilon Y^2 + 2\bar{\varepsilon} Y^{-2}) = a_3 Y^3 + a_1 Y + \bar{a}_1 Y^{-1} + \bar{a}_3 Y^{-3},$$
     with $a_3 = 2\varepsilon^2$ and $a_1 = -3\varepsilon - 2 = \frac{-9 - \sqrt{145}}{4}$. Their norms satisfy
     $$N_{K/\mathbb{Q}}(a_3) = 4 N(\varepsilon)^2 = +4, \qquad N_{K/\mathbb{Q}}(a_1) = 9(\varepsilon\bar{\varepsilon}) + 6(\varepsilon + \bar{\varepsilon}) + 4 = -9 + 1 + 4 = -4.$$
     Consequently, $\mu_1(A) = a_0 = 0$, **$\mu_2(A) = \operatorname{coeff}_{Y^0}(A(Y)^2) = 2\big(N(a_1) + N(a_3)\big) = 2(-4 + 4) = 0$**, and $\mu_3(A) = \operatorname{coeff}_{Y^0}(A(Y)^3) = 0$ (as $A(Y)$ contains only odd powers of $Y$). Because $G(Y)^j \bar{G}(Y^{-1})^{i-j}$ has $Y$-degrees in $[23j - 13i, 23j - 10i]$, which excludes $0$ whenever $j \ne i/2$ and $1 \le i \le 7$, the trace polynomial $B(Y) = G(Y) + \bar{G}(Y^{-1})$ satisfies
     $$\operatorname{coeff}_{Y^0}\!\big(B(Y)^i\big) = 0 \quad \text{for all } i \in \{1, 2, 3, 4, 5, 6, 7\} \quad \left(\frac{7}{8} > \frac{3}{4}\right).$$
   - **Implication:** Bullet 5's $3/4$ ceiling applies **only** to the restricted reciprocal sub-family $A(Y^{-1}) = A(Y)$ (where $a_\ell = \bar{a}_\ell \in \mathbb{Q} \subset \mathbb{R}$, so Parseval gives $\mu_{2s}(A) = (2\pi)^{-1} \int_0^{2\pi} A(e^{i\theta})^{2s} d\theta > 0$), **not** to general 4-term Galois-conjugate trace polynomials over real quadratic fields.

---

## 5. Comparison Against the Prior Published Mathematical Record

| Prior Literature Thread | Canonical References | Mathematical Scope & Relation to Flagship B |
| :--- | :--- | :--- |
| **Simultaneous polynomial equidistribution** | H. Weyl, *Math. Ann.* **77** (1916), 313-352; L. Kuipers & H. Niederreiter, *Uniform Distribution of Sequences* (1974), Ch. 1, §§3, 6; H. Furstenberg (1981) | Proves $(\{b x\}, \dots, \{b^{N-1} x\})_{b \ge 2}$ is uniformly distributed in $[0, 1)^{N-1}$ for every $x \notin \mathbb{Q}$. Completely trivializes bare existential statements `∃ b ≥ 2`, giving $\sup_{b \ge 2} D_N = 1$ and $\sup_{b \ge 2} D_N^* = \max((N-1)/N, \{x\}, 1 - \{x\})$, without effective bit or polynomial-time bounds. |
| **Linear simultaneous & Diophantine approximation** | J. P. G. L. Dirichlet (1842); J. Liouville (1844); L. Kronecker (1884) | Does *not* directly cluster $(b x, b^2 x, \dots) \bmod 1$: Liouville's bound $\|q x\| \gg_x q^{-1}$ prevents $b = q$ from keeping $\|q^i x\| = \|q^{i-1}(q x)\|$ small for $i \ge 2$, and $(b, b^2, \dots, b^{N-1})$ is nonlinearly coupled along the Veronese curve. 1D Kronecker/continued fractions *do* govern single-phase auxiliary steering. |
| **Quantitative simultaneous fractional parts of polynomials** | W. M. Schmidt, *Small Fractional Parts of Polynomials* (CBMS 32, AMS, 1977); R. C. Baker, *Diophantine Inequalities* (OUP, 1986), Chs. 4-5; T. D. Wooley; J. Bourgain, C. Demeter & L. Guth, *Ann. of Math.* **184** (2016), 633-682 | Provides *non-constructive, $x$-uniform* height bounds $2 \le b \le B(N, \delta)$ with $\max_{1 \le i < N} \|b^i x\| < \delta$, yielding $D_N(x; b) \ge (N-1)/N - 2\delta$. Does *not* provide deterministic $\operatorname{poly}(N)$-time construction, does *not* control one-sided signs for $D_N^*$, and fails under the strict $N$-bit cap $b \le 2^N$ of Statement 1(b). |
| **Pisot / Salem / trace powers modulo 1** | A. Thue (1912); G. H. Hardy (1919); C. Pisot, *Ann. Scuola Norm. Sup. Pisa* **7** (1938), 205-248; T. Vijayaraghavan (1940-1941); Y. Bugeaud, *Distribution Modulo One and Diophantine Approximation* (CUP, 2012), Chs. 2-3 | Classical Pisot theory fixes an *irrational* Pisot multiplier $\alpha$ ($|\bar{\alpha}| < 1$) so $\|\xi \alpha^i\| \to 0$ as $i \to \infty$. A fixed *integer* base $b \ge 2$ satisfies $\bar{b} = b$ and does not contract conjugates; Flagship B instead chooses a horizon-dependent integer trace $b(N) = \operatorname{Tr}_{K/\mathbb{Q}}(g(\eta_k))$ whose binomial expansion cancels constant-lag terms on $1/2$ or $3/4$ of exponents $0 \le i < N$. |
| **Fixed-base algebraic expansions & Subspace / linear-forms barriers** | E. Borel (1909); D. Ridout (1957); A. Baker (1966-1975); W. M. Schmidt (1970, 1980); D. H. Bailey, J. M. Borwein, R. E. Crandall & C. Pomerance (2004); B. Adamczewski & Y. Bugeaud (2007); Y. Bugeaud (2012), Chs. 4, 6, 8 | Governs *fixed* base $b \ge 2$ as $N \to \infty$ (where Borel normality $D_N(x; b) \to 0$ is conjectured and even $D_N(\sqrt{2}; 2) \le 1 - \varepsilon_0$ remains open). Flagship B operates in the opposite sparse-sample changing-radix regime $N \ll b(N)$ ($\log_2 b(N) \ge \Omega(N)$), inspecting only the first $N$ digits in an exponentially large radix $b(N)$. |
| **Recurrence zero sets** | T. Skolem (1934); K. Mahler (1935); C. Lech (1953) | Explains why constant-lag vanishing $\operatorname{coeff}_{Y^0}(B(Y)^i) = 0$ occurs along periodic residue classes of exponents ($i \equiv 1 \pmod 2$, $i \not\equiv 0 \pmod 4$, or $i \not\equiv 0 \pmod 8$). |

**Explicit Primary-Literature Verification Requirements (No Unverified Priority Claims Made):**
1. Before claiming priority on explicit changing-base discrepancy bounds via integer Lucas/mixed-trace powers $(\operatorname{Tr}(g(\eta_k)))^i x \bmod 1$, verify directly against Y. Bugeaud (*Distribution Modulo One and Diophantine Approximation*, 2012, Chs. 2, 3, 6, 8 and bibliography) and the papers of A. Dubickas and coauthors on fractional parts of powers and algebraic traces.
2. If Flagship B compares its $O_x(N^2 \log N)$ bit budget quantitatively against existential simultaneous monomial bounds $B(N, \delta)$, verify the exact $N$-dependence of the exponent and implied constant in R. C. Baker (*Diophantine Inequalities*, 1986, Chs. 4-5) and subsequent Vinogradov-mean-value / Wooley improvements rather than quoting heuristic exponents.
3. For Statement 4, check the literature on low-autocorrelation / Barker / Golay / Newman polynomials and norm forms over quadratic fields to ensure standard Galois-Hermitian Laurent autocorrelation identities are properly situated.

---

## 6. Unresolved Premises Inventory

1. **`C0-statements-only.md`, line 1 (Working Title):** *"Exceptional Radix Representations of Quadratic Irrationals"* suggests exceptional fixed-radix expansions, whereas all theorems operate in horizon-dependent radices $b(N)$ of bit-length $\Omega(N)$ to $O_x(N^2 \log N)$ (alphabet size $b(N) \gg 2^{\Omega(N)} \gg N$).
2. **`C0-statements-only.md`, lines 6-7 (Fractional-Part and Discrepancy Formulas):** $\{y\} = y - \lfloor y \rfloor \in [0, 1)$ is not explicitly specified for negative real quadratic irrationals $x < 0$; $D_N$ mixes *"arbitrary intervals $[u, v)$"* with *"positive excess on circular arcs"*; line 24 introduces *"one-sided star discrepancy $D_N^*$"* without clarifying $|\cdot|$ vs. signed positive excess.
3. **`C0-statements-only.md`, line 13 (Statement 1(a) Unbound Variable & Quantifier Scope):** `b` in `D_N(x; b)` is unbound relative to `b_k = A T_k` (must be $b = b_{k(N)} \ge 2$ with an explicit bound on $k(N)$ / bit-size of $b_{k(N)}$), and it is ambiguous whether *"all sufficiently large $N$"* governs only `> eps` or also `>= floor(N/2)/N - 1/(4N)`.
4. **`C0-statements-only.md`, line 14 (Statement 1(b) Undefined Surrogate Predicate):** *"pass a two-gap approximate surrogate test at explicit precision"* references an undefined internal test and precision parameter inside a theorem statement.
5. **`C0-statements-only.md`, line 19 (Statement 2 Hidden Hypotheses on General $x$):** The parenthetical *"zero extra hypotheses for $\sqrt{2}$ and $\phi$"* implies that **extra undisclosed hypotheses exist** for general real quadratic irrationals $x$ (either in the formal proof or in the search-free $O_x(N \log N)$-bit / Weyl-steered $-1/(8N)$ variants).
6. **`C0-statements-only.md`, line 22 (Statement 3(a) Formal vs. Paper Gap & Redundancy with 3(b)):** Marking $O_x(N^2 \log N)$ bits as a *"paper resource bound"* indicates the formal statement in 3(a) omits the bit bound (leaving a trivialized bare `∃ b ≥ 2` claim); moreover, every norm-($-1$) unit is a rational element of norm $-1$, making 3(a) logically a special case of 3(b) unless 3(a) achieves a sharper resource bound or cleaner integral formula.
7. **`C0-statements-only.md`, line 24 (Statement 3(c) Missing Resource Bounds & Undefined "post-$q$ size guard"):** Statement 3(c) states **no bit-size or runtime bound** on $b$ at all, and conditions its paper $D_N^*$ claim on *"a post-$q$ size guard"* where $q$ is never defined in the statement.
8. **`C0-statements-only.md`, lines 28-32 (Statement 4 Undefined "Moments", Missing Nonzero Guard in Bullet 3, and Overbroad $3/4$ Ceiling Cue in Bullet 5):** *"Odd moments"* vs. *"even moments"* vs. *"lag 0 and lags $\pm 1$"* are not formally defined; Bullet 3 omits `nonzero` (falsified over $\mathbb{Q}(\sqrt{5})$ when $c_1 = 0$); Bullet 5 defines neither *"reciprocal"* nor whether *"4-term"* counts terms of $g(Y)$ or $A(Y)$, risking misreading as a general 4-term ceiling over real quadratic fields (falsified over $\mathbb{Q}(\sqrt{145})$, where 4 nonzero terms reach $7/8$ formal zeros).

---

## 7. Mandatory Correction and Editorial Criteria for Flagship B

To prevent Flagship B from publishing trivialized existential claims or overbroad ceiling assertions, the manuscript and any accompanying formal theorem index must satisfy all seven criteria below:

1. **Ban Bare `∃ b ≥ 2` Theorem Predicates:** No main theorem, corollary, or abstract summary in Flagship B may state $\exists b \ge 2, \, D_N^*(x; b) > \dots$ or $\exists b \ge 2, \, D_N(x; b) > \dots$ without binding **inside the formal theorem statement itself** at least one of:
   - an explicit bit-length / height bound $2 \le b \le B_x(N)$ (e.g., $b \le 2^N$, $\log_2 b \le C_x N \log N$, or $\log_2 b \le C_x N^2 \log N$),
   - explicit membership $b = F_x(N)$ in a named closed-form trace family or deterministic algorithm running in time $O_x(N^c \log^d N)$.
   Where a formal Lean theorem proves only bare `∃ b ≥ 2` while the $O_x(N^2 \log N)$-bit polynomial-time bound lives on paper (as suggested in 3(a) and 3(c)), the text must explicitly label the bare existential formalization as a qualitative projection and credit the nontriviality strictly to the constructive resource-bounded theorem.
2. **State the Classical Weyl (1916) Supremum Up Front in Section 1:** Explicitly include the five-line Weyl polynomial equidistribution proof showing $\sup_{b \ge 2} D_N(x; b) = 1$ ($\forall N \ge 1$) and $\sup_{b \ge 2} D_N^*(x; b) = \max\big((N-1)/N, \{x\}, 1 - \{x\}\big)$ ($\forall N \ge 2$) for all $x \in \mathbb{R} \setminus \mathbb{Q}$, as well as the qualitative height-bounded context of Schmidt (1977) and R. C. Baker (1986) for $D_N$, so the reader immediately sees *why* low bit complexity, search-free deterministic polynomial time, and one-sided $D_N^*$ steering are the true mathematical problems.
3. **Revise the Title and Abstract to Specify Horizon-Dependent Radices $b = b(N)$:** Replace or qualify *"Exceptional Radix Representations of Quadratic Irrationals"* so that changing, horizon-dependent radices $b = b(N)$ with $\log_2 b(N) = \Theta_x(N)$ to $O_x(N^2 \log N)$ are unmistakable from the title onward.
4. **Give Symbolic Equations for $\{y\}$, $D_N^*$, and $D_N$:** Define $\{y\} := y - \lfloor y \rfloor \in [0, 1)$ for all $y \in \mathbb{R}$ (including $x < 0$), state $D_N^*$ and $D_N$ as explicit suprema with $|\cdot|$, note the equivalence between two-sided linear $D_N$ and positive excess over all circular arcs (including wrapping arcs), and state explicitly what *"one-sided star discrepancy"* means in Statement 3(c).
5. **Disclose All Hypotheses and Eliminate Internal Proof Jargon from Theorem Statements:**
   - In Statement 1(a), write $b = b_{k(N)} \ge 2$, specify the growth of $k(N)$, and separate the exact finite-$N$ threshold $N \ge N_0(x)$ for $\ge \lfloor N/2 \rfloor / N - 1/(4N)$ from the corollary $> \varepsilon$.
   - In Statement 1(b), either define the two-gap surrogate predicate and precision parameter self-containedly or move surrogate terminology to an algorithmic proposition separate from the pure discrepancy inequality $b \le 2^N \implies D_N^* > 7/16$.
   - In Statement 2, explicitly disclose whatever extra hypotheses distinguish general real quadratic irrationals $x$ from $\{\sqrt{2}, \phi\}$, and specify whether the *"Weyl-steered $-1/(8N)$"* variant has an effective bit bound (if non-effective, demote it to a remark since non-effective Weyl already yields $(N-1)/N - \delta$).
   - In Statement 3(c), state explicit bit-size and deterministic runtime bounds for norm-($-2$) fields, and eliminate the undefined phrase *"under a post-$q$ size guard"* (if $k$ is simply chosen sufficiently large after an internal parameter $q$, absorb that choice into the proof so the theorem statement depends only on $(x, N)$).
6. **Repair Statement 4 Bullets 3 and 5:**
   - Define the power moments $\mu_m(A) := \operatorname{coeff}_{Y^0}(A(Y)^m)$ (and lags $a_\ell := \operatorname{coeff}_{Y^\ell}(A(Y))$) explicitly.
   - In Bullet 3, require **three nonzero contiguous terms** ($c_0, c_1, c_2 \in K^\times$) to exclude the $c_1 = 0$ counterexample over $\mathbb{Q}(\sqrt{5})$.
   - In Bullet 5, define *"reciprocal"* ($A(Y^{-1}) = A(Y)$, i.e. $a_{-\ell} = a_\ell \in \mathbb{Q}$) and *"4-term"* explicitly, and add an explicit warning (illustrated e.g. by $K = \mathbb{Q}(\sqrt{145})$, where $4$ nonzero Galois-conjugate terms cancel $i = 1, \dots, 7$ to reach $7/8$) that $3/4$ is a ceiling **only** for the reciprocal sub-ansatz, not for general 4-term Galois-Hermitian trace polynomials over real quadratic fields.
7. **Complete Primary-Literature Verification Before Priority Claims:** Verify Bugeaud (2012, Chs. 2, 3, 6, 8), Dubickas's algebraic-trace/power-fractional-part papers, and R. C. Baker (1986) before asserting novelty of trace-base binomial cancellation or quoting quantitative crossovers against existential polynomial Diophantine exponents.
