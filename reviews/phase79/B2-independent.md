# Phase 79 · Package B2 · Blind Independent Adversarial Derivation and Audit

*Wave 1 independent review artifact, written before inspecting any Package B builder output. Reviewed base commit `465e90843362190854bb282c257bd6ea241ce7fe` (dispatch snapshot). Exclusive write path: `reviews/phase79/B2-independent.md`. Cross-model review is not independent human peer review. Finite exact-integer replays reported below are finite certificates only and do not by themselves establish infinite claims.*

---

## 0. Executive Summary and Subclaim Verdicts

At dispatch (`465e90843362190854bb282c257bd6ea241ce7fe`), B2 in `docs/phase79-q79.md` (§"B2 · Hiding corrections in terminating coefficients", lines 40–84) proposes an explicit rapid-decay sequence $(\gamma_k)_{k \ge 1}$ with $0 < \gamma_{k+1} \le 3^{-2k}\gamma_k$ and $\gamma_k / 3^{-k^2} \to 1$ whose binary subsum set $C_\gamma$ refutes Q79 (`notes/phase78/Partitions/README.md` §13, lines 379–385), including its concrete rapid-decay subcase $g(k) = 2k$, and forces counting cost $\Omega(\log\log X)$ for any selector $D \subseteq \mathcal{O}$ serving $C_\gamma$.

**Overall Verdict on B2: MATHEMATICALLY SOUND (`Paper proof` once written out in full with the boundary clarifications below; status at dispatch is `Open`, with finite checks at `Finite certificate`).** No faulty mathematical implication was found in the B2 construction or its stronger $\Omega(\log\log X)$ cost deduction. However, an adversarial reconstruction uncovers several non-trivial sign, parity, endpoint, and quantifier subtleties that a rigorous proof and any Wave 3 Lean formalization (`NormalityChecker/Phase79GridRuns.lean`) must handle explicitly rather than gloss over:

1. **Always-negative value vs. three-way sign split of the grid error:** For every nonempty $D \subseteq \mathcal{O}$, the difference $z = y_D - U(D)$ is strictly negative ($z < 0$) and the integer grid numerator $r_N$ is strictly negative ($r_N < 0$) once $D \cap [1, N] \ne \varnothing$. Meanwhile, the residual grid error $\eta_N = (y_D - U(D)) - r_N 3^{-A}$ takes **all three signs** across genuine admissible selectors: $\eta_N = 0$ for $D = \varnothing$, **strictly positive** $\eta_N > 0$ for $D = \{3\}$ (driven entirely by repeated encodings of $m = 3$ at later scales $N' \ge B$, since $e_{N,3} = 0$), and **strictly negative** $\eta_N < 0$ for $D = \{5\}$ (where $e_{16,5} = \frac{4}{5} \cdot 3^{-4096}$ dominates the later-scale tail $< 3^{1 - 4096^2}$). Any proof assuming a common sign for $\eta_N$ or assuming $y_D - U(D) \ge 0$ would be invalid.
2. **Parity elimination of modified $\to$ modified adjacent ratios:** Because $N_j = 16^{3^{j-1}}$ is even and every $m \in \mathcal{O}$ is odd, every modified slot $k = N_j + m - 1$ is **even** ($k \in \{N_j, N_j + 2, \dots, 2N_j - 2\}$; slot $2N_j - 1$ is odd and unmodified). Thus two consecutive indices $k, k+1$ are never both modified, though the envelope bound $\gamma_{k+1}/\gamma_k < \frac{2}{3}\cdot 3^{-2k} < 3^{-2k}$ also holds without using parity.
3. **Admissibility-free empty-scale cancellation (crucial for the $\Omega(\log\log X)$ bound):** The empty-scale bound $|y_D - U(D) - r_N 3^{-A}| \le (N + 2) 3^{-B}$ does **not** use $1 \notin D$ or $d_D(N) \le L(N)$; it holds for **every** subset $D \subseteq \mathcal{O}$ satisfying $D \cap (N_j, N_{j+1}] = \varnothing$ (charging $\#(D \cap [1, N]) \le N/2$ rounding errors, and noting $m = 1$ at scale $N_{j+1} = B$ sits at slot $k' = B$, already covered by $\sum_{k \ge B} \gamma_k < 3^{1 - B^2} < 3^{-B}$). That independence from $d_D \le L$ is essential when deducing the unrestricted $\Omega(\log\log X)$ cost lower bound, where $d_D(N_j)$ is no longer bounded above by $L(N_j)$.
4. **Mandatory selector dependence of the additive constant $C_D$:** In $d_D(X) > \frac{\ln\ln X}{\ln 3} - C_D$, the additive constant $C_D$ **must** depend on $D$: deleting an arbitrary finite prefix $D \cap [1, M]$ from a normalizing selector shifts $U(D)$ by a rational number, which preserves base-$3$ normality (`notes/phase75/Results.md` Lemma 2(1)) while forcing $d_{D \setminus [1, M]}(M) = 0$.

| Subclaim | Source Location | Verdict | First Faulty Implication | Proof / Counterexample Status | Smallest Defensible Sharpening | Remaining Obligations (Wave 2/3) |
| --- | --- | --- | --- | --- | --- | --- |
| **B2.0** · Quantifier order & conventions | `docs/phase79-q79.md` 9–24; `notes/phase78/Partitions/README.md` 379–382; `Basic.lean` 15–26 | **SOUND** | None | Exact negation $\exists C_\gamma\,\forall D\,\exists y_D \in C_\gamma$; `Int.fract (3^n * z)` matches negative reals and terminating $0$-tails | State explicitly that $y_D$ is fixed once per $D$ (independent of scale $j$) and $1 \notin D$ follows from $d_D(1) \le L(1) = 0$ | Builder note must align simple normality failure with `NormalityChecker.Basic.NormalIn` ($k=1, m=1$) |
| **B2.1** · Disjoint blocks & termination places | `docs/phase79-q79.md` 46–56 | **SOUND** | None | Proved for all $j \ge 1$; $2N_j - 1 < N_j^3 = N_{j+1}$ and $k^2 < 4N_j^2 < 5N_j^2 < N_j^3$ | Clarify "next selected group starts at index $B$": slot block $j+1$ begins at $B$, while for $1 \notin D$ selected slots satisfy $k' \ge B+2$ (or $\ge B^3$ if $D \cap [1,B]=\varnothing$); all give $k'^2 \ge B^2$ | Include $m=1$ ($\delta_{N,1}=0$) in $(\gamma_k)$ so unrestricted $D \subseteq \mathcal{O}$ works verbatim |
| **B2.2** · Adjacent ratios & asymptotic ratio | `docs/phase79-q79.md` 20–23, 57 | **SOUND** | None | Proved across all transitions: $0 < \gamma_{k+1} < \frac{2}{3} 3^{-2k}\gamma_k \le 3^{-2k}\gamma_k$ and $1 \le \gamma_k / 3^{-k^2} \le 1 + 3^{-k^2/4} \to 1$ | Note modified slots are always even, so mod $\to$ mod never occurs (envelope still $< \frac{2}{3} 3^{-2k}$) | Verify builder checks $k=1$, block entry $N_j-1 \to N_j$, internal parity transitions, and block exit $2N_j-2 \to 2N_j-1 \to 2N_j$ |
| **B2.3** · Compactness & $\overline{\dim}_B(C_\gamma) = 0$ | `docs/phase79-q79.md` 58 | **SOUND** | None | Proved for all continuous scales $\varepsilon \in (0, 1/3)$ including all unused/gap slots | Bound tail by $\frac{9}{8}\gamma_{K+1} < 3^{-(n+4)} \le \varepsilon$ with $n = \lceil \log_3(1/\varepsilon)\rceil$, $K = \lceil\sqrt{n}\rceil$, avoiding discrete-to-continuous gaps | None beyond clean exposition |
| **B2.4** · Empty intervals $(N_j, N_{j+1}]$ & tower bound | `docs/phase79-q79.md` 62–65 | **SOUND** | None | Proved for empty, finite, and infinite admissible $D$ via $T_{r-1} > 4 \cdot 3^{2^r}$ ($r \ge 6$), giving $L(N_{J+1}) \le \max(6, \lceil \log_2 J \rceil) = o(J)$ | Keep right-closed $(N_j, N_{j+1}]$ so intervals partition $(N_1, \infty)$ and omitted indices satisfy $m \ge B + 1$ | Supply explicit induction against $T_0=1, T_{j+1}=2^{T_j}$ (no asymptotic handwaving) |
| **B2.5** · Empty-scale cancellation & repeated encodings | `docs/phase79-q79.md` 68–79 | **SOUND** | None | Proved with all later repeated encodings $\gamma_{N_r + m - 1}$ ($r > j$) included: $-\left(\frac{N}{2} + 1\right)3^{-B} < \eta_N < 3^{1-B^2} < 3^{-B}$ | Do not invoke $d_D(N) \le L(N)$ in the cancellation bound; use $\#F \le N/2$ so the lemma applies to unrestricted $D \subseteq \mathcal{O}$ | Formalize finite grid-approximation / perturbation bound in Lean if prioritized in Wave 3 |
| **B2.6** · Digit-run deduction & non-simple-normality | `docs/phase79-q79.md` 81–82 | **SOUND** | None | Proved via $\{3^{p-1}z\} = \{3^s w\}$ for $w = 0$, $w > 0$ (all $0$s), and $w < 0$ (all $2$s); $\mathrm{freq}_1(B_j-h_j) \le A_j/(B_j-h_j) \to 0$ | Use fractional-part reduction modulo $1$ rather than sign-case digit subtraction on $z < 0$; prove $B-h$ threshold is sharp | Prime candidate for `NormalityChecker/Phase79GridRuns.lean` |
| **B2.7** · Stronger cost bound $\Omega(\log\log X)$ | `docs/phase79-q79.md` 83; `docs/phase79-dispatch.md` 83, 88 | **SOUND** | None | Proved: $d_D(X) \ge \lfloor \log_3 \log_{16} X \rfloor + 1 - j_0(D) > \frac{\ln\ln X}{\ln 3} - C_D$ for all $X \ge 16$ (even if $1 \in D$) | State exact base $\ln 3$ (i.e. $\log_3 \ln X$), prove $C_D$ cannot be uniform, and state lower bound only (no unproved matching upper bound; none for $x=0$) | Keep strictly separate from LS-14 (single point $x_*$, cost $L(X) - C_D$) and $\{0\}$ (cost $\le L(X)$ by LS-12) |

---

## 1. Reconstructed Statements, Quantifier Order, and Radix Conventions

### 1.1 Exact setup and admissibility
Let $\mathcal{O} = \{2n + 1 : n \in \mathbb{N}\} = \{1, 3, 5, \dots\}$ be the positive odd integers. For $m \in \mathcal{O}$, put
$$a_m = \frac{2}{m \cdot 3^m}, \qquad U(D) = \sum_{m \in D} a_m \quad (D \subseteq \mathcal{O}),$$
so $U(\varnothing) = 0$ and $U(\mathcal{O}) = \ln 2$. Define the binary tower $T_0 = 1$, $T_{j+1} = 2^{T_j}$ ($j \ge 0$), so $T_0 = 1$, $T_1 = 2$, $T_2 = 4$, $T_3 = 16$, $T_4 = 65536$, $T_5 = 2^{65536}$. For real $X \ge 1$, define
$$L(X) = \min\{j \in \mathbb{N} : X \le T_j\}, \qquad d_D(X) = \#(D \cap [1, X]).$$
A selector $D \subseteq \mathcal{O}$ is **admissible** if
$$\forall X \in [1, \infty),\qquad d_D(X) \le L(X).$$
Because $L(1) = 0$ (since $1 \le T_0 = 1$), admissibility at $X = 1$ forces $d_D(1) = 0$, hence **$1 \notin D$**. (By contrast, the all-thin partition problem in `notes/phase78/Partitions/README.md` §1 uses $\max(1, L(X))$ to permit $1$ in a partition class.) Since $L$ is nondecreasing on $[1, \infty)$ and $d_D$ is a right-continuous step function jumping only at elements of $D$, admissibility is equivalent to $\forall m \in D,\ d_D(m) \le L(m)$. At the initial scale $N_1 = 16$, we have $L(1) = 0$, $L(3) = 2$, and $L(5) = L(7) = L(9) = L(11) = L(13) = L(15) = 3$, so a subset $F \subseteq \mathcal{O} \cap [1, 16]$ is the restriction $D \cap [1, 16]$ of an admissible selector if and only if $1 \notin F$ and $\#F \le 3$ (giving $\binom{7}{0} + \binom{7}{1} + \binom{7}{2} + \binom{7}{3} = 64$ admissible restrictions out of $2^8 = 256$ unrestricted subsets).

### 1.2 Exact quantifier order of Q79 and its negation
From `notes/phase78/Partitions/README.md` §13 (lines 379–382) and `docs/phase79-q79.md` (lines 17–24):
- **Q79 (general form):**
  $$\forall C \subset \mathbb{R}\ (\text{compact, } \overline{\dim}_B(C) = 0),\quad \exists D \subseteq \mathcal{O}\ (\text{admissible}),\quad \forall y \in C,\quad y - U(D)\text{ is normal in base }3.$$
- **Q79 (rapid-decay subcase $g(k) = 2k$):**
  $$\forall (\gamma_k)_{k \ge 1}\ \bigl(\forall k \ge 1,\ 0 < \gamma_{k+1} \le 3^{-2k}\gamma_k\bigr),\quad \exists D \subseteq \mathcal{O}\ (\text{admissible}),\quad \forall y \in C_\gamma,\quad y - U(D)\text{ is normal in base }3,$$
  where $C_\gamma = \left\{\sum_{k=1}^\infty s_k \gamma_k : (s_k)_{k \ge 1} \in \{0, 1\}^{\mathbb{N}_{>0}}\right\}$.
- **Required refutation quantifier order (established by B2):**
  $$\exists (\gamma_k)_{k \ge 1}\ \bigl(\forall k \ge 1,\ 0 < \gamma_{k+1} \le 3^{-2k}\gamma_k \text{ and } \lim_{k \to \infty} 3^{k^2}\gamma_k = 1\bigr)$$
  (fixing $C_\gamma$ once before $D$, with $C_\gamma$ compact and $\overline{\dim}_B(C_\gamma) = 0$) such that
  $$\forall D \subseteq \mathcal{O}\ (\text{admissible}),\quad \exists y_D \in C_\gamma,\quad y_D - U(D)\text{ is not simply normal in base }3.$$
  Crucially, $C_\gamma$ does not depend on $D$ (respecting [BA-309](../../docs/barriers.md#ba-309)), while $y_D \in C_\gamma$ is a **single point** depending on $D$ alone—not on the scale $j$—that simultaneously produces long digit-$1$-free runs at infinitely many scales.

### 1.3 Fractional-part radix convention for negative numbers and terminating endpoints
In `NormalityChecker/Basic.lean` (lines 15–26), base-$b$ normality of any real $z \in \mathbb{R}$ (positive, zero, or negative) is defined via
$$\mathrm{shift}(b, z, n) = \{b^n z\} = b^n z - \lfloor b^n z \rfloor \in [0, 1),$$
requiring for every word length $k \ge 1$ and word $0 \le m < b^k$ that the proportion of $0 \le i < M$ with $\{b^i z\} \in [m b^{-k}, (m+1)b^{-k})$ converge to $b^{-k}$ as $M \to \infty$. Simple normality in base $3$ (`OrderNormal 3 1 z`) is the $k = 1$ specialization: for each $d \in \{0, 1, 2\}$, the proportion of $0 \le i < M$ with $d_{i+1}(z) := \lfloor 3 \{3^i z\} \rfloor = d$ converges to $1/3$.

**Lemma 1.1 (Consistency with negative reals and terminating $0$-expansions).** *For every $z \in \mathbb{R}$, $\{z\} = z - \lfloor z \rfloor \in [0, 1)$ has a unique ternary expansion $\{z\} = \sum_{p=1}^\infty d_p 3^{-p}$ with $d_p \in \{0, 1, 2\}$ not eventually equal to $2$ (hence ending in all $0$s whenever $z \in 3^{-M}\mathbb{Z}$), and for every place $p \ge 1$,*
$$d_p = \lfloor 3 \{3^{p-1} z\} \rfloor, \qquad\text{so}\qquad d_p = 1 \iff \{3^{p-1} z\} \in [1/3, 2/3).$$

*Proof.* Since $3^{p-1} z - 3^{p-1}\{z\} = 3^{p-1}\lfloor z \rfloor \in \mathbb{Z}$, we have $\{3^{p-1} z\} = \{3^{p-1}\{z\}\}$. Writing $3^{p-1}\{z\} = \sum_{q=1}^{p-1} d_q 3^{p-1-q} + t_{p-1}$ with $t_{p-1} = \sum_{q=p}^\infty d_q 3^{p-1-q}$, the condition that $(d_q)_{q \ge p}$ is not identically $2$ gives $0 \le t_{p-1} < \sum_{q=p}^\infty 2 \cdot 3^{p-1-q} = 1$. Hence $\{3^{p-1}z\} = t_{p-1} = \frac{d_p + t_p}{3}$ with $0 \le t_p < 1$ for the same reason, so $\lfloor 3\{3^{p-1}z\}\rfloor = \lfloor d_p + t_p \rfloor = d_p$. $\square$

---

## 2. Independent Derivation and Stress Test of B2

### 2.1 Scale geometry, slot disjointness, and termination places (Audit Item 1)
Define $N_1 = 16$ and $N_{j+1} = N_j^3$ for $j \ge 1$, so $N_j = 16^{3^{j-1}} = 2^{4 \cdot 3^{j-1}}$. For each scale $j \ge 1$, write $N = N_j$, $A = A_j = 5N^2$, and $B = B_j = N^3 = N_{j+1}$. For each odd $m \in \mathcal{O}$ with $1 \le m \le N$, assign the slot index $k = N + m - 1$ and define
$$\delta_{N,m} = 3^{-B} \left\lfloor 3^{B-A} \{3^A a_m\} \right\rfloor, \qquad \gamma_k = 3^{-k^2} + \delta_{N,m}.$$
For all other $k \ge 1$, set $\gamma_k = 3^{-k^2}$. Clearly no step references $D$.

**Proposition 2.1 (Block disjointness, place separation, and termination).**
1. *Well-definedness and parity:* For every $j \ge 1$, $N_j \ge 16$, so $2N_j - 1 < 2N_j < N_j^3 = N_{j+1}$. Hence the intervals $[N_j, 2N_j - 1]$ ($j \ge 1$) are strictly increasing and pairwise disjoint, and $(j, m) \mapsto N_j + m - 1$ is injective. Moreover, since $N_j = 16^{3^{j-1}}$ is even and $m \in \mathcal{O}$ is odd, every modified index $k = N_j + m - 1$ is **even** and satisfies $N_j \le k \le 2N_j - 2$. (In particular, $1 \le k \le 15$, all odd $k \in [N_j, 2N_j - 1]$, and all gap indices $2N_j \le k \le N_{j+1} - 1$ are unmodified.)
2. *Scale inequalities:* For every $j \ge 1$ and $k \in [N_j, 2N_j - 1]$ ($N = N_j \ge 16$),
   $$k^2 \le (2N - 1)^2 = 4N^2 - 4N + 1 < 4N^2 < A = 5N^2 < B = N^3,$$
   where $5N^2 < N^3$ holds because $N \ge 16 > 5$ ($B - A = N^2(N - 5) \ge 2816$).
3. *Current termination by $B$:* Writing $M_{N,m} = \lfloor 3^{B-A}\{3^A a_m\}\rfloor \in \mathbb{Z}$, since $0 \le \{3^A a_m\} < 1$ we have $0 \le M_{N,m} \le 3^{B-A} - 1$, so $0 \le \delta_{N,m} \le 3^{-A} - 3^{-B} < 3^{-A}$. Because $k^2 < A < B$, $3^B \gamma_k = 3^{B - k^2} + M_{N,m} \in \mathbb{Z}$, so $\gamma_k$ terminates by ternary place $B$.
4. *Earlier termination by $A$:* For every earlier scale $r \le j - 1$, every modified $\gamma_k$ in $[N_r, 2N_r - 1]$ satisfies $3^{B_r} \gamma_k \in \mathbb{Z}$ with $B_r = N_{r+1} \le N_j = N < 5N^2 = A$, hence $3^A \gamma_k = 3^{A - B_r}(3^{B_r}\gamma_k) \in \mathbb{Z}$. Likewise every unmodified $\gamma_k = 3^{-k^2}$ with $k < 2N$ has $k^2 < 4N^2 < A$, so $3^A \gamma_k \in \mathbb{Z}$.
5. *Future leading places:* Scale $j + 1$ has $N_{j+1} = B$, so its slot block $[B, 2B - 1]$ begins at index $k' = B$ (corresponding to $m = 1$). Every slot $k'$ in any group $r \ge j + 1$ satisfies $k' \ge B$ (and $k' \ge B + 2$ whenever $1 \notin D$; if $D \cap [1, B] = \varnothing$, no slot is selected in group $j + 1$ and the next selected slot has $k' \ge N_{j+2} = B^3$). In all cases, its leading term $3^{-k'^2}$ lies at place $k'^2 \ge B^2$, and its correction $\delta_{N_r, m} < 3^{-5 N_r^2} \le 3^{-5 B^2}$. $\square$

### 2.2 Adjacent ratios across all four transition classes and $\gamma_k / 3^{-k^2} \to 1$ (Audit Item 2)

**Proposition 2.2 (Ratio and asymptotic bounds).** *For every $k \ge 1$,*
$$0 < \gamma_{k+1} < \frac{2}{3} \cdot 3^{-2k} \gamma_k < 3^{-2k} \gamma_k, \qquad\text{and}\qquad \lim_{k \to \infty} \frac{\gamma_k}{3^{-k^2}} = 1.$$

*Proof.* First bound $\gamma_k$ individually:
- If $k$ is unmodified, $\gamma_k = 3^{-k^2} > 0$.
- If $k = N_j + m - 1 \in [N_j, 2N_j - 2]$ is modified at scale $N = N_j \ge 16$, then $A - k^2 \ge 5N^2 - (2N - 2)^2 = N^2 + 8N - 4 \ge 380 > N^2 \ge 256$, and $0 \le \delta_{N,m} < 3^{-A}$. Hence
  $$3^{-k^2} \le \gamma_k = 3^{-k^2} + \delta_{N,m} < 3^{-k^2}\bigl(1 + 3^{-(A - k^2)}\bigr) < \bigl(1 + 3^{-N^2}\bigr) 3^{-k^2} < 2 \cdot 3^{-k^2}.$$
  Since $k < 2N$ implies $N > k/2$, we have $1 \le \gamma_k / 3^{-k^2} \le 1 + 3^{-k^2/4}$ for **every** $k \ge 1$ (modified or unmodified), proving $\gamma_k / 3^{-k^2} \to 1$ as $k \to \infty$.

Now check all four potential transition types from $k$ to $k + 1$ ($k \ge 1$), using $(k + 1)^2 - k^2 = 2k + 1$:
1. **Unmodified $\to$ Unmodified** (e.g. $1 \le k \le 14$, including $k = 1 \to 2$ where $\gamma_2/\gamma_1 = 3^{-3} < 3^{-2}$; block exit $k = 2N_j - 1 \to 2N_j$, such as $k = 31 \to 32$ since $31 = 16 + 16 - 1$ has even $m = 16$ and is unmodified; and all gap transitions $2N_j \le k \le N_{j+1} - 2$):
   $$\frac{\gamma_{k+1}}{\gamma_k} = \frac{3^{-(k+1)^2}}{3^{-k^2}} = 3^{-2k-1} = \frac{1}{3}\cdot 3^{-2k} < 3^{-2k}.$$
2. **Unmodified $\to$ Modified** (block entry $k = N_j - 1 \to N_j$ such as $k = 15 \to 16$, where in fact $\delta_{N_j, 1} = 0$ because $3^A a_1 = 2 \cdot 3^{A-1} \in \mathbb{Z}$; and internal odd-to-even transitions $k = N_j + m - 2 \to N_j + m - 1$ for odd $m \in [3, N_j - 1]$, such as $k = 19 \to 20$ at $m = 5$ where $\delta_{16,5} > 0$):
   $$\frac{\gamma_{k+1}}{\gamma_k} = \frac{3^{-(k+1)^2} + \delta_{N_j, m}}{3^{-k^2}} < \bigl(1 + 3^{-N_j^2}\bigr) 3^{-2k-1} \le \bigl(1 + 3^{-256}\bigr)\frac{1}{3}\cdot 3^{-2k} < \frac{2}{3}\cdot 3^{-2k} < 3^{-2k}.$$
3. **Modified $\to$ Modified:** By Proposition 2.1(1), every modified index $k$ is even, whereas $k$ and $k + 1$ have opposite parity; hence **no modified $\to$ modified transition exists** for any $k \ge 1$. Even without parity, the universal envelope $3^{-r^2} \le \gamma_r < 2 \cdot 3^{-r^2}$ gives $\gamma_{k+1}/\gamma_k < \frac{2 \cdot 3^{-(k+1)^2}}{3^{-k^2}} = \frac{2}{3}\cdot 3^{-2k} < 3^{-2k}$.
4. **Modified $\to$ Unmodified** ($k = N_j + m - 1 \to N_j + m$ for odd $m \in [1, N_j - 1]$, including the last modified slot of each block $k = 2N_j - 2 \to 2N_j - 1$, such as $k = 30 \to 31$):
   $$\frac{\gamma_{k+1}}{\gamma_k} = \frac{3^{-(k+1)^2}}{3^{-k^2} + \delta_{N_j, m}} \le \frac{3^{-(k+1)^2}}{3^{-k^2}} = 3^{-2k-1} < 3^{-2k}. \quad \square$$

### 2.3 Compactness and zero upper box dimension of $C_\gamma$ (Audit Item 3)

**Proposition 2.3.** *The full binary image $C_\gamma = \left\{\sum_{k=1}^\infty s_k \gamma_k : s \in \{0, 1\}^{\mathbb{N}_{>0}}\right\}$ (including arbitrary bits on all unused and gap slots) is compact and satisfies $\overline{\dim}_B(C_\gamma) = 0$.*

*Proof.* Endow $\Omega = \{0, 1\}^{\mathbb{N}_{>0}}$ with the compact product topology. Since $|s_k \gamma_k| \le \gamma_k < 2 \cdot 3^{-k^2}$ and $\sum_{k=1}^\infty 2 \cdot 3^{-k^2} < \infty$, the map $\Phi(s) = \sum_{k=1}^\infty s_k \gamma_k$ is a uniform limit of continuous finite partial sums on $\Omega$, hence continuous; therefore $C_\gamma = \Phi(\Omega)$ is compact.

For upper box dimension, let $\varepsilon \in (0, 1/3)$ be **any** real scale (not restricted to powers of $3$), and put $n = \lceil \log_3(1/\varepsilon) \rceil \ge 2$, so $3^{-n} \le \varepsilon < 3^{-(n-1)}$. Set $K = \lceil \sqrt{n} \rceil \ge 2$, so $K^2 \ge n$ and $(K + 1)^2 = K^2 + 2K + 1 \ge n + 5$. Using $\gamma_{k+1} \le 3^{-2k}\gamma_k \le \frac{1}{9}\gamma_k$ for all $k \ge 1$ and $\gamma_{K+1} < 2 \cdot 3^{-(K+1)^2}$, every $s \in \Omega$ has tail bounded by
$$0 \le \sum_{k=K+1}^\infty s_k \gamma_k \le \sum_{k=K+1}^\infty \gamma_k \le \gamma_{K+1} \sum_{i=0}^\infty 9^{-i} = \frac{9}{8}\gamma_{K+1} < \frac{9}{4}\cdot 3^{-(n+5)} < 3 \cdot 3^{-(n+5)} = 3^{-(n+4)} < 3^{-n} \le \varepsilon.$$
As $(s_1, \dots, s_K)$ ranges over all $2^K$ binary prefixes in $\{0, 1\}^K$ (including every unused slot $\le K$), the $2^K$ closed intervals $\left[\sum_{k=1}^K s_k \gamma_k,\ \sum_{k=1}^K s_k \gamma_k + \varepsilon\right]$ of length $\varepsilon$ cover $C_\gamma$. Thus $N_\varepsilon(C_\gamma) \le 2^{\lceil \sqrt{n} \rceil}$, and since $\log(1/\varepsilon) > (n - 1)\log 3$,
$$0 \le \frac{\log N_\varepsilon(C_\gamma)}{\log(1/\varepsilon)} \le \frac{(\sqrt{n} + 1)\log 2}{(n - 1)\log 3} \longrightarrow 0 \qquad (\varepsilon \to 0^+),$$
establishing $\overline{\dim}_B(C_\gamma) = 0$. $\square$

### 2.4 Single witness $y_D$, explicit tower comparison, and empty scales (Audit Item 4)
Given any subset $D \subseteq \mathcal{O}$, define $s^{(D)} \in \{0, 1\}^{\mathbb{N}_{>0}}$ by setting $s^{(D)}_k = 1$ if and only if $k = N_r + m - 1$ for some scale $r \ge 1$ and some $m \in D \cap [1, N_r]$, and $s^{(D)}_k = 0$ otherwise. By Proposition 2.1(1), each $k \ge 1$ arises from at most one pair $(r, m)$, so $y_D := \Phi(s^{(D)}) \in C_\gamma$ is a well-defined single point determined by $D$ alone:
$$y_D = \sum_{r=1}^\infty \sum_{m \in D \cap [1, N_r]} \gamma_{N_r + m - 1}.$$

**Lemma 2.4 (Explicit tower dominance $L(N_{J+1}) = o(J)$).** *For every integer $r \ge 6$, $T_{r-1} > 4 \cdot 3^{2^r}$, equivalently $T_r > 16^{3^{2^r}}$. Consequently, for every integer $J \ge 1$,*
$$L(N_{J+1}) \le \max\bigl(6,\ \lceil \log_2 J \rceil\bigr) = o(J).$$

*Proof.* Proceed by induction on $r \ge 6$ for $T_{r-1} > 4 \cdot 3^{2^r}$:
- *Base case $r = 6$:* Since $3^2 = 9 < 2^4$, we have $4 \cdot 3^{2^6} = 4 \cdot (3^2)^{32} < 2^2 \cdot 2^{128} = 2^{130} < 2^{65536} = T_5$ (indeed $4 \cdot 3^{64} < 2^{104}$).
- *Inductive step ($r \to r + 1$, $r \ge 6$):* Assuming $T_{r-1} > 4 \cdot 3^{2^r}$, we obtain
  $$4 \cdot 3^{2^{r+1}} = \frac{1}{4}\bigl(4 \cdot 3^{2^r}\bigr)^2 < \frac{1}{4} T_{r-1}^2 < 2^{T_{r-1}} = T_r,$$
  because $2^t > t^2 / 4$ for every integer $t \ge 1$, and here $t = T_{r-1} \ge T_5 = 2^{65536}$.

Now let $J \ge 1$ and put $r = \max(6, \lceil \log_2 J \rceil) \ge 6$ (with $\lceil \log_2 1 \rceil = 0$), so $J \le 2^r$. Then
$$N_{J+1} = 16^{3^J} \le 16^{3^{2^r}} = 2^{4 \cdot 3^{2^r}} < 2^{T_{r-1}} = T_r,$$
so $L(N_{J+1}) \le r = \max(6, \lceil \log_2 J \rceil)$ by definition of $L$. $\square$

**Proposition 2.5 (Infinitely many empty intervals for every admissible $D$).** *For every admissible selector $D \subseteq \mathcal{O}$ (empty, finite, or infinite), there exist infinitely many $j \ge 1$ such that $D \cap (N_j, N_{j+1}] = \varnothing$.*

*Proof.*
- If $D = \varnothing$, $D \cap (N_j, N_{j+1}] = \varnothing$ holds for all $j \ge 1$. If $D$ is nonempty and finite, $D \cap (N_j, N_{j+1}] = \varnothing$ holds for all $j$ with $N_j \ge \max D$.
- In general (covering finite and infinite admissible $D$ together), suppose for contradiction that $D \cap (N_j, N_{j+1}] = \varnothing$ holds for at most finitely many $j$, so there exists $j_0 \ge 1$ such that $D \cap (N_j, N_{j+1}] \ne \varnothing$ for all $j \ge j_0$. Because the half-open intervals $(N_j, N_{j+1}]$ ($j = 1, 2, \dots$) are pairwise disjoint and contained in $[1, N_{J+1}]$ for $j \le J$, every $J \ge j_0$ satisfies
  $$J - j_0 + 1 \le \sum_{j=j_0}^J \#\bigl(D \cap (N_j, N_{j+1}]\bigr) \le d_D(N_{J+1}) \le L(N_{J+1}) \le \max\bigl(6,\ \lceil \log_2 J \rceil\bigr)$$
  by Lemma 2.4, which is impossible for large $J$ (e.g. $J = \max(64, 2j_0 + 10)$). $\square$

*Audit of the right endpoint $B = N_{j+1}$:* Because $N_{j+1} = 16^{3^j}$ is even and $D \subseteq \mathcal{O}$ contains only odd integers, $B \notin D$ automatically, so $D \cap (N_j, B) = D \cap (N_j, B]$. Writing the tested interval half-open as $(N_j, N_{j+1}]$ guarantees both that consecutive intervals $(N_j, N_{j+1}]$ and $(N_{j+1}, N_{j+2}]$ partition $(N_1, \infty)$ disjointly and that every index of $D$ omitted at scale $N_j$ satisfies $m > B$, i.e. $m \ge B + 1$.

### 2.5 Exact empty-scale cancellation and repeated encodings at later scales (Audit Item 5 — Critical Check)

We prove the empty-scale cancellation without assuming $1 \notin D$ or $d_D(N) \le L(N)$, so that the exact same lemma powers both the Q79 refutation and the unrestricted $\Omega(\log\log X)$ cost theorem.

**Proposition 2.6 (Exact empty-scale cancellation, including all repeated encodings).** *Let $D \subseteq \mathcal{O}$ be **any** subset of positive odd integers, and let $j \ge 1$ be any scale such that $D \cap (N_j, N_{j+1}] = \varnothing$. Write $N = N_j$, $A = 5N^2$, $B = N^3 = N_{j+1}$, and $F = D \cap [1, N]$. Then there exists an explicit integer $r_N \in \mathbb{Z}$ such that the residual error $\eta_N := (y_D - U(D)) - r_N 3^{-A}$ satisfies*
$$-\left(\frac{N}{2} + \frac{3}{4(B + 1)}\right) 3^{-B} < \eta_N < 3^{1 - B^2} < 3^{-B},$$
*and in particular*
$$\bigl|y_D - U(D) - r_N 3^{-A}\bigr| < \left(\frac{N}{2} + 1\right) 3^{-B} < (N + 2) 3^{-B}.$$

*Proof.* Because $D \cap (N, B] = \varnothing$, we have the disjoint partition $D = F \sqcup (D \cap (B, \infty))$, so
$$U(D) = \sum_{m \in F} a_m + U_{>B}, \qquad U_{>B} := \sum_{\substack{m \in D \\ m > B}} a_m.$$
Split the double series defining $y_D$ into earlier scales ($1 \le r < j$), the current scale ($r = j$, where $D \cap [1, N_j] = F$), and all later scales ($r \ge j + 1$):
$$y_D = Y_{<j} + Y_{=j} + Y_{>j}, \qquad Y_{<j} = \sum_{r=1}^{j-1}\sum_{m \in D \cap [1, N_r]} \gamma_{N_r + m - 1}, \quad Y_{=j} = \sum_{m \in F} \gamma_{N + m - 1}, \quad Y_{>j} = \sum_{r=j+1}^\infty \sum_{m \in D \cap [1, N_r]} \gamma_{N_r + m - 1}.$$
Audit each of the four pieces individually:

1. *Earlier scales $Y_{<j}$ (including earlier encodings of $m \in F$):* For every $1 \le r \le j - 1$ and $m \in D \cap [1, N_r]$, Proposition 2.1(4) gives $3^A \gamma_{N_r + m - 1} \in \mathbb{Z}$. Since $Y_{<j}$ is a finite sum, $3^A Y_{<j} \in \mathbb{Z}$.
2. *Current scale $Y_{=j} - \sum_{m \in F} a_m$:* For every $m \in F$, write $u_m = \{3^A a_m\} \in [0, 1)$, so $3^A a_m = \lfloor 3^A a_m \rfloor + u_m$ and $3^{B-A} u_m = \lfloor 3^{B-A} u_m \rfloor + \{3^{B-A} u_m\}$. Dividing by $3^B$ yields the exact identity
   $$a_m = 3^{-A}\lfloor 3^A a_m \rfloor + \delta_{N,m} + e_{N,m}, \qquad e_{N,m} := 3^{-B}\bigl\{3^{B-A}\{3^A a_m\}\bigr\} = 3^{-B}\{3^B a_m\} \in [0, 3^{-B}),$$
   since $3^{B-A}\lfloor 3^A a_m \rfloor \in \mathbb{Z}$. Subtracting from $\gamma_{N + m - 1} = 3^{-(N + m - 1)^2} + \delta_{N,m}$ cancels $\delta_{N,m}$ identically:
   $$Y_{=j} - \sum_{m \in F} a_m = 3^{-A} \sum_{m \in F}\Bigl(3^{A - (N + m - 1)^2} - \lfloor 3^A a_m \rfloor\Bigr) - \sum_{m \in F} e_{N,m}.$$
   By Proposition 2.1(2), $(N + m - 1)^2 < 4N^2 < A$, so $3^{A - (N + m - 1)^2} \in \mathbb{Z}$. Because $F \subseteq \mathcal{O} \cap [1, N]$ and $N$ is even, $\#F \le N/2$, so
   $$0 \le \sum_{m \in F} e_{N,m} \le (\#F)\cdot 3^{-B}\quad \text{(with strict inequality } < \frac{N}{2}\cdot 3^{-B} \text{ if } F \ne \varnothing\text{, and } = 0 \text{ if } F = \varnothing\text{)} \le \frac{N}{2}\cdot 3^{-B}.$$
3. *All future scales $Y_{>j}$, **including repeated encodings of small $m \in F$ and their $\delta_{N_r, m}$ corrections**:* Every element $m \in F$ satisfies $m \le N < N_r$ for **every** later scale $r \ge j + 1$, so $y_D$ re-encodes each $m \in F$ infinitely many times at slots $k_{r,m} = N_r + m - 1$ with full modified weight $\gamma_{k_{r,m}} = 3^{-k_{r,m}^2} + \delta_{N_r, m}$, alongside any larger $m' \in D \cap (B, N_r]$. By Proposition 2.1(1), as $(r, m)$ ranges over all $r \ge j + 1$ and all $m \in D \cap [1, N_r]$, the resulting slot indices $k = N_r + m - 1$ are **pairwise distinct** integers and every one satisfies
   $$k = N_r + m - 1 \ge N_{j+1} + 1 - 1 = B$$
   (even if $1 \in D$; if $1 \notin D$, $k \ge B + 2$). Moreover, by the proof of Proposition 2.2, every modified or unmodified $\gamma_k$ satisfies $0 < \gamma_k < 2 \cdot 3^{-k^2}$ (already incorporating $\delta_{N_r, m} < 3^{-5N_r^2} \ll 3^{-k^2}$). Writing $k = B + t$ ($t \ge 0$) gives $k^2 = B^2 + 2Bt + t^2 \ge B^2 + t$, hence
   $$0 \le Y_{>j} \le \sum_{k=B}^\infty \gamma_k < 2 \sum_{k=B}^\infty 3^{-k^2} \le 2 \cdot 3^{-B^2}\sum_{t=0}^\infty 3^{-t} = 2 \cdot 3^{-B^2}\cdot\frac{3}{2} = 3^{1 - B^2}.$$
   Since $B \ge 16^3 = 4096$, $B^2 - 1 = 16{,}777{,}215 > 4096 = B$, so $3^{1 - B^2} < 3^{-B}$ with more than $1.67 \times 10^7$ ternary places to spare already at $j = 1$.
4. *Omitted series tail $U_{>B}$:* Every $m \in D$ with $m > B$ is odd and $B$ is even, so $m \ge B + 1$. Thus
   $$0 \le U_{>B} \le \sum_{i=0}^\infty \frac{2}{(B + 1 + 2i)\,3^{B + 1 + 2i}} \le \frac{2}{B + 1}\sum_{i=0}^\infty 3^{-(B + 1 + 2i)} = \frac{2}{B + 1}\cdot\frac{3^{-B-1}}{1 - 1/9} = \frac{3}{4(B + 1)}\cdot 3^{-B} < 3^{-B}.$$

Setting the exact integer
$$r_N := 3^A Y_{<j} + \sum_{m \in F}\Bigl(3^{A - (N + m - 1)^2} - \lfloor 3^A a_m \rfloor\Bigr) \in \mathbb{Z}$$
leaves $\eta_N = (y_D - U(D)) - r_N 3^{-A} = Y_{>j} - \sum_{m \in F} e_{N,m} - U_{>B}$. Combining $0 \le Y_{>j} < 3^{1 - B^2}$ with $0 \le \sum_{m \in F} e_{N,m} + U_{>B} \le \frac{N}{2} 3^{-B} + \frac{3}{4(B+1)} 3^{-B}$ gives both stated inequalities. $\square$

**Remark 2.7 (Proof that all three signs of $\eta_N$ occur while $y_D - U(D) \le 0$).**
- For every nonempty $D \subseteq \mathcal{O}$, let $m_0 = \min D$ and let $j_0 \ge 1$ be least with $N_{j_0} \ge m_0$. Then $y_D$ has no nonzero bits below $k_0 = N_{j_0} + m_0 - 1 \ge N_{j_0} \ge 16$, so $y_D < 3^{1 - N_{j_0}^2}$, whereas $U(D) \ge a_{m_0} \ge \frac{2}{N_{j_0} 3^{N_{j_0}}} > 3^{-2N_{j_0}} \gg 3^{1 - N_{j_0}^2}$; hence **$y_D - U(D) < 0$ for every nonempty $D$**, and $r_N < 0$ at every empty scale with $F \ne \varnothing$.
- Nevertheless, $\eta_N$ attains all three signs on admissible selectors:
  - $D = \varnothing$: $\eta_N = 0$ for all $j \ge 1$.
  - $D = \{3\}$: $a_3 = 2/81 = 2 \cdot 3^{-4}$ terminates at place $4 < A$, so $e_{N, 3} = 0$, and $U_{>B} = 0$, while repeated encodings of $3$ at scales $r > j$ give $Y_{>j} \ge \gamma_{B + 2} > 0$; hence **$\eta_N = Y_{>j} > 0$** at every scale $j \ge 1$.
  - $D = \{5\}$: at $j = 1$ ($N = 16, B = 4096$), $3^{4096} a_5 = \frac{2 \cdot 3^{4091}}{5}$ and $2 \cdot 3^{4091} \equiv 2 \cdot 3^3 = 54 \equiv 4 \pmod 5$, so $e_{16, 5} = \frac{4}{5}\cdot 3^{-4096} \gg 3^{1 - 4096^2} > Y_{>1}$, giving **$\eta_{16} < 0$** (and similarly $\eta_{N_j} < 0$ for all $j \ge 1$).

### 2.6 Exact digit-run deduction, borrowing, and failure of simple normality (Audit Item 6)

**Lemma 2.8 (Fractional-part digit locking for both signs and terminating grid points).** *Let $z \in \mathbb{R}$, let $A \ge 0$ and $L_{\mathrm{run}} \ge 1$ be integers, and suppose there exists $r \in \mathbb{Z}$ such that $w := 3^A z - r$ satisfies the strict bound $|w| < 3^{-L_{\mathrm{run}}}$. Then in the canonical ternary expansion of $\{z\}$ (Lemma 1.1):*
1. *If $0 \le w < 3^{-L_{\mathrm{run}}}$ (including the exact terminating grid point $w = 0$), then $d_p(z) = 0$ for every place $p \in \{A + 1, \dots, A + L_{\mathrm{run}}\}$.*
2. *If $-3^{-L_{\mathrm{run}}} < w < 0$, then $d_p(z) = 2$ for every place $p \in \{A + 1, \dots, A + L_{\mathrm{run}}\}$.*

*In all cases, $\{3^{p-1} z\} \notin [1/3, 2/3)$ and $d_p(z) \ne 1$ for every $p \in \{A + 1, \dots, A + L_{\mathrm{run}}\}$.*

*Proof.* Let $p \in \{A + 1, \dots, A + L_{\mathrm{run}}\}$ and put $s = p - (A + 1) \in \{0, 1, \dots, L_{\mathrm{run}} - 1\}$, so $p - 1 = A + s$. Then
$$3^{p-1} z = 3^s(3^A z) = 3^s r + 3^s w.$$
Since $r \in \mathbb{Z}$ and $s \ge 0$, $3^s r \in \mathbb{Z}$, so reducing modulo $1$ absorbs $3^s r$ (and any integer/leftward borrow from places $\le A$, regardless of the sign of $z$ or $r$):
$$\{3^{p-1} z\} = \{3^s w\}.$$
Because $0 \le s \le L_{\mathrm{run}} - 1$ and $|w| < 3^{-L_{\mathrm{run}}}$, we have $|3^s w| \le 3^{L_{\mathrm{run}} - 1}|w| < \frac{1}{3}$:
- If $w = 0$, $\{3^s w\} = 0$, so $\lfloor 3\{3^{p-1} z\}\rfloor = 0$.
- If $0 < w < 3^{-L_{\mathrm{run}}}$, then $0 < 3^s w < 1/3 < 1$, so $\{3^s w\} = 3^s w \in (0, 1/3)$ and $\lfloor 3\{3^{p-1} z\}\rfloor = 0$.
- If $-3^{-L_{\mathrm{run}}} < w < 0$, then $-1 < -1/3 < 3^s w < 0$ (strictly below $0$), so $\lfloor 3^s w \rfloor = -1$, $\{3^s w\} = 1 + 3^s w \in (2/3, 1)$, and $\lfloor 3\{3^{p-1} z\}\rfloor = 2$.

By Lemma 1.1, $d_p(z) = \lfloor 3\{3^{p-1} z\}\rfloor$, proving both cases. (Note also that $L_{\mathrm{run}}$ is sharp: at $w = +3^{-L_{\mathrm{run}}}$, $s = L_{\mathrm{run}} - 1$ gives $\{3^s w\} = 1/3$ and $d_{A + L_{\mathrm{run}}}(z) = 1$; at $w = -\frac{55}{54}\cdot 3^{-L_{\mathrm{run}}}$, $\{3^s w\} = 1 - \frac{55}{162} = \frac{107}{162} \in [1/3, 2/3)$ and $d_{A + L_{\mathrm{run}}}(z) = 1$.) $\square$

**Theorem 2.9 (Refutation of Q79 and its rapid-decay subcase).** *With $(\gamma_k)_{k \ge 1}$ as in §2.1, $C_\gamma$ is compact with $\overline{\dim}_B(C_\gamma) = 0$ and satisfies $0 < \gamma_{k+1} \le 3^{-2k}\gamma_k$ and $\gamma_k / 3^{-k^2} \to 1$. Yet for every admissible selector $D \subseteq \mathcal{O}$, the point $y_D \in C_\gamma$ makes $y_D - U(D)$ fail simple normality (and hence normality) in base $3$.*

*Proof.* The properties of $(\gamma_k)$ and $C_\gamma$ are Propositions 2.2 and 2.3. Let $D \subseteq \mathcal{O}$ be admissible. For each scale $j \ge 1$ ($N = N_j, A = 5N^2, B = N^3$), let $h = h_j \ge 1$ be the least integer with $3^h > N + 2$. Minimality gives $3^{h-1} \le N + 2$, so $h \le 1 + \log_3(N + 2) < N$, and $L_{\mathrm{run}} := B - A - h \ge 11 N^2 - N \ge 2800 \ge 1$ (at $j = 1$, $N = 16, h = 3, B - h = 4093, L_{\mathrm{run}} = 2813$).

Whenever $j$ is an empty scale ($D \cap (N_j, N_{j+1}] = \varnothing$), Proposition 2.6 supplies $r_N \in \mathbb{Z}$ with
$$|w| := \bigl|3^A(y_D - U(D)) - r_N\bigr| = 3^A |\eta_N| < (N + 2) 3^{-(B - A)} < 3^h \cdot 3^{-(B - A)} = 3^{-(B - A - h)}.$$
Applying Lemma 2.8 to $z = y_D - U(D)$ shows that places $A + 1$ through $B - h$ of $\{y_D - U(D)\}$ are either all $0$s or all $2$s. Hence among the first $B - h$ places ($0 \le i < B - h$ in `NormalityChecker.Basic.frequency`), digit $1$ can occur only at the first $A$ places:
$$\mathrm{freq}_1(y_D - U(D);\, B_j - h_j) := \frac{\#\{1 \le p \le B_j - h_j : d_p(y_D - U(D)) = 1\}}{B_j - h_j} \le \frac{A_j}{B_j - h_j} < \frac{5 N_j^2}{N_j^3 - N_j} = \frac{5}{N_j - 1/N_j}.$$
By Proposition 2.5, $D$ has infinitely many empty scales $j_1 < j_2 < \cdots$. Along $M_r = B_{j_r} - h_{j_r} \to \infty$, $\mathrm{freq}_1(y_D - U(D);\, M_r) \to 0 \ne 1/3$, so $y_D - U(D)$ is not simply normal in base $3$. $\square$

---

## 3. Stronger Cost Lower Bound $\Omega(\log\log X)$ and Comparison with LS-14 & Zero

### 3.1 Exact $\log_3 \ln X$ lower bound and scale interpolation (Audit Item 7)

**Theorem 3.1 (Selector cost lower bound for the fixed set $C_\gamma$).** *Let $C_\gamma$ be the fixed compact set of §2.1, and let $D \subseteq \mathcal{O}$ be **any** subset of positive odd integers (allowing $1 \in D$ and assuming no upper bound on $d_D$) such that $y - U(D)$ is simply normal in base $3$ for every $y \in C_\gamma$. Then there exists an integer $j_0(D) \ge 1$ such that $D \cap (N_j, N_{j+1}] \ne \varnothing$ for all $j \ge j_0(D)$, and for every real $X \ge 16$,*
$$d_D(X) \ge \bigl\lfloor \log_3(\log_{16} X) \bigr\rfloor + 1 - j_0(D) > \frac{\ln \ln X}{\ln 3} - C_D, \qquad C_D := j_0(D) + \frac{\ln \ln 16}{\ln 3}.$$

*Proof.* Because $y_D \in C_\gamma$, $y_D - U(D)$ is simply normal in base $3$ by hypothesis. By Proposition 2.6 (which required no admissibility hypothesis on $D$) and Lemma 2.8, if $D \cap (N_j, N_{j+1}] = \varnothing$ held for infinitely many $j \ge 1$, then $\liminf_{M \to \infty} \mathrm{freq}_1(y_D - U(D);\, M) = 0 \ne 1/3$, a contradiction. Thus $D \cap (N_j, N_{j+1}] = \varnothing$ holds for at most finitely many $j$, so there exists $j_0(D) \ge 1$ such that $D \cap (N_j, N_{j+1}] \ne \varnothing$ for every $j \ge j_0(D)$.

Now let $X \ge 16 = N_1$. Since $16 = N_1 < N_2 < \cdots$ and $N_j \to \infty$, there is a unique integer $J \ge 1$ with
$$N_J = 16^{3^{J-1}} \le X < N_{J+1} = 16^{3^J}.$$
Taking natural logarithms and dividing by $\ln 16 > 0$ gives $3^{J-1} \le \frac{\ln X}{\ln 16} = \log_{16} X < 3^J$. Since $\log_{16} X \ge 1 > 0$, taking $\log_3$ yields
$$J - 1 \le \log_3(\log_{16} X) < J \quad\implies\quad J - 1 = \bigl\lfloor \log_3(\log_{16} X) \bigr\rfloor \quad\text{and}\quad J > \frac{\ln \ln X - \ln \ln 16}{\ln 3}.$$
The pairwise disjoint intervals $(N_j, N_{j+1}]$ for $1 \le j \le J - 1$ all lie inside $(N_1, N_J] \subseteq [1, X]$. If $J \ge j_0(D)$, each of the $J - j_0(D)$ intervals with $j_0(D) \le j \le J - 1$ contributes at least one element of $D$ to $[1, X]$, so $d_D(X) \ge d_D(N_J) \ge J - j_0(D)$; if $1 \le J < j_0(D)$, $d_D(X) \ge 0 > J - j_0(D)$ holds trivially. Substituting the lower expression for $J$ completes the proof for all $X \ge 16$ (and for $e < X < 16$ the right-hand side is negative, so $d_D(X) > \frac{\ln\ln X}{\ln 3} - C_D$ holds for all $X > e$). $\square$

**Remarks on sharpness and constants:**
1. *Exact logarithm base:* For the specific sequence $N_{j+1} = N_j^3$, the leading constant is $\frac{1}{\ln 3} \approx 0.9102$ (i.e. $\log_3 \ln X$). Modifying the scale recurrence to $N_{j+1} = \lceil N_j^{2+\varepsilon} \rceil$ ($\varepsilon > 0$) preserves $4N_j^2 < 5N_j^2 < N_{j+1}$ and $A_j / B_j = O(N_j^{-\varepsilon}) \to 0$ for large $j$, increasing the leading constant to $\frac{1}{\ln(2 + \varepsilon)}$; however, any construction encoding $\Theta(N_j)$ slots with leading positions $k^2 \asymp N_j^2$ requires $N_{j+1} / N_j^2 \to \infty$, so $\ln N_j \ge c \cdot 2^j$ and this architecture alone cannot force more than $\log_2 \ln X + O(1) = O(\log\log X)$ selections.
2. *Necessity of a selector-dependent constant $C_D$:* No uniform constant $C$ independent of $D$ can hold in Theorem 3.1 for full normality. Indeed, if $D \subseteq \mathcal{O}$ makes $y - U(D)$ normal in base $3$ for all $y \in C_\gamma$, then for any cutoff $M \ge 1$ the truncated set $D_M := D \setminus [1, M]$ satisfies $y - U(D_M) = (y - U(D)) + \sum_{m \in D \cap [1, M]} a_m$. Because $\sum_{m \in D \cap [1, M]} a_m \in \mathbb{Q}$ and rational addition preserves base-$b$ normality (`notes/phase75/Results.md` Lemma 2(1)), $D_M$ still normalizes every $y \in C_\gamma$ while $d_{D_M}(M) = 0$. (For simple ternary normality alone, deleting any finite subset of $3$-power indices $\{1, 3, 9, \dots, 3^r\}$ shifts $U(D)$ by a terminating ternary rational, which likewise preserves simple ternary normality while delaying the first surviving $3$-power selection arbitrarily far.)
3. *No upper-bound claim:* Theorem 3.1 is purely an implication (if $D$ serves $C_\gamma$, then $d_D(X) > \frac{\ln\ln X}{\ln 3} - C_D$). It does **not** prove that a selector of cost $O(\log\log X)$ exists for $C_\gamma$.

### 3.2 Comparison with LS-14 (`notes/phase75/Results.md` §5) and the fixed zero background
| Setting | Background Set $C$ (fixed before $D$) | Optimal / Proven Cost Regime | Relation |
| --- | --- | --- | --- |
| **Fixed zero background** | $C = \{0\}$ (singleton) | **Upper:** $d_D(X) \le L(X) = \log^* X$ (`LS-12`, kernel-verified). **Lower:** $d_D(X) \to \infty$ for full normality (since finite $D$ makes $-U(D) \in \mathbb{Q}$ periodic); slower schedules $o(L(X))$ exist (`notes/phase75/Results.md` §6). | $0 \in C_\gamma$ ($s_k \equiv 0$), yet Theorem 3.1 says **nothing** about the optimal cost for $\{0\}$ alone: B2's witness $y_D$ varies with $D$ and equals $0$ only when $D = \varnothing$. |
| **LS-14 (Phase 75 Thm C)** | $C = \{x_*\}$ (single adversarial computable real) | **Tight $\Theta(\log^* X)$ up to $+O_D(1)$:** $d_D(X) \ge L(X) - C_D$ (`LS-14`, paper proof), matched by $d_D(X) \le L(X)$ (`LS-12`, kernel-verified). | Any countable set $C$ is served at cost $\le L(X)$ by LS-12, so no countable $C$ can ever force $\omega(L(X))$. |
| **Phase 79 B2** | $C = C_\gamma$ (uncountable Cantor set, $\overline{\dim}_B(C_\gamma) = 0$, $\gamma_{k+1} \le 3^{-2k}\gamma_k$) | **Lower:** $d_D(X) > \frac{\ln\ln X}{\ln 3} - C_D$ (Theorem 3.1). Strictly exceeds $L(X)$, refuting Q79. | Separates uncountable rapid-decay zero-box-dimension compact sets from countable sets by an exponential tower gap ($L(X)$ vs $\Omega(\log\log X)$). |

---

## 4. Comparison with Positive Control B3 and Abstract Generalization

### 4.1 Why B2 does not contradict B3 on the same leading positions $3^{-k^2}$
In **B3** (`docs/phase79-q79.md` lines 85–90), $\gamma_k^{(0)} = 3^{-k^2}$ has the **exact same leading positions**, the same ratio bound $0 < \gamma_{k+1}^{(0)} \le 3^{-2k}\gamma_k^{(0)}$, finite ternary termination of every term, and $\overline{\dim}_B(C_{\gamma^{(0)}}) = 0$. Yet applying LS-12 once to $\{0\}$ yields an admissible $D$ with $-U(D)$ normal in base $3$ such that $y - U(D)$ is normal in base $3$ for **every** $y \in C_{\gamma^{(0)}}$.

**Exact hypothesis broken by B2:** Look at the perturbation $3^n y \bmod 1$ for $n < M$ and fixed window length $h \ge 1$. Suppose more generally that $3^{-k^2} \le \gamma_k < 2 \cdot 3^{-k^2}$ and each $\gamma_k$ terminates by place $k^2 + \ell(k)$ (i.e. $3^{k^2 + \ell(k)} \gamma_k \in \mathbb{Z}$, with $\ell(k) \ge 0$):
- Every $k$ with $k^2 + \ell(k) \le n$ satisfies $3^n \gamma_k \in \mathbb{Z}$ and vanishes modulo $1$ **exactly** (producing zero carry into places $> n$, even when intervals $[k^2, k^2 + \ell(k)]$ overlap!).
- All $k$ with $k^2 \ge n + h + 1$ contribute in total $0 \le 3^n \sum_{k^2 > n + h} s_k \gamma_k < 2 \cdot 3^n \sum_{k^2 > n + h} 3^{-k^2} \le 3^{n + 1 - (n + h + 1)} = 3^{-h}$.
- Thus $\|3^n(y - U(D)) - 3^n(-U(D))\| \ge 3^{-h}$ can occur **only** at shifts $n < M$ for which some $k \le \sqrt{M + h}$ satisfies $n \in [k^2 - h,\ k^2 + \ell(k) - 1]$. The total number of such exceptional shifts $n < M$ is at most
  $$\sum_{k \le \sqrt{M + h}} \bigl(\ell(k) + h\bigr) = h\lfloor\sqrt{M + h}\rfloor + \sum_{k \le \sqrt{M + h}} \ell(k).$$
  When **$\ell(k) = o(k)$** (as in B3, where $\ell(k) = 0$), the exceptional shift set has size $o_h(M)$ (density zero, uniformly in $y \in C_\gamma$), so Weyl averages transfer from $-U(D)$ to $y - U(D)$ by letting $M \to \infty$ and then $h \to \infty$.

In **B2**, for modified slots $k = N + m - 1 \asymp N$, $\gamma_k$ starts at $k^2 \asymp N^2$ and terminates at $B = N^3 \asymp k^3$, so **$\ell(k) = B - k^2 \asymp k^3 \ne o(k)$** (and each modified $\gamma_k$ with $3 \nmid m'$ has $\Theta(k^3)$ nonzero trits). Across the $N/2$ modified slots of scale $N$, the support intervals $[5N^2 + 1, N^3]$ overlap across $(1 - 5/N) B$ of the first $B$ places (upper density **$1$**, not density $0$). Thus rapid ratio decay, individual finite termination, and zero upper box dimension never imply orbit stability without a bound on the union of ternary digit supports (or total digit mass).

### 4.2 Separating counting budget from series coefficients: minimum hypotheses and failing counterexamples
B2 never uses rationality or the specific logarithm weights $a_m = \frac{2}{m \cdot 3^m}$. Let $\mathcal{I} \subseteq \mathbb{N}_{>0}$ be an index set, $(a_m)_{m \in \mathcal{I}}$ **any real sequence**, and $\mathcal{B} : [1, \infty) \to [0, \infty)$ a nondecreasing counting budget defining $\mathcal{B}$-admissibility by $d_D(X) := \#(D \cap [1, X]) \le \mathcal{B}(X)$ ($X \ge 1$). Fix scales $16 \le N_1 < N_2 < \cdots$, $A_j = 5N_j^2$, and truncation places $B_j$ with $A_j < B_j \le N_{j+1}$ (setting $\delta_{N_j, m} = 3^{-B_j}\lfloor 3^{B_j - A_j}\{3^{A_j} a_m\}\rfloor$ at distinct slots $k \in [N_j, 2N_j - 1]$ for $m \in \mathcal{I} \cap [1, N_j]$, where $\#(\mathcal{I} \cap [1, N_j]) \le N_j$). The minimum hypotheses for B2's proof to refute Q79 for $((a_m), \mathcal{B})$ are:

1. **Scale-spacing and counting-budget gap hypothesis:**
   $$\frac{B_j}{N_j^2} \longrightarrow \infty \quad (B_j \le N_{j+1}) \qquad\text{and}\qquad \sup_{J \ge 1}\Bigl(J - \mathcal{B}(N_{J+1})\Bigr) = +\infty.$$
   *Proof of sufficiency and sharpness:* $B_j \le N_{j+1} < 5N_{j+1}^2 = A_{j+1}$ separates consecutive scale supports, $B_j / N_j^2 \to \infty$ forces $A_j / B_j = 5N_j^2 / B_j \to 0$, and $\sup_{J \ge 1}(J - \mathcal{B}(N_{J+1})) = +\infty$ implies every $\mathcal{B}$-admissible $D$ misses infinitely many intervals $(N_j, N_{j+1}]$ (if $D$ missed at most $M < \infty$ of them, then $\mathcal{B}(N_{J+1}) \ge d_D(N_{J+1}) \ge J - M$ for all $J \ge 1$, contradiction).

2. **Effective tail hypothesis on $(a_m)$:** Absolute summability on $\mathcal{B}$-admissible sets together with
   $$\tau_j := \sup_{\substack{D\ \mathcal{B}\text{-admissible} \\ D \cap (N_j, N_{j+1}] = \varnothing}} \left|\sum_{\substack{m \in D \\ m > N_{j+1}}} a_m\right| \le 3^{-B_j + h'_j} \qquad\text{with}\qquad A_j + \max\bigl(h'_j,\ \lceil\log_3(N_j + 2)\rceil\bigr) = o(B_j)$$
   (equivalently, writing $M = N_{j+1}$ so $N_j^2 = o(M)$, the tail past $M$ decays as $3^{-\omega(N_j^2)}$, e.g. $\sum_{m > M} |a_m| \le C \cdot 3^{-\theta M}$ for any $\theta > 0$ by setting $B_j = \lfloor \theta N_{j+1} \rfloor$ when $\theta \le 1$ and $B_j = N_{j+1}$ when $\theta \ge 1$).

**Explicit failing examples when either hypothesis is removed:**
- **Removing the effective tail hypothesis (keep $N_{j+1} = N_j^3$, $\mathcal{B} = L$, and B2's recipe):** Replace $a_m$ by the convergent positive rational series $\tilde{a}_m = m^{-2}$ ($m \in \mathcal{O}$). Take the sparse $L$-admissible selector $D = \{N_{j_r} + 1 : r \ge 1\}$ with $j_r = 2^{2^r}$ (so $d_D(N_{j_r} + 1) = r \le L(N_{j_r} + 1)$). At scale $j = j_r - 1$, $D \cap (N_j, N_{j+1}] = \varnothing$ (since $N_{j_r} = N_{j+1}$ and $N_{j_r} + 1 > N_{j+1}$), yet the very first omitted term beyond $B_j = N_{j+1}$ is $\tilde{a}_{B_j + 1} = (B_j + 1)^{-2} \gg 3^{-5N_j^2} = 3^{-A_j}$. Already at $j = 1$ ($B_1 = 4096$, $D = \{4097\}$ with $L(4097) = 4 \ge 1$), $y_D - \tilde{U}(D) = y_D - 4097^{-2}$ has periodic non-terminating digits of $1 - 4097^{-2}$ starting at ternary place $16 \ll 1280 = A_1$, destroying B2's digit-locking run on $[1281, 4093]$. (More radically, setting $\tilde{a}_{N_{j_r}+1}$ to encode successive ternary digit blocks of a base-$3$ normal number $z_*$ with polynomial weights makes $y - \tilde{U}(D)$ normal for B2's witness.)
- **Removing the spacing/budget gap hypothesis:**
  - *Removing budget slack ($\sup_J (J - \mathcal{B}(N_{J+1})) < \infty$):* Keep $a_m = \frac{2}{m \cdot 3^m}$ and B2's $C_\gamma$, and enlarge the budget to $\mathcal{B}(X) = \lfloor \log_3 \log_{16} X \rfloor + 2$ ($X \ge 16$). Then $D = \{N_j + 1 : j \ge 1\} = \{17, 4097, \dots\}$ is $\mathcal{B}$-admissible and places an element inside **every** gap $(N_j, N_{j+1}]$, breaking B2's empty-scale cancellation at every scale $j \ge 1$ (confirmed quantitatively for $m = 17$ at $j = 1$ in §6, where places $1281 \dots 4093$ contain $1054$ ones instead of $0$).
  - *Removing long termination spacing in $\gamma_k$ ($\ell(k) = o(k)$ instead of $\Theta(k^3)$):* As shown in §4.1 (B3), taking $\gamma_k = 3^{-k^2}$ restores a positive answer to Q79 at budget $L(X)$.
  - *Removing superlinear exponent spacing in $\gamma_k$:* Taking $\gamma_k = 3^{-k}$ violates $\overline{\dim}_B(C_\gamma) = 0$ ($\dim_B(C_\gamma) = \frac{\log 2}{\log 3} > 0$).

---

## 5. Prior Art vs. New Work and Remaining Wave 2/3 Obligations

### 5.1 Separation of prior art from new Phase 79 work
- **Prior art (repository and classical):**
  - Classical radix/equidistribution background: Weyl's criterion (1916); Maxfield's theorem (1953) equating normality in bases $b$ and $b^k$.
  - Kernel-verified repository results: `NormalityChecker.Basic.NormalIn` (`Basic.lean`), `LS-12` (`NormalityChecker.Phase75Normal.all_words`, common selector for countable lists at cost $L(X)$), `BA-309` (`NormalityChecker.Phase76Adversary.universal_background_refuted`, order-reversal barrier when background follows selector).
  - Prior paper proofs: `LS-14` (`notes/phase75/Results.md` §5, single computable real $x_*$ forcing cost $L(X) - C_D$), `LS-21` and `LS-22` / `BA-311` (`notes/phase78/Partitions/README.md` §§4, 6, 7, 13, formulating Q79 and showing the grouped repair residual $\Psi(\{0,1\}^{\mathbb{N}})$ is compact of upper box dimension zero without $\gamma_{k+1}/\gamma_k \to 0$).
- **New work in Phase 79 B2 (audited here):**
  - Explicit construction of one fixed sequence $(\gamma_k)_{k \ge 1}$ with $0 < \gamma_{k+1} < \frac{2}{3} 3^{-2k}\gamma_k$ and $\gamma_k / 3^{-k^2} \to 1$ refuting Q79 and its rapid-decay subcase (Theorem 2.9), using repeated multi-scale binary encodings of small indices $m \in D$ hidden inside terminating $3^{-B_j}\mathbb{Z}$ tails.
  - Upgrade from refuting $L(X)$ to the unconditional cost lower bound $d_D(X) > \frac{\ln\ln X}{\ln 3} - C_D$ against this fixed compact set $C_\gamma$ (Theorem 3.1), strictly exceeding the countable-list ceiling $L(X)$ of `LS-12` / `LS-14`.
- **Non-implications (strict scope boundaries):**
  - B2 says **nothing** about the normality of $\ln 2$ (`BC-09`), optimal selection cost at the fixed background $0$, the all-thin partition target $\mathcal{T}$ of Phase 78, or whether the specific LS-22 grouped residual image $\Psi(\{0,1\}^{\mathbb{N}})$ fails uniform selection.

### 5.2 Remaining obligations for Wave 2 challenge and Wave 3 formalization
1. **Wave 2 builder check (`notes/phase79/Selection/`):** Verify that the Package B builder's B2 proof (a) does not assume $\eta_N$ has a fixed sign or $y_D - U(D) \ge 0$, (b) bounds all infinitely many repeated later-scale encodings $Y_{>j}$ *with* their $\delta_{N_r, m}$ perturbations included, (c) supplies an explicit tower induction for $L(N_{J+1}) = o(J)$, (d) does not invoke $d_D(N_j) \le L(N_j)$ inside the empty-scale error bound if reusing that lemma for the $\Omega(\log\log X)$ theorem, and (e) proves or states clearly why $C_D$ depends on $D$ and does not apply to $C = \{0\}$.
2. **Wave 3 Lean target (`NormalityChecker/Phase79GridRuns.lean`):** Lemma 2.8 + the frequency corollary (`|3^A * z - (r : ℝ)| < 3^(-(L : ℤ))` $\implies$ `∀ i ∈ Ico A (A + L), shift 3 z i ∉ Ico (1/3) (2/3)` and `frequency (shift 3 z) (1/3) (2/3) (A + L) ≤ (A : ℝ) / (A + L)`) interfaces directly with `NormalityChecker.Basic.shift`, `frequency`, and `NormalIn 3 z` without needing a separate digit-expansion API, and handles negative $z$ and $r$ natively via `Int.fract_intCast_add` / `Int.fract_add_int`.

---

## 6. Independent Exact Integer-Arithmetic Verification on Hail

### 6.1 Execution environment and protocol
Executed on the remote Linux verification server `Hail` (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) over SSH (`ssh -o BatchMode=yes hail ...`). The audit script uses **pure exact Python integers and `fractions.Fraction` only** (zero `float`, zero `Decimal`, zero `assert` statements so `-O` executes every check identically). It was written to `/tmp/phase79_b2_audit_372daa93.py`, run in both plain (`python3 -I -B`) and optimized (`python3 -I -B -O`) modes, verified byte-identical via `cmp -s`, hashed with `sha256sum`, and deleted from `/tmp/` immediately afterward (verified `CLEAN`).

| Artifact (ephemeral `/tmp/`, deleted after run) | SHA-256 |
| --- | --- |
| `/tmp/phase79_b2_audit_372daa93.py` | `3b83e405a730a0336a5d219ff71a466f510c3fb9ea7fc42077b87565fce413b9` |
| `/tmp/phase79_b2_out1_372daa93.txt` (identical under `-O`) | `33dd9421071f99931f128041059fed122cb4332002ba8a084d0ccf1ebd1e48dc` |

### 6.2 Exact SSH command
```powershell
@'
<script below>
'@ | ssh -o BatchMode=yes hail 'cat > /tmp/phase79_b2_audit_372daa93.py && python3 -I -B /tmp/phase79_b2_audit_372daa93.py > /tmp/phase79_b2_out1_372daa93.txt && rc1=$? && python3 -I -B -O /tmp/phase79_b2_audit_372daa93.py > /tmp/phase79_b2_out2_372daa93.txt && rc2=$? && cmp -s /tmp/phase79_b2_out1_372daa93.txt /tmp/phase79_b2_out2_372daa93.txt && rc_cmp=$? && sha256sum /tmp/phase79_b2_audit_372daa93.py /tmp/phase79_b2_out1_372daa93.txt && echo "EXIT_CODES plain=$rc1 opt=$rc2 cmp=$rc_cmp" && cat /tmp/phase79_b2_out1_372daa93.txt; rm -f /tmp/phase79_b2_audit_372daa93.py /tmp/phase79_b2_out1_372daa93.txt /tmp/phase79_b2_out2_372daa93.txt'
```

### 6.3 Exact pure-integer Python script
Key mathematical feature of Section 3: for any nonempty finite selector $D = F \subseteq \mathcal{O} \cap [1, 16]$, with $L_{\mathrm{lcm}} = \mathrm{lcm}(1,3,5,7,9,11,13,15) = 45045$, the full infinite value $y_F - U(F)$ (including **all** infinitely many later repeated encodings $Y_{>1}$ at scales $N_2, N_3, \dots$) satisfies $45045 \cdot 3^{4096}(y_F - U(F)) = x_{\mathrm{lo}} + \varepsilon$ with $x_{\mathrm{lo}} \in \mathbb{Z}$ and $0 < \varepsilon = 45045 \cdot 3^{4096} Y_{>1} < 45045 \cdot 3^{-16773119} < 1/2$. Because $(x_{\mathrm{lo}}, x_{\mathrm{lo}} + 1)$ contains no integer, $\lfloor 3^{4096}\{y_F - U(F)\}\rfloor = (x_{\mathrm{lo}} \mathbin{//} 45045) \bmod 3^{4096}$ determines all $4096$ leading trits of $\{y_F - U(F)\}$ with zero approximation. Worst-case arbitrary infinite continuations $D_{>4096}$ across the full perturbation band $[-18 \cdot 3^{-4096}, +18 \cdot 3^{-4096}]$ are also checked exhaustively.

```python
import sys
from fractions import Fraction

def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")

def strip_3(m: int) -> tuple[int, int]:
    v = 0
    while m % 3 == 0:
        m //= 3
        v += 1
    return v, m

def int_to_trits(val: int, length: int) -> list[int]:
    require(0 <= val < 3**length, "trit value out of range")
    out = [0] * length
    for idx in range(length - 1, -1, -1):
        val, rem = divmod(val, 3)
        out[idx] = rem
    require(val == 0, "leftover quotient in trit conversion")
    return out

def main() -> None:
    # 1. Scale N1 = 16 parameters and exact integer decomposition of a_m
    N1 = 16
    A1 = 5 * N1 * N1        # 1280
    B1 = N1 * N1 * N1       # 4096
    require(A1 == 1280 and B1 == 4096, "A1/B1 mismatch")

    h1 = 0
    while 3**h1 <= N1 + 2:
        h1 += 1
    require(h1 == 3 and 3**(h1 - 1) == 9 <= 18 < 27 == 3**h1, "h1 mismatch")
    run_start = A1 + 1      # 1281
    run_end = B1 - h1       # 4093
    run_len = run_end - A1  # 2813
    require(run_start == 1281 and run_end == 4093 and run_len == 2813, "run window mismatch")

    for k in range(N1, 2 * N1):
        require(k * k < 4 * N1 * N1 < A1 < B1, f"scale inequality failed at k={k}")

    pow3_BA = 3**(B1 - A1)
    pow3_B = 3**B1
    odds_16 = list(range(1, N1, 2))
    qA_map: dict[int, int] = {}
    remA_map: dict[int, int] = {}
    MNm_map: dict[int, int] = {}
    remB_map: dict[int, int] = {}

    zero_round = []
    nonzero_round = []
    for m in odds_16:
        numA = 2 * (3**(A1 - m))
        qA, remA = divmod(numA, m)
        MNm, remB = divmod(remA * pow3_BA, m)
        require(0 <= remA < m and 0 <= remB < m, f"remainder bounds failed at m={m}")
        require(0 <= MNm < pow3_BA, f"delta integer bound failed at m={m}")
        require(2 * (3**(B1 - m)) == m * (pow3_BA * qA + MNm) + remB, f"exact decomposition failed at m={m}")
        qA_map[m] = qA
        remA_map[m] = remA
        MNm_map[m] = MNm
        remB_map[m] = remB
        if remB == 0:
            require(MNm == 0 and remA == 0, f"expected full termination at m={m}")
            zero_round.append(m)
        else:
            require(MNm > 0 and remA > 0, f"expected nonzero delta at m={m}")
            nonzero_round.append((m, remA, remB))

    require(zero_round == [1, 3, 9], f"unexpected zero_round={zero_round}")
    require([x[0] for x in nonzero_round] == [5, 7, 11, 13, 15], "unexpected nonzero_round indices")
    print(f"[S1] N1={N1}, A1={A1}, B1={B1}, h1={h1}, run=[{run_start},{run_end}] (len={run_len})")
    print(f"[S1] zero-rounding m: {zero_round}; nonzero-rounding (m, remA, remB): {nonzero_round}")

    # 2. Exact adjacent ratios 0 < gamma_{k+1} <= 3^{-2k} gamma_k for 1 <= k <= 40
    mod_slots_1 = {N1 + m - 1: m for m in odds_16}
    require(sorted(mod_slots_1.keys()) == [16, 18, 20, 22, 24, 26, 28, 30], "modified slots mismatch")

    def G_scaled(k: int) -> int:
        # Exact integer 3^{B1} * gamma_k for 1 <= k <= 41 (since 41^2 = 1681 < 4096 = B1)
        require(1 <= k <= 41, "k out of G_scaled range")
        base_term = 3**(B1 - k * k)
        if k in mod_slots_1:
            return base_term + MNm_map[mod_slots_1[k]]
        return base_term

    transitions_seen: set[tuple[bool, bool]] = set()
    for k in range(1, 41):
        Gk = G_scaled(k)
        Gk1 = G_scaled(k + 1)
        require(Gk > 0 and Gk1 > 0, f"nonpositive gamma at k={k}")
        require((3**(2 * k)) * Gk1 <= Gk, f"ratio bound 3^(-2k) failed at k={k}")
        require((3**(2 * k + 1)) * Gk1 < 2 * Gk, f"sharper ratio 2*3^(-2k-1) failed at k={k}")
        transitions_seen.add((k in mod_slots_1, (k + 1) in mod_slots_1))
        # Also test hypothetical modified->modified upper/lower envelope at every k in [16, 30]
        if 16 <= k <= 30:
            hyp_next = 3**(B1 - (k + 1)**2) + (pow3_BA - 1)
            hyp_curr = 3**(B1 - k * k)
            require((3**(2 * k)) * hyp_next < hyp_curr, f"hypothetical mod->mod failed at k={k}")

    require(transitions_seen == {(False, False), (False, True), (True, False)},
            f"unexpected transition set: {transitions_seen}")
    print(f"[S2] All ratios 0 < gamma_{{k+1}} < (2/3)*3^(-2k)*gamma_k <= 3^(-2k)*gamma_k verified for 1<=k<=40")
    print(f"[S2] Realized transitions (mod_k, mod_{{k+1}}): {sorted(transitions_seen)} (mod->mod absent by parity, envelope also checked)")

    # 3. Exhaustive exact digit test on all 64 admissible restrictions and all 256 subsets of odds_16
    LCM = 45045
    for m in odds_16:
        require(LCM % m == 0, f"LCM does not divide {m}")

    def digits_for_finite_selector(F: tuple[int, ...]) -> tuple[list[int], int, int, str]:
        # Exact ternary digits 1..4096 of {y_F - U(F)} including ALL infinite repeated encodings Y_{>1}
        if len(F) == 0:
            return [0] * B1, 0, 0, "ZERO"
        r16 = 0
        EF = 0
        for m in F:
            k = N1 + m - 1
            r16 += 3**(A1 - k * k) - qA_map[m]
            EF += remB_map[m] * (LCM // m)
        require(r16 < 0, f"expected r16 < 0 for nonempty F={F}")
        # 45045 * 3^B1 * (y_F - U(F)) = x_lo + eps, where 0 < eps = 45045 * 3^B1 * Y_{>1} < 45045 * 3^(-16773119) < 1/2
        x_lo = LCM * pow3_BA * r16 - EF
        q_floor = x_lo // LCM
        # Certify constancy of floor across the entire open interval (x_lo/LCM, (x_lo + 1)/LCM)
        require((2 * x_lo + 1) // (2 * LCM) == q_floor, "midpoint floor mismatch")
        require((LCM * x_lo + 1) // (LCM * LCM) == q_floor, "lower-eps floor mismatch")
        require((LCM * x_lo + LCM - 1) // (LCM * LCM) == q_floor, "upper-eps floor mismatch")
        IB = q_floor % pow3_B
        trits = int_to_trits(IB, B1)
        sign_label = "POS" if EF == 0 else "NEG"
        return trits, r16, EF, sign_label

    admissible_count = 0
    admissible_zero_runs = 0
    admissible_two_runs = 0
    max_ones_admissible = 0

    all_zero_runs = 0
    all_two_runs = 0
    max_ones_all = 0

    named_reports = {}

    for mask in range(1 << len(odds_16)):
        F = tuple(odds_16[i] for i in range(len(odds_16)) if (mask >> i) & 1)
        is_adm = (1 not in F) and (len(F) <= 3)
        trits, r16, EF, sign_label = digits_for_finite_selector(F)
        window = trits[A1:run_end]  # 0-indexed slice [1280:4093] = places 1281..4093
        require(len(window) == run_len, "window slice length mismatch")
        ones_prefix = sum(1 for d in trits[:run_end] if d == 1)
        ones_window = sum(1 for d in window if d == 1)
        require(ones_window == 0, f"digit 1 occurred in run window for F={F}")
        require(ones_prefix <= A1, f"ones bound exceeded for F={F}")

        if all(d == 0 for d in window):
            require(sign_label in ("ZERO", "POS"), f"unexpected zero run for sign {sign_label}")
            all_zero_runs += 1
            run_digit = 0
        elif all(d == 2 for d in window):
            require(sign_label == "NEG", f"unexpected two run for sign {sign_label}")
            all_two_runs += 1
            run_digit = 2
        else:
            raise RuntimeError(f"mixed 0/2 window for F={F}")

        # Also check worst-case arbitrary infinite continuation D_{>4096} across |eta| <= 18 * 3^{-4096}
        for delta_num in (-36, -35, -1, 0, 1, 35, 36):  # in half-units of 3^{-B1}, covering [-18, +18]*3^{-B1}
            scaled_2 = 2 * pow3_BA * r16 + delta_num
            IB_pert = (scaled_2 // 2) % pow3_B
            trits_pert = int_to_trits(IB_pert, B1)
            win_pert = trits_pert[A1:run_end]
            if delta_num >= 0:
                require(all(d == 0 for d in win_pert), f"perturbation +{delta_num}/2 failed for F={F}")
            else:
                require(all(d == 2 for d in win_pert), f"perturbation {delta_num}/2 failed for F={F}")

        if ones_prefix > max_ones_all:
            max_ones_all = ones_prefix

        if is_adm:
            admissible_count += 1
            if run_digit == 0:
                admissible_zero_runs += 1
            else:
                admissible_two_runs += 1
            if ones_prefix > max_ones_admissible:
                max_ones_admissible = ones_prefix

        if F in ((), (3,), (5,), (5, 7, 15)):
            named_reports[F] = (sign_label, EF, run_digit, ones_prefix)

    require(admissible_count == 64, f"expected 64 admissible subsets, got {admissible_count}")
    require(admissible_zero_runs == 4 and admissible_two_runs == 60, "admissible run split mismatch")
    require(all_zero_runs == 8 and all_two_runs == 248, "unrestricted run split mismatch")
    print(f"[S3] Admissible restrictions tested: {admissible_count}/64 PASS (all-0 runs: {admissible_zero_runs}, all-2 runs: {admissible_two_runs}, max 1s in 1..4093: {max_ones_admissible} <= {A1})")
    print(f"[S3] Unrestricted subsets tested: 256/256 PASS (all-0 runs: {all_zero_runs}, all-2 runs: {all_two_runs}, max 1s in 1..4093: {max_ones_all} <= {A1})")
    for F_key in ((), (3,), (5,), (5, 7, 15)):
        sgn, ef_val, rdig, ones_cnt = named_reports[F_key]
        print(f"[S3] Case F={list(F_key)}: eta_sign={sgn}, E_F={ef_val}/45045, places 1281..4093 all-{rdig}, digit-1 count in 1..4093 = {ones_cnt}/4093")

    # 4. Sharpness of threshold 3^h = 27 around grid boundary (both signs, r in {-1, 0, 1})
    for r_grid in (-1, 0, 1):
        for half_c in (-53, -36, -1, 0, 1, 36, 53):  # |c| <= 26.5 < 27 = 3^3
            IB_c = ((2 * pow3_BA * r_grid + half_c) // 2) % pow3_B
            win_c = int_to_trits(IB_c, B1)[A1:run_end]
            expected_d = 0 if half_c >= 0 else 2
            require(all(d == expected_d for d in win_c), f"grid test failed at r={r_grid}, half_c={half_c}")
        # Sharp threshold violations at |c| >= 27 (half_c = +54 -> c=+27; half_c = -55 -> c=-27.5)
        trits_pos27 = int_to_trits(((2 * pow3_BA * r_grid + 54) // 2) % pow3_B, B1)
        trits_neg275 = int_to_trits(((2 * pow3_BA * r_grid - 55) // 2) % pow3_B, B1)
        require(trits_pos27[run_end - 1] == 1 and all(d == 0 for d in trits_pos27[A1:run_end - 1]),
                "expected digit 1 at exact boundary 4093 for +27*3^{-4096}")
        require(trits_neg275[run_end - 1] == 1 and all(d == 2 for d in trits_neg275[A1:run_end - 1]),
                "expected digit 1 at exact boundary 4093 for -27.5*3^{-4096}")
    print("[S4] Grid-boundary test PASS for r in {-1,0,1}: |w| < 27*3^(-4096) locks 1281..4093; w=+27*3^(-4096) and w=-27.5*3^(-4096) put digit 1 at place 4093")

    # 5. Negative control: selected index m = 17 inside prohibited gap (16, 4096]
    # D = {17} is admissible (1 not in D, d_D(17)=1 <= L(17)=4), but D cap (16, 4096] != empty.
    # 17 * 3^4096 * (y_{17} - U({17})) = -2 * 3^(4096 - 17) + eps, 0 < eps < 17 * 3^(4097 - 4112^2) < 1/2
    x_lo_17 = -2 * (3**(B1 - 17))
    q_17 = x_lo_17 // 17
    require((2 * x_lo_17 + 1) // 34 == q_17, "midpoint floor check failed for D={17}")
    trits_17 = int_to_trits(q_17 % pow3_B, B1)
    win_17 = trits_17[A1:run_end]
    counts_17 = [sum(1 for d in win_17 if d == dig) for dig in (0, 1, 2)]
    require(counts_17[0] > 0 and counts_17[1] > 0 and counts_17[2] > 0, "expected broken run for D={17}")
    print(f"[S5] Prohibited-gap control D=[17] at j=1: places 1281..4093 counts (0,1,2) = {tuple(counts_17)} (cancellation BROKEN as predicted)")

    # 6. Modular / symbolic checks at later scales j = 2, 3, 4 (NO expansion of 3^{B_2}) + tower bound
    N_scales = [16]
    for _ in range(3):
        N_scales.append(N_scales[-1] ** 3)

    for j_idx, Nj in enumerate(N_scales[1:], start=2):
        Aj = 5 * Nj * Nj
        Bj = Nj * Nj * Nj
        hj = 0
        while 3**hj <= Nj + 2:
            hj += 1
        require((2 * Nj - 1)**2 < 4 * Nj * Nj < Aj < Bj, f"inequalities failed at j={j_idx}")
        require(3**(hj - 1) <= Nj + 2 < 3**hj, f"h_j failed at j={j_idx}")

        # Test selector F_test = (5, 17, 4095) <= 4096 <= Nj
        F_test = (5, 17, 4095)
        err_sum = Fraction(0, 1)
        for m in F_test:
            require(m <= Nj, "test index exceeds Nj")
            v3, m_prime = strip_3(m)
            require(Aj > m + v3, "exponent underflow")
            rem_Aj = (2 * pow(3, Aj - m - v3, m_prime)) % m_prime
            rem_Bj = (2 * pow(3, Bj - m - v3, m_prime)) % m_prime
            # Verify modular consistency: {3^{Bj-Aj} * {3^{Aj} a_m}} == {3^{Bj} a_m}
            require((rem_Aj * pow(3, Bj - Aj, m_prime)) % m_prime == rem_Bj,
                    f"modular delta+e identity failed at j={j_idx}, m={m}")
            err_sum += Fraction(rem_Bj, m_prime)
        require(0 < err_sum < len(F_test) <= Nj // 2, f"error sum bound failed at j={j_idx}")
        # Check digit-1 frequency bound Aj / (Bj - hj) < 5 / (Nj - 1)
        require(Aj * (Nj - 1) < 5 * (Bj - hj), f"frequency decay bound failed at j={j_idx}")
        if j_idx == 2:
            rem_B2_17 = (2 * pow(3, Bj - 17, 17)) % 17
            print(f"[S6] Scale j=2 (N2={Nj}, A2={Aj}, B2={Bj}, h2={hj}): D=[17] restored, e_{{4096,17}}*3^B2 = {rem_B2_17}/17, F={list(F_test)} sum(e)*3^B2 = {err_sum}")
        else:
            print(f"[S6] Scale j={j_idx} (N{j_idx}=16^(3^{j_idx-1}), h{j_idx}={hj}): modular identity & sum(e)*3^B = {err_sum} < {len(F_test)} PASS, A/(B-h) < 5/(N-1) PASS")

    # Tower comparison check: T_0=1, T_1=2, T_2=4, T_3=16, T_4=65536, T_5=2^65536
    # Verify L(N_2)=4, L(N_3)=...=L(N_9)=5, and base case 4 * 3^(2^6) < 2^104 < 2^65536 = T_5
    require(4 * (3**1) <= 16 == 16 and 4096 <= 65536, "L(N_2)=4 check failed")
    require(4 * (3**8) == 26244 <= 65536 < 78732 == 4 * (3**9), "L(N_3..N_9)=5 check failed")
    lhs_r6 = 4 * (3**(2**6))
    require(lhs_r6 < (1 << 104) < (1 << 65536), "base case r=6 of T_{r-1} > 4*3^(2^r) failed")
    print(f"[S6] Tower comparison PASS: L(N2)=4, L(N3..N9)=5, and 4*3^(2^6) = {lhs_r6} < 2^104 < 2^65536 = T5")
    print("ALL B2 INDEPENDENT CHECKS PASSED")

if __name__ == "__main__":
    main()
```

### 6.4 Verbatim Hail output
```text
3b83e405a730a0336a5d219ff71a466f510c3fb9ea7fc42077b87565fce413b9  /tmp/phase79_b2_audit_372daa93.py
33dd9421071f99931f128041059fed122cb4332002ba8a084d0ccf1ebd1e48dc  /tmp/phase79_b2_out1_372daa93.txt
EXIT_CODES plain=0 opt=0 cmp=0
[S1] N1=16, A1=1280, B1=4096, h1=3, run=[1281,4093] (len=2813)
[S1] zero-rounding m: [1, 3, 9]; nonzero-rounding (m, remA, remB): [(5, 4, 4), (7, 6, 5), (11, 8, 2), (13, 6, 2), (15, 6, 6)]
[S2] All ratios 0 < gamma_{k+1} < (2/3)*3^(-2k)*gamma_k <= 3^(-2k)*gamma_k verified for 1<=k<=40
[S2] Realized transitions (mod_k, mod_{k+1}): [(False, False), (False, True), (True, False)] (mod->mod absent by parity, envelope also checked)
[S3] Admissible restrictions tested: 64/64 PASS (all-0 runs: 4, all-2 runs: 60, max 1s in 1..4093: 843 <= 1280)
[S3] Unrestricted subsets tested: 256/256 PASS (all-0 runs: 8, all-2 runs: 248, max 1s in 1..4093: 843 <= 1280)
[S3] Case F=[]: eta_sign=ZERO, E_F=0/45045, places 1281..4093 all-0, digit-1 count in 1..4093 = 0/4093
[S3] Case F=[3]: eta_sign=POS, E_F=0/45045, places 1281..4093 all-0, digit-1 count in 1..4093 = 2/4093
[S3] Case F=[5]: eta_sign=NEG, E_F=36036/45045, places 1281..4093 all-2, digit-1 count in 1..4093 = 637/4093
[S3] Case F=[5, 7, 15]: eta_sign=NEG, E_F=86229/45045, places 1281..4093 all-2, digit-1 count in 1..4093 = 423/4093
[S4] Grid-boundary test PASS for r in {-1,0,1}: |w| < 27*3^(-4096) locks 1281..4093; w=+27*3^(-4096) and w=-27.5*3^(-4096) put digit 1 at place 4093
[S5] Prohibited-gap control D=[17] at j=1: places 1281..4093 counts (0,1,2) = (880, 1054, 879) (cancellation BROKEN as predicted)
[S6] Scale j=2 (N2=4096, A2=83886080, B2=68719476736, h2=8): D=[17] restored, e_{4096,17}*3^B2 = 12/17, F=[5, 17, 4095] sum(e)*3^B2 = 16816/7735
[S6] Scale j=3 (N3=16^(3^2), h3=23): modular identity & sum(e)*3^B = 16816/7735 < 3 PASS, A/(B-h) < 5/(N-1) PASS
[S6] Scale j=4 (N4=16^(3^3), h4=69): modular identity & sum(e)*3^B = 16816/7735 < 3 PASS, A/(B-h) < 5/(N-1) PASS
[S6] Tower comparison PASS: L(N2)=4, L(N3..N9)=5, and 4*3^(2^6) = 13734735281170049938631396357124 < 2^104 < 2^65536 = T5
ALL B2 INDEPENDENT CHECKS PASSED
```
*(Note on `[S6]` constant `16816/7735` across $j = 2, 3, 4$: the reduced denominator for $F = \{5, 17, 4095\}$ after stripping $3^2 \mid 4095$ is $\mathrm{lcm}(5, 17, 455) = 7735 = 5 \cdot 7 \cdot 13 \cdot 17$, whose Carmichael exponent is $\lambda(7735) = \mathrm{lcm}(4, 6, 12, 16) = 48$; since $16^2 = 256 \equiv 16 \pmod{48}$, every scale endpoint $B_j = 16^{3^j}$ for $j \ge 1$ satisfies $B_j \equiv 16 \pmod{48}$, making $3^{B_j} a_m \bmod 1$ genuinely independent of $j \ge 1$ on $F$.)*
