# Phase 65 Wave II Referee Audit · `R2-Ex-QH-Neon`

- **Audited exchange:** `W2-Ex-QH` (Codex GPT-6.2 Sol) on branch `research/phase-65-classical-repetitions`, base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`
- **Audited targets (read-only):** [`notes/phase65/w2-ex-qh-sol.md`](w2-ex-qh-sol.md) and [`scripts/phase65_w2_ex_qh_sol.py`](../../scripts/phase65_w2_ex_qh_sol.py)
- **Referee:** Antigravity Gemini 4 Neon (xhigh) — internal cross-provider AI referee audit; **this cross-provider AI review is internal review and is not independent human peer review**.
- **Verdict:** **Revise** (targeted repair of §3.2 and the signed-run verifier checks; **Sections 1, 2, and 3.1 — including the headline unconditional $\sqrt{2}$ balanced-ternary upgrade $> 1.975422$ — survive hostile re-derivation completely**).
- **Finding counts:** **1 Critical / 0 Major / 1 Minor / 2 Nit**

---

## Executive Summary

1. **Hostile Check #1 (Section 1 — Unconditional $\sqrt{2}$ balanced-ternary bound $> 1.975422$): PASS.** Every step of the lost-cyclic-rotations argument, Q2 interval transfer, weak-limit pushforward domination $F_*\Lambda \ge 4\,dt|_{[0,1]}$, cyclic constraint (5), open/closed Portmanteau bounds (6)–(7), pointwise $p=2/3$ concavity bound (8), algebraic reduction, and exact integer radical bracket
   $$
   1.975422 < \left[6 + \frac{6}{5}\left(\sqrt[3]{2/3} + \sqrt[3]{1/6}\right)\right]^{1/3} \in (1.975422716329,\, 1.975422716330) < 1.975423
   $$
   was independently re-derived from scratch and verified airtight, along with the conditional switch-orientation bound $> 0.987711$ and the explanation of why GF-496's ordinary $\beta_3$ does not directly apply.
2. **Hostile Check #2 (Section 2 — Reflected quadratic retention `1/2` and wall-admissible spike cycles): PASS.** The sharp clean-chain column-excess retention `1/2` in (9), all four case branches of the interval inequality (10), its prefix rearrangement reproducing Q1's `reflected_carry_bound` leading terms, the wall-admissible Q1 spike cycles ($X = 16mL^2$, $S = 3L < \sqrt{X}$ and $3L < \sqrt{8/\pi}\sqrt{X/2}$, energy $\sim X/3 > (87/500)X$, sublinear $L^1$ excess $O(mL)$, $m=1$ inside $O(X^{3/5})$), H's odd-$h$ settled-system spikes, and H's genuine-convolution block model ($d=3,4$) all check out with transparent abstract-witness scoping.
3. **Hostile Check #3 (Section 3 — Cubic balanced-ternary falsification & reflected higher-degree binary transfer): PARTIAL — 1 CRITICAL BUG (`C1`) IN §3.2.**
   - **Section 3.1 (cubic mod-4/mod-2 identities and literal falsifications): PASS.** Equations (11)–(12), the $X = \pm z$ formal ambiguity ($k=1$ for $b=3$, $k=3$ for $b=2$), and the literal counterexamples for $\sqrt[3]{2}$ ($k=1$) and $\rho$ ($k=2$, plus $k=8$ with witnesses $\{5,7\}$ and $U_6 = U_2 = 0$) are independently verified exact.
   - **Section 3.2 (reflected binary all-interval bound (13)): FAILS AT LINE 181 (`C1`).** With $Z_I = \#\{U \le j < V : T_j = 0\}$ (strict equality to zero), the claimed intermediate lower bound
     $$
     \sum_{U \le j < V} T_j \ge K_d\bigl(V - U - Z_I - B - (e+1)J\bigr) - D_I^-
     $$
     in `notes/phase65/w2-ex-qh-sol.md:181` (and asserted in `scripts/phase65_w2_ex_qh_sol.py:326,456`) is **mathematically false**: it omits the penalty $-K_d N_I$ for negative preceding carries $N_I = \#\{U \le j < V : T_j < 0\}$ inside clean runs. Explicit clean-run counterexamples exist for both $d=3$ and $d=4$ (and trigger immediate failure in `verify_signed_runs` when the synthetic negative run is lengthened from 2 to 4 states). Consequently, the derived explicit constants $C_f = 674, 639, 43429$ (lines 169–171, 190; script line 306) are not proved.
   - **Clean repair:** Discarding the $e$ warm-up indices per clean run regardless of sign gives $g \mid T_j$ on every remaining clean negative carry, hence $-T_j \ge g = \frac{2}{3}K_d$ and $T_j \ge K_d - \frac{5}{2}(-T_j)$. Replacing $-D_I^-$ by $-\frac{5}{2}D_I^-$ yields an unconditionally valid local bound and proves (13) with the exact integer constants **$C_f = 998$ ($\sqrt[3]{2}$), $945$ ($\rho$), and $65{,}113$ ($\sqrt{2}+\sqrt{3}$)**, leaving the qualitative statement (13) and its conditional consequence completely intact.

---

## 1. File Fingerprints, Independent Replay, and AST Audit

### Target Fingerprints (Before and After Replay)

Both audited targets matched their expected SHA-256 digests, had pure-LF endings (`0` CR bytes, no BOM), and were byte-identical before and after replay.

| Target | Bytes | LF | CR | BOM | SHA-256 (before & after) | Expected match |
|---|---:|---:|---:|---|---|---|
| `notes/phase65/w2-ex-qh-sol.md` | 22,590 | 226 | 0 | No | `d70c2c13c5d2ffd29910d56f0577817e105b3de84ccf282fc2d675db6d9f17ca` | Exact |
| `scripts/phase65_w2_ex_qh_sol.py` | 22,323 | 491 | 0 | No | `208ddf46aa5873c243614f877b411f0a295cbb7234c2baa2b98a6ba00dc49c7b` | Exact |

### Independent Replay Results (Windows Repository Root)

| Command | Exit | Stderr | Stdout bytes | LF | CR | Stdout SHA-256 | Checks |
|---|---:|---:|---:|---:|---:|---|---:|
| `python -I -B scripts/phase65_w2_ex_qh_sol.py` | 0 | 0 B | 695 | 11 | 0 | `ebfcf58a5b351abb97dcf1012e90d2787325b32ca969271911e2086c8f0e5ae3` | 334,325 |
| `python -I -B -O scripts/phase65_w2_ex_qh_sol.py` | 0 | 0 B | 695 | 11 | 0 | `ebfcf58a5b351abb97dcf1012e90d2787325b32ca969271911e2086c8f0e5ae3` | 334,325 |

Both modes produced byte-identical pure-LF stdout (`13` AST rejection fixtures, `20,776` sorted triples, `49,279` retention edges, `30` spike profiles, `334,325` checks passed).

### Independent AST Audit of `scripts/phase65_w2_ex_qh_sol.py`

| Audit Category | Count | Details |
|---|---:|---|
| `float` literals (`ast.Constant`) | 0 | Clean |
| `complex` literals (`ast.Constant`) | 0 | Clean |
| True division (`ast.Div`) | 0 | Clean |
| Assertions (`ast.Assert`) | 0 | Clean (`require` raises `ArithmeticError`, surviving `-O`) |
| Banned names (`float`, `complex`, `math`, `cmath`, `decimal`, `Decimal`, `numpy`, `scipy`, `mpmath`) | 0 | Clean |
| Banned attributes (`float`, `complex`, `real`, `imag`, `sqrt`, `pow`, `log`, `exp`, `isclose`, `from_float`) | 0 | Clean |
| Imports | 4 | Strictly `ast`, `fractions.Fraction`, `pathlib.Path`, `sys` |

---

## 2. Hostile Mathematical Re-Derivation

### Hostile Check #1 — Section 1: Unconditional $\sqrt{2}$ Balanced-Ternary Upgrade ($> 1.975422$)

**Result: VERIFIED COMPLETE AND AIRTIGHT.**

1. **Exact triple map and range (lines 22–38):**
   - For $\sqrt{2}$, $N_0 = \lfloor \sqrt{2} + 1/2 \rfloor = 1$, so $w_0 = 1$ and $u_i = |w_i| \in \{0, 1\}$ for all $i \ge 0$ (including $i=0$).
   - From Q2 (11), on every integer interval $I = [a, b)$ with $0 \le a \le b \le n$, $R(I) = \sum_{s=a+1}^b D_s \le \sum_{0 \le j,h \le n} u_j u_h = W(n)^2$ and $W(b) \le W(n)$, giving (2): $L(I) \ge 4(b-a) - 2W(n)^2 - (W(n)+2)^2$.
   - In $L([0, n))$, the condition $k/2 < i \le k$ is equivalent to $0 \le k - i \le i - 1$ (forcing $i \ge 1$). For fixed $i$, as $k$ runs over $i, \dots, 2i-1$, the disjoint pairs $\{2(k-i)+1, 2(k-i)+2\}$ partition $\{1, 2, \dots, 2i\}$. Hence a triple $(i, j, h) \in \mathbb{Z}_{\ge 0}^3$ appears in $L([0, n))$ if and only if $1 \le j + h \le 2i$ and its uniquely determined column $k = i + \lfloor (j+h-1)/2 \rfloor$ satisfies $k < n$, with exact multiplicity $1$ (ordered in $(j, h)$).
   - Index containment: $i \le k \le n - 1$, and $j + h \le \min(2i, 2(k-i)+2) \le k + 1 \le n$, so $\max(i, j, h) \le k + 1 \le n$. Because $\nu_n = n^{-1/3}\sum_{i=0}^n u_i \delta_{i/n}$ includes $i = n$, no boundary triple (such as $(m, 2m, 0)$ at $n=2m, k=2m-1$) is missed, and $0 \le \Lambda_n \le \mu_n = \nu_n^{\otimes 3}$.
   - Displacement and support: writing $F(x,y,z) = x + (y+z)/2$, every selected triple satisfies $2x \ge y+z$ and $F(i/n, j/n, h/n) - k/n \in \{1/(2n), 1/n\}$, hence $F \le (n-1)/n + 1/n = 1$.

2. **Weak limit and interval measure domination (lines 39–62):**
   - Along a subsequence realizing finite $\ell = \liminf W(n)/n^{1/3}$, $\nu_n \rightharpoonup \nu$ on $[0, 1]$ with $\nu([0,1]) = \ell$, $\mu_n \rightharpoonup \mu = \nu^{\otimes 3}$, and $\Lambda_n \rightharpoonup \Lambda \le \mu$ with $\mathrm{supp}(\Lambda) \subset \{2x \ge y+z,\ F \le 1\}$.
   - Testing $F_*\Lambda_n$ against the discrete column measure $\sigma_n = n^{-1}\sum_{k=0}^{n-1} L(\{k\})\delta_{k/n}$ yields $|\int g\,d(F_*\Lambda_n) - \int g\,d\sigma_n| \le \omega_g(1/n)\Lambda_n([0,1]^3) \to 0$ for every $g \in C([0,1])$. Using nonnegative lower step approximations on $M$ equal subintervals $[(m-1)/M, m/M)$ with integer cuts $a_m = \lceil (m-1)n/M\rceil$, $b_m = \lceil mn/M\rceil$, the uniform error $O(W(n)^2/n) = O(n^{-1/3})$ vanishes for fixed $M$, giving $F_*\Lambda \ge 4\,dt|_{[0,1]}$ (equation (4)) without boundary continuity assumptions.
   - Cyclic counting (5): off the full diagonal $\Delta_3 = \{x=y=z\}$, summing $2x \ge y+z$, $2y \ge z+x$, $2z \ge x+y$ shows at most two cyclic rotations can satisfy the eligibility inequality; on $\Delta_3$, $\mu_n(\Delta_3) = W(n)/n = O(n^{-2/3}) \to 0$ (using $u_i \in \{0,1\}$ so $u_i^3 = u_i$). Passing to the limit gives $\Lambda + \pi_*\Lambda + \pi_*^2\Lambda \le 2\mu$.
   - Non-applicability of GF-496 $\beta_3$: verified on Sol's example $(4,3,1)$, which lands at $k=5$ ($F=6$) rather than ordinary sum $8$; coordinate dilation breaks identical factors and drops the cyclic constraint (5).

3. **Lost cyclic rotations and Portmanteau inequalities (lines 64–79):**
   - On the three pairwise disjoint, $\Delta_3$-disjoint open sets $U_1 = \{x > 2\max(y,z)\}$, $U_2 = \pi(U_1)$, $U_3 = \pi^2(U_1)$ (relatively open in $[0,1]^3$), at most one rotation is eligible. Pointwise on $\{0,\dots,n\}^3$, $\sum_{\text{cyc}} \mathbf{1}_{\Lambda_n} \le 2 + \mathbf{1}_{\Delta_3} - \mathbf{1}_{U_1\cup U_2\cup U_3}$. Integrating against $\mu_n$ and dividing by $3$ gives $\Lambda_n([0,1]^3) \le \frac{2}{3}\mu_n([0,1]^3) + \frac{W(n)}{3n} - \mu_n(U_1)$.
   - Open-set Portmanteau gives $\liminf \mu_n(U_1) \ge \mu(U_1) = \int_{[0,1]} \nu([0,x/2))^2\,d\nu(x)$ (exact even if $\nu$ has an atom at $0$, since $[0,0) = \emptyset$ and $(0,y,z) \notin U_1$). Combined with $\Lambda([0,1]^3) = (F_*\Lambda)([0,1]) \ge 4$, this proves (6).
   - For fixed $s \in (0,1]$, $\nu_n([0,s]) = W(\lfloor sn\rfloor)/n^{1/3}$ has $\liminf \ge \ell s^{1/3}$. Closed-set Portmanteau yields $\nu([0,s]) \ge \limsup \nu_n([0,s]) \ge \ell s^{1/3}$. Taking $s \uparrow x/2$ yields $\nu([0,x/2)) \ge \ell(x/2)^{1/3}$ for $x > 0$ (and $0 \ge 0$ at $x=0$). Integrating gives (7): $4 \le \frac{2}{3}\ell^3 - 2^{-2/3}\ell^2 M$ with $p = 2/3$ and $M = \int_{[0,1]} x^p\,d\nu(x)$.

4. **Pointwise moment inequality (8), tie handling, and radical verification (lines 81–106):**
   - For any $(a,b,c) \in [0,1]^3 \setminus \Delta_3$ sorted as $x \ge y \ge z \ge 0$ with $x > z$: all tie cases ($x = y > z$ has exactly $x,y$ eligible; $x > y = z$ has only $x$ eligible) match the case split with zero double-counting.
   - Case 1 (only $x$ eligible): subadditivity of $t \mapsto t^{2/3}$ gives $F_x^p \le x^p + ((y+z)/2)^p \le x^p + y^p + z^p \le C_0(x^p + y^p + z^p)$, where $C_0 = 2^{1-p}(3/2)^p / A \ge (3/2)^p > 1$ since Jensen gives $A = (2/3)^p + (1/3)^p \le 2^{1-p}$.
   - Case 2 ($x$ and $y$ eligible): $s = x+y > 0$, $u = x/s \in [1/2, 2/3]$, $t = z/s \in [0, 1/2]$. Concavity and symmetry of $u^p + (1-u)^p$ give minimum $A$ at $u = 2/3$, so $x^p + y^p + z^p \ge s^p(A + t^p)$. Meanwhile $F_x + F_y = s(3/2 + t)$, so Jensen gives $F_x^p + F_y^p \le 2^{1-p}s^p(3/2 + t)^p$. Since $(1 + 2t/3)^p \le 1 + (4/9)t$ and $(4/9)At \le (8/9)t \le t^{2/3}$ on $[0, 1]$, we get $2^{1-p}(3/2+t)^p \le C_0(A + t^p)$. (Independent numerical optimization shows $\sup \Phi/(x^p+y^p+z^p) \approx 1.32542$ at $(u,t)=(2/3,0)$, vs. $C_0 \approx 1.32726$ — within $0.14\%$ of sharp.)
   - Cyclic averaging in the finite cube cancels the factor $3$ against $\int (x^p+y^p+z^p)\,d\mu_n = 3\nu_n([0,1])^2\int x^p\,d\nu_n$, diagonal error is at most $W(n)/n \to 0$, and continuity of $F^p$ and $x^p$ gives (8): $\frac{12}{5} = 4\int_0^1 t^{2/3}\,dt \le \int F^p\,d\Lambda \le C_0\ell^2 M$.
   - Eliminating $\ell^2 M$ between (7) and (8) gives
     $$
     \ell^3 \ge 6 + \frac{18}{5 C_0 2^{2/3}} = 6 + \frac{6}{5}\cdot \frac{2 + 2^{1/3}}{3^{1/3} 2^{2/3}} = 6 + \frac{6}{5}\left(\sqrt[3]{2/3} + \sqrt[3]{1/6}\right).
     $$
   - Independent exact integer arithmetic at scale $S = 10^{18}$ confirms
     $$
     \left(\frac{1975422}{10^6}\right)^3 < 6 + \frac{6}{5}\left(\sqrt[3]{2/3} + \sqrt[3]{1/6}\right) < \left(\frac{1975423}{10^6}\right)^3,
     $$
     with cube root in $(1.975422716329, 1.975422716330)$, and half-value strictly in $(0.987711, 0.987712)$.
   - Conditional switch-orientation bound: on an eventual $0/2$ tail, $w_i = (d_{i+1}-d_i)/2$ forces strict alternation of $02$ ($w_i = +1$) and $20$ ($w_i = -1$), so each count equals $W_*(n)/2 + O(1)$ (matching Q2's $v_3(G_j)=2$ and $v_3(F_j)=2$ tail identification) and exceeds $0.987711\,n^{1/3}$ asymptotically.

---

### Hostile Check #2 — Section 2: Reflected Quadratic Retention `1/2` & Spike Obstruction

**Result: VERIFIED COMPLETE AND AIRTIGHT.**

1. **Sharp clean-chain retention (9) (lines 110–117):**
   - For $a_s = 0$ and $T_{s-1}, T_s \ge 2$, the identity $r_s = 2 + (T_{s-1}-2) + (T_{s-1}-T_s)$ makes (9) equivalent to $(r_s-2)_+ \le 2(T_{s-1}-2)$, which holds immediately since $r_s - 2 = 2(T_{s-1}-2) - (T_s - 2) \le 2(T_{s-1}-2)$ and $T_{s-1} \ge 2$.
   - Sharpness: $2 \to 4 \to 2$ has even columns $r = (0, 6)$, mass $6 = 2\cdot 2 + \frac{1}{2}\cdot 4$, attaining `1/2`. By contrast, H's positive-integer scaled map $v_j = 2v_{j-1} - 3w_j$ attains `3/4` on $1 \to 2 \to 4 \to 8 \to 1$ (mass $15g = 4(3g/2) + \frac{3}{4}(12g)$).
2. **Interval inequality (10) (lines 119–127):**
   - Putting $D_s = r_s - 2 - \frac{1}{2}(r_s-2)_+ - (T_{s-1}-T_s)$, algebraic substitution of $r_s = 2T_{s-1} - T_s + Ha_s$ yields $D_s = T_{s-1} - 2 + Ha_s$ for $r_s \le 2$ and $D_s = T_s/2 - 1 + Ha_s/2$ for $r_s \ge 2$.
   - Exhaustive edge check on $(U, V]$:
     * Clean edge from $T_{s-1} = 0$ (deep): forces $T_s = 0, r_s = 0, D_s = -2$, paid exactly by $-2G_I$.
     * Clean edge with $T_{s-1} \ge 2, T_s \ge 2$: $D_s \ge 0$ by (9).
     * Clean edge with $T_{s-1} \ge 2, T_s = 0$: $r_s = 2T_{s-1} \ge 4 \ge 2 \implies D_s = -1$; since clean runs cannot leave $0$, this occurs at most once per run, paid by $-J$.
     * Trouble-touching edge: lower wall $T_i \ge 1 - H$ (valid for all $i \ge 0$, including $T_0 = -C > -H$ by `reflected_walls`) gives $D_s \ge -(H+1)$ in both $r_s \le 2$ and $r_s \ge 2$ branches (if $s-1$ is also deep, the $-2G_I$ term only makes the RHS smaller).
   - Summing yields (10). Verified Lean anchors `trouble_sum` (`L1419`), `regular` (`L1464`), and `reflected_walls` (`L1716`) in `NormalityChecker/Phase63QuadraticOvershoot.lean` (noting `N2` below that these are module-private). Rearranging the $U=0$ prefix form reproduces $\sum_{s\le V}(r_s-2)_+ \le 2(P(V)-2V) + 4G(V) + O(\sqrt{V})$ under Q1's envelope.
3. **Wall-admissible spike cycles and scoping (lines 129–139):**
   - Q1 spike cycle $2 \to 4 \to \cdots \to 2L \to 2$ ($L = 2^h$, $m$ copies, $X = 16mL^2$): length $m(h+1) < 8mL^2 = X/2$ fits in $[X/2, X]$; columns $r_s \in \{0, 4L-2\}$ are nonnegative and even; carries $2 \le T_i \le 2L$ satisfy $-H < T_i < S = 3L$, where $3L < \sqrt{X} = 4\sqrt{m}L$ and $3L < \sqrt{8/\pi}\sqrt{X/2} = (8/\sqrt{\pi})\sqrt{m}L \approx 4.5135\sqrt{m}L$; placing $3L < X/4$ ones in $[1, X/4)$ puts all diagonals strictly below $X/2$.
   - Exact norms: carry $L^1$ deviation $m(4L - 2h - 4) = O(mL)$, column excess $m(4L-4) = O(mL)$, and squared carry energy $m(\frac{16}{3}L^2 - 16L + 4h + \frac{32}{3}) = (\frac{1}{3} - \frac{1}{L} + O(h/L^2))X$, strictly exceeding Q1 Theorem D's $(87/500)X$ for all $L \ge 8$. Setting $m = 1$ gives $L^1 = O(X^{1/2}) = o(X^{3/5})$, and setting $m \asymp L^\gamma$ ($\gamma \ge 0$) realizes peak scale $\alpha = 2/(2+\gamma) \in (0, 1]$.
   - Scoping is completely explicit and honest (line 135): these are local recurrence/wall/parity witnesses, not realized as the pair convolution of the $3L$ earlier bits.
   - H's odd-$h$ spike cycle $1 \to 2 \to \cdots \to L \to 1$ has $3 \mid (2L - 1)$ (since $h+1$ is even), even length matching the $1 \leftrightarrow 2$ cycle endpoints, squared carry deviation $\Theta(g^2 L^2)$ per peak (for $h \ge 3$ odd; see `N2`), and column excess $g(2L-4)$. H's genuine-convolution block model verifies $d^2 < (d-1)(2d-1)$ for $d=3,4$ ($9<10$, $16<21$).

---

### Hostile Check #3 — Section 3: Cubic Falsification & Reflected Binary Transfer

**Result: Section 3.1 PASSES; Section 3.2 FAILS AT LINE 181 (`C1`).**

1. **Section 3.1 (Cubic mod-4/mod-2 identities and literal counterexamples — PASS):**
   - For $y = x - 1$ ($y^3 + 3y^2 + by = 1$, $b = 3$ for $\sqrt[3]{2}$, $b = 2$ for $\rho$), $U = (1 - X^3 - 3X^2 - bX)/D = D^{-1} - D^2 N^3 - 3DN^2 - bN$. Substituting $N = T + 2E$ gives $N^2 \equiv T^2 \pmod 4$ and $N^3 \equiv T^3 + 2T^2 E \pmod 4$, yielding (11) verbatim; reducing modulo 2 via $D \equiv 1+z$, $T^2 \equiv T(z^2)$, and $D^2 T^3 \equiv X(z^2)T(z)$ yields (12) verbatim.
   - Formal ambiguity $X = \pm z$: identical parity stream $T = \sum_{k\ge 1} z^k$, while $U_1(+) - U_1(-) = -2b \equiv 2\pmod 4$ for $b=3$, and $U_3(+) - U_3(-) = -2(9b+1) = -38 \equiv 2\pmod 4$ for $b=2$.
   - Independent integer bisection through $N=96$ confirms all literal values in §3.1 and the final table:
     * $\sqrt[3]{2}$: $W_*(96) = 63$, reflected binary zero cuts $\{1\}$; $U_1 = 0$, $t_0 = 0$, no Q2 witness ($i=1$ has $t_0=0$).
     * $\rho$: $W_*(96) = 64$, reflected binary zero cuts $\emptyset$; at $k=2$, $U_2 = 0$, $t_1 = 1$, no Q2 witness ($w_2 = 0$); at $k=8$, $U_8 = 0$, $t_4 = 0$, witnesses $\{5, 7\}$ give $r = 3, 1$ with $U_6 = 0$ and $U_2 = 0$ (while $U_7 = U_3 = -1$), failing odd-pair charging.
     * $\sqrt{2}$, $\varphi$, $\sqrt{2}+\sqrt{3}$: reflected binary zero cuts $\{1,4,6,9,10\}$, $\{5,12,21\}$, $\{31,43\}$, and $W_*(96) = 66, 67$ match independently.

2. **Section 3.2 (Reflected binary all-interval bound (13) — CRITICAL FINDING `C1`):**
   - Verified correct: the three monic reflected polynomials $f(z) = (-1)^d P(m+1-z)$, the real-tail identity $T_j = \sum_{k\ge 1} 2^{-k}(r_{j+k}+L_{j+k})$, the bad-column count $B \le d S(V)^{d-1}$, the tail bounds $T_V \le A M_{d-1} Q$, $T_U \ge -A_< M_{d-1} Q$, $D_I^- \le A_<(1+M_{d-1})Q$, $\sum_{j=1}^V |L_j| \le A_< Q$ (with $M_2 = 11, M_3 = 51$), the telescoping identity (line 187), and the old-column identity $T_j = -2^j f(z_j) + \sum_{s>j} 2^{j-s} R_s^{\le j}$ (line 195, also independently spot-checked at $j \in \{0,1,5,10,20\}$ on all three higher-degree roots).
   - **CRITICAL DEFECT (`C1`) at line 181 & script lines 326, 456:**
     Line 173 defines $Z_I = \#\{U \le j < V : T_j = 0\}$. Inside a clean run $(a, b] \subset (U, V]$, preceding carries $T_j$ ($j \in [a, b)$) split into positive, zero, and **negative** carries. Line 181 counts the positive settled carries as if all non-bad, non-zero, non-warm-up indices were positive, claiming
     $$
     \sum_{U \le j < V} T_j \ge K_d\bigl(V - U - Z_I - B - (e+1)J\bigr) - D_I^-.
     $$
     In fact, each negative preceding carry $T_j < 0$ contributes $T_j = -(-T_j)_+$ instead of $+K_d$, so omitting $-K_d N_I$ (where $N_I = \#\{U \le j < V : T_j < 0\}$) produces a **strictly false inequality**:
     * **$d=3$ counterexample ($g=2, e=1, K_3=3$):** Clean run $(0,3]$ with $r_1=r_2=r_3=0$, $(T_0,T_1,T_2,T_3)=(-2,-4,-8,-16)$ gives $V-U=3, Z_I=0, B=0, J=1, D_I^-=14$, $\sum_{j=0}^2 T_j = -14$, whereas line 181 claims $\ge 3(3-2)-14 = -11$ (fails by $3$). A mixed positive-to-negative clean run $(0,4]$ with $(T_0,\dots,T_4)=(1,2,-2,-4,-8)$ and $r=(0,6,0,0)$ likewise gives $\sum_{j=0}^3 T_j = -3 < 0 = 3(4-2)-6$ (fails by $3$).
     * **$d=4$ counterexample ($g=8, e=3, K_4=12$):** Clean run $(0,5]$ with $r_j=0$, $T_j = -8\cdot 2^j$ gives $\sum_{j=0}^4 T_j = -248 < -236 = 12(5-4)-248$ (fails by $12$).
     * **Direct failure in Sol's verifier:** Extending `states` in `scripts/phase65_w2_ex_qh_sol.py:437` by two clean negative steps (`-3, -6, -12, -24`, with single bad step shifted to `j=10`) causes **6 intervals** to fail line 456 for $d=3$ (first at `(u, v) = (4, 9)`: `-42 < -39`). The original script missed this because (i) all three literal higher-degree prefixes had `clean == 0` through $96$ (making line 326 vacuously `sum(carry) >= -k*zeros - negative`), and (ii) `verify_signed_runs` had only one clean step starting at a negative carry before the bad step at index 8, shorter than `e + 1`.
   - **Verified exact repair:** In every clean run $(a, b]$, discard the first $\min(e, b-a)$ warm-up indices regardless of sign (already charged to $-eJ$). Every remaining clean-run index $j \in [a+e, b)$ satisfies $g \mid T_j$. Split $[a+e, b)$ into $R_r^+$ ($T_j > 0$, initial segment, paired with at most 1 leftover charged to $-J$, each pair $\ge 3g = 2K_d$), $R_r^0$ ($T_j = 0$, charged to $-Z_I$), and $R_r^-$ ($T_j < 0$). On $R_r^-$, divisibility gives $-T_j \ge g = \frac{2}{3}K_d$, so $T_j = -(-T_j) \ge K_d - \frac{5}{2}(-T_j)$. On bad and warm-up indices, $T_j \ge -(-T_j)_+ \ge -\frac{5}{2}(-T_j)_+$. Summing over the partition of $[U, V)$ proves
     $$
     \sum_{U \le j < V} T_j \ge K_d\bigl(V - U - Z_I - B - (e+1)J\bigr) - \frac{5}{2} D_I^-
     $$
     (independently fuzz-tested across 300,000 random signed intervals for $g=2,8$ with 0 failures). Since $M_2 + 1 = 12$ and $M_3 + 1 = 52$ are even, substituting $D_I^- \le A_<(M_{d-1}+1)Q$ yields exact integer constants
     $$
     C_f = K_d\bigl((e+2)d + e + 1\bigr) + (A + A_<)M_{d-1} + A_<\left(\frac{5}{2}(M_{d-1}+1) + 1\right),
     $$
     giving **$C_f = 998$ ($\sqrt[3]{2}$), $945$ ($\rho$), and $65{,}113$ ($\sqrt{2}+\sqrt{3}$)** (or, without using divisibility on negative steps, $-(K_d+1)D_I^-$ gives $C_f = 1{,}322;\ 1{,}251;\ 216{,}901$).

---

## 3. Evidence Labels, Scope, and Benchmark Integrity

- **Canonical evidence labels:** Strictly separated throughout (`Paper proof`, `Finite certificate`, `Conditional`, `Open`, plus cited `Kernel-verified`, `Lean-supported paper proof`, and `External input` scopes).
- **No circular discharge:** All three conditional conclusions (eventual `1`-omission for $\sqrt{2}$ switch orientations, Q1's contrary envelope + Theorem D carry cap, and sparse reflected cuts with $Z_{(0,N]} = o(N)$) remain explicitly labeled `Conditional`, with zero circular discharge back into unconditional claims.
- **Benchmarks untouched:** `git diff --stat` is empty; permanent roster statuses for `BC-01`, `BC-04`, `BC-05`, `BC-06`, and `BC-07` in `docs/benchmarks/classical-constants.toml` remain `open` and unmodified.
- **Peer-review disclaimer:** Explicitly stated in `notes/phase65/w2-ex-qh-sol.md:202` that cross-model review is internal review and not independent human peer review.

---

## 4. Structured Findings Table

| ID | Severity | Locator | Summary | Actionable Fix |
|---|---|---|---|---|
| `C1` | **Critical** | `notes/phase65/w2-ex-qh-sol.md:169-171,181,190`; `scripts/phase65_w2_ex_qh_sol.py:306,326,456` | False local inequality $\sum_{U\le j<V} T_j \ge K_d(V-U-Z_I-B-(e+1)J) - D_I^-$ omits the negative-carry count loss $-K_d N_I$ when $Z_I = \#\{T_j=0\}$ (explicit counterexamples for $d=3,4$), leaving the stated explicit constants $C_f = 674, 639, 43429$ unproved and encoding a false assertion in script lines 326 and 456. | Discard $e$ warm-up indices per clean run regardless of sign; use $g \mid T_j \implies -T_j \ge g = \frac{2}{3}K_d$ on settled negative carries to replace $-D_I^-$ by $-\frac{5}{2}D_I^-$ (note line 181, script lines 326 & 456 using exact integer multiplication by 2). Update $C_f$ formula (line 190, script line 306) to $K_d((e+2)d+e+1) + (A+A_<)M_{d-1} + A_<(\frac{5}{2}(M_{d-1}+1)+1)$ and table values (lines 169–171) to `998`, `945`, `65113`. Re-run both replay modes and update §4 hashes. |
| `M1` | **Minor** | `scripts/phase65_w2_ex_qh_sol.py:435-457`; `notes/phase65/w2-ex-qh-sol.md:204` | `verify_signed_runs` pre-multiplies every carry by $g$ (never exercising $e$-step mod-$g$ warm-up from an unsettled carry $T_a \not\equiv 0 \pmod g$) and includes only a 2-state negative run (`-3, -6`) with 1 clean step before a bad step (masking `C1`). | After applying the `C1` fix, extend `verify_signed_runs` with (i) clean negative runs of length $\ge e+3$ for both $g=2,8$, (ii) positive-to-negative clean transitions, and (iii) unsettled warm-up starts $T_a \not\equiv 0 \pmod g$ (e.g., $T_a = \pm 1$). |
| `N1` | **Nit** | `notes/phase65/w2-ex-qh-sol.md:198` | Link `[Signed carry theorem](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L87)` targets a blank line (line 87) rather than Theorem B (`#L88`) or Theorem D (`#L97`). | Point the anchor to `#L88` or `#L97`. |
| `N2` | **Nit** | `notes/phase65/w2-ex-qh-sol.md:22,119,137,202` | Minor precision polishes: (i) line 22 `I=[a,b)\subset[0,n), with b\le n also allowed` is redundant since $[a,n)\subset[0,n)$; (ii) line 137 `take h odd` degenerates at $h=1$ ($L=2$ gives zero deviation/excess) and should read `odd h \ge 3`; (iii) lines 119/202 may note (as Q1 does) that `reflected_walls`, `regular`, and `trouble_sum` are module-private kernel-checked lemmas inside `Phase63QuadraticOvershoot.lean`. | Tighten the three phrases during the `C1` revision pass. |

---

## 5. Verdict

**Verdict: `Revise` (`1 Critical / 0 Major / 1 Minor / 2 Nit`).**

- **What is already publication-ready inside this exchange:**
  - **Section 1** — the unconditional $\sqrt{2}$ balanced-ternary upgrade $\liminf_{n\to\infty} W_*(n)/n^{1/3} \ge \bigl[6 + \frac{6}{5}(\sqrt[3]{2/3} + \sqrt[3]{1/6})\bigr]^{1/3} > 1.975422$ (and conditional switch bound $> 0.987711$) — **fully survives hostile auditing**.
  - **Section 2** — reflected quadratic clean-chain retention `1/2`, interval bound (10), and wall-admissible $L^2$-vs-$L^1$ spike cycles — **fully survives hostile auditing**.
  - **Section 3.1** — cubic mod-4/mod-2 identities and literal $\sqrt[3]{2}, \rho$ falsifications — **fully survives hostile auditing**.
- **What blocks acceptance until revised:** `C1` (and companion test strengthening `M1`) in Section 3.2 and `scripts/phase65_w2_ex_qh_sol.py`. The required fix is self-contained, preserves Theorem (13) in full with exact integer constants `998, 945, 65113`, and will require a fresh dual-mode replay receipt in §4.
