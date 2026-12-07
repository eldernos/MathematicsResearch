# Phase 54 W2-Ex-Log · Paired ln 2 heads, carry automata, and two Stoneham clocks

**Lane header.**

1. **Quantified goal.** Combine the exact $(x, cx)$ carry-automaton framework of [W1-Pi](w1-pi-linked-bbp-astra.md) with the anchored paired logarithm heads $(L_q, S_{q-1})$ of [W1-Log](w1-log-paired-opus.md) and the Phase 53 Stoneham clock $\alpha_{2,3}$: (i) classify multi-multiplier forcing automata in bases 3 and 4; (ii) derive quantitative logarithmic lower bounds for $(\ln 2, 9\ln 2)$ in base 4 and $(\ln 2, 4\ln 2, 7\ln 2)$ in base 3 using Marcovecchio's irrationality measure; (iii) quantify the exact collapse of jointly avoiding window words on $D$-digit windows; and (iv) test whether running the Stoneham clock simultaneously on $x$ and $9x$ breaks the unanchored translation barrier or sharpens anchored proxy exclusion.
2. **Strongest prior result.** [W1-Pi §3](w1-pi-linked-bbp-astra.md#3-which-integer-multiple-forces-a-third-digit) proved that for every irrational $x$, at least one of $x$ and $9x$ has at least three recurrent base-4 digits (with $9$ minimal) and deduced $\max(H_3(N;\pi), H_3(N;9\pi)) \ge \frac{\log N}{8\log(711/100)} - O_\pi(1)$ from Zeilberger–Zudilin. [W1-Log §6–§7](w1-log-paired-opus.md#6-theorem-a-anchored-pairs-exclude-the-universal-steering-countermodel) (Revision R1) proved Theorem A (anchored $(L_q, S_{q-1})$ uniformly excludes universal steering) and exhausted all anchored two-letter proxies at $q = 27, 81, 243$, while proving by a fifth-order Bonferroni bound that unanchored $(L_{243}, S_{242})$ steers every 252-bit cylinder.
3. **First missing implication.** Every carry-automaton bound is invariant under rational translation $(x, c_1 x, \dots, c_r x) \mapsto (x+\Delta, c_1(x+\Delta), \dots, c_r(x+\Delta))$ and constrains the tuple jointly rather than $\ln 2$ alone. On the paired-head side, excluding translation proxies does not locate the designated shift-zero remainder phase $\rho = \{4^{n_0}(\ln 2 - \alpha_{2,3})\}$ on infinitely many windows.
4. **Proposed new input.** (a) Product carry automata for tuples $(x, c_1 x, \dots, c_r x)$ in bases 3 and 4, yielding the minimal base-3 forcing triple $(x, 4x, 7x)$; (b) quantitative logarithmic rates for $\ln 2$ via Marcovecchio (2009); (c) exact subset-construction counting of jointly avoiding $D$-digit window words; and (d) simultaneous two-clock Stoneham protection on $(x, 9x)$ via exact low-to-high carry DP on $9 \cdot 4^D$ cells, exhaustive anchored DFS, and fifth-order Bonferroni steering.
5. **Closest counterexample.** (a) For a single multiplier, no $c \le 200$ forces all four base-4 digits and no $c \le 300$ forces all three base-3 digits; for base-4 triples, no $1 \le c_1 < c_2 \le 12$ forces all four digits. (b) On the unanchored pair $(L_{243}, S_{242})$ ($D = 126$), even though adding the $9x$ Stoneham clock cuts the unprotected remainder measure from $\approx 2^{-51}$ to $\approx 2^{-99}$, a fifth-order Bonferroni bound guarantees at least two admissible phase indices in **every** cell of width $1/(9 \cdot 4^{126})$. An explicit 334-bit denominator-preserving translate $\Delta = c/G$ ($j = 6$) removes every protected shift and every base-4 zero from **both** $\ln 2 + \Delta$ and $9(\ln 2 + \Delta)$ across the entire 126-digit window $n = 126..250$. (c) On the anchored pair $(L_{27}, S_{27})$ ($G_{\rm free} = 54{,}675$), 8 admissible nonzero translates still evade both clocks simultaneously.
6. **Smallest worthwhile success.** Delivered below: Theorem 1 (universal base-3 forcing triple $(x, 4x, 7x)$ with minimality and finite negative classifications), Theorem 2 (quantitative logarithmic growth for $(\ln 2, 9\ln 2)$ in base 4 and $(\ln 2, 4\ln 2, 7\ln 2)$ in base 3), Theorem 3 (exact linear $O(D)$ collapse of jointly avoiding window words), and §6–§7 (exact two-clock measure DP, anchored two-clock exclusion through $q = 243$, and the unanchored two-clock Bonferroni barrier at $q = 243$). **No new single-coordinate digit theorem for $\ln 2$ itself is proved. `OB-12`, a third recurrent base-4 digit of $\ln 2$, and all three recurrent base-3 digits of $\ln 2$ remain Open.**

**Evidence key.** Every claim carries one of `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, or `Open`. No claim in this note is `Kernel-verified` or `Lean-supported paper proof`. Finite digit counts are finite measurements only and authorize no benchmark status change. Self-review and cross-model review are not independent human peer review. All digit expansions are greedy fractional expansions (with the terminating convention for rationals).

---

## 1. Product carry automata in bases 3 and 4

Fix a radix $b \ge 3$, positive integer multipliers $c_1, \dots, c_r \ge 1$, and digit alphabets $S, T_1, \dots, T_r \subseteq \{0, \dots, b-1\}$. For a real $x$, set $u_i = \{b^i x\}$, $v_i^{(j)} = \{c_j u_i\}$, and carry $h_i^{(j)} = \lfloor c_j u_i \rfloor \in \{0, \dots, c_j - 1\}$, with radix-$b$ digits $d_i = \lfloor b u_i \rfloor$ and $e_i^{(j)} = \lfloor b v_i^{(j)} \rfloor$. Multiplying $c_j u_i = h_i^{(j)} + v_i^{(j)}$ by $b$ and substituting $b u_i = d_i + u_{i+1}$, $b v_i^{(j)} = e_i^{(j)} + v_{i+1}^{(j)}$, and $c_j u_{i+1} = h_{i+1}^{(j)} + v_{i+1}^{(j)}$ yields the exact transition law
\[
h_{i+1}^{(j)} = b h_i^{(j)} + e_i^{(j)} - c_j d_i \in \{0, \dots, c_j - 1\} \qquad (1 \le j \le r).
\]
Define the **product carry automaton** $\mathcal{A}(b; c_1, \dots, c_r; S, T_1, \dots, T_r)$ as the finite directed labelled graph on vertex set $V = \prod_{j=1}^r \{0, \dots, c_j - 1\}$ with an edge $s \xrightarrow{(d, e_1, \dots, e_r)} t$ whenever $(d, e_1, \dots, e_r) \in S \times T_1 \times \dots \times T_r$ and $t^{(j)} = b s^{(j)} + e_j - c_j d \in \{0, \dots, c_j - 1\}$ for every $j$. Note that the transition is deterministic given $(s, d, e_1, \dots, e_r)$.

An outgoing edge $s \to v$ is **internal** (to the strongly connected component of $s$) if $s$ is reachable from $v$. A vertex is **branching** if it has at least two distinct internal outgoing edges (distinguished by target or label).

**Proposition 1 (Paper proof; multi-multiplier branching criterion).** Let $k \in \{3, \dots, b\}$. The following are equivalent:

1. For every irrational $x$, at least one of $x, c_1 x, \dots, c_r x$ has at least $k$ recurrent radix-$b$ digits.
2. For every tuple of $(k-1)$-letter alphabets $(S, T_1, \dots, T_r)$, the product carry automaton $\mathcal{A}(b; c_1, \dots, c_r; S, T_1, \dots, T_r)$ has no branching vertex.

*Proof.* $(2 \Rightarrow 1)$. Suppose $x$ is a real number such that $x$ and every $c_j x$ eventually use at most $k-1$ radix-$b$ digits. Passing to a tail $b^m x$, there is a tuple of $(k-1)$-letter alphabets $(S, T_1, \dots, T_r)$ in which the carry sequence $(h_i^{(1)}, \dots, h_i^{(r)})$ traces an infinite path in $\mathcal{A}$. Because $V$ is finite, the path eventually stays inside a single strongly connected component $C$ containing at least one edge. By (2), every vertex of $C$ has out-degree $1$ inside $C$, so $C$ is a simple directed cycle. Hence $(d_i)$ is eventually periodic and $x$ is rational.

$(1 \Rightarrow 2)$. Suppose some vertex $s = (h_0^{(1)}, \dots, h_0^{(r)})$ has two distinct internal outgoing edges $(v_1, \ell_1) \ne (v_2, \ell_2)$. Because the transition function is deterministic given $(s, \ell)$, the labels must satisfy $\ell_1 \ne \ell_2$. Completing each edge inside the strongly connected component of $s$ gives two closed walks $L_1, L_2$ from $s$ to $s$ whose first labels differ. Since their first labels differ, $\{L_1, L_2\}$ is a prefix-free code on label strings, so $\{L_1, L_2\}^{\mathbb{N}}$ maps injectively into infinite label-paths starting at $s$, yielding $2^{\aleph_0}$ distinct infinite paths. For any infinite path with labels $(d_i, e_i^{(1)}, \dots, e_i^{(r)})$, set $u = \sum_{i \ge 0} d_i b^{-i-1}$ and $v^{(j)} = \sum_{i \ge 0} e_i^{(j)} b^{-i-1}$. Telescoping the carry relation gives $c_j u = h_0^{(j)} + v^{(j)}$ for every $j$. Thus a fixed real $u \in [0, 1]$ determines every $v^{(j)}$ uniquely, and since each real in $[0, 1]$ has at most two base-$b$ expansions, at most $2^{r+1}$ paths can correspond to the same $u$. Because $2^{\aleph_0}$ paths arise, uncountably many correspond to irrational $u$, for which every base-$b$ expansion is unique and agrees with the greedy expansion. Such an irrational $u$ violates (1). $\square$

**Lemma 1 (Paper proof; sparse-block irrationality witness).** Suppose an integer $m \ge 1$ satisfies $|\operatorname{digits}_b(m) \cup \{0\}| \le k-1$ and $|\operatorname{digits}_b(c_j m) \cup \{0\}| \le k-1$ for every $1 \le j \le r$. Choose $n_0$ large enough that $b^{n_0! - (n_0 - 1)!} > \max(1, c_1, \dots, c_r) \cdot m$. Then $x = \sum_{n \ge n_0} m b^{-n!}$ is irrational and each of $x, c_1 x, \dots, c_r x$ uses at most $k-1$ base-$b$ digits.

*Proof.* The factorial gaps strictly exceed the base-$b$ lengths of $m$ and every $c_j m$, so no carries occur between distinct blocks and every block is separated by zeros. The unbounded zero gaps rule out eventual periodicity, so $x$ is irrational. $\square$

Define the **height** of an automaton with no branching vertices as the maximum number of distinct cyclic strongly connected components (each a simple cycle) visited along any directed path.

**Theorem 1 (Paper proof with finite classification).**

1. **Base 4, $k = 3$, pair $(x, cx)$ (replay and sharpened structure of [W1-Pi §3](w1-pi-linked-bbp-astra.md#3-which-integer-multiple-forces-a-third-digit)).** For every irrational $x$, at least one of $x$ and $9x$ has at least three recurrent base-4 digits, and $c = 9$ is minimal ($c = 1, \dots, 8$ all branch and have sparse-block witnesses $m \in \{1, 2, 3\}$). Over all $36$ ordered pairs of two-letter base-4 alphabets for $c = 9$, the height distribution is $\{0: 1,\ 1: 32,\ 2: 3\}$, the maximum cycle length is **4** (sharpening W1-Pi's vertex-count bound $9$), and the maximum number of inter-component edges on any path is **5** (sharpening W1-Pi's bound $8$).
2. **Base 3, $k = 3$, triple $(x, 4x, 7x)$ (new).** For every irrational $x$, at least one of $x, 4x, 7x$ has **all three base-3 digits $\{0, 1, 2\}$ recurrent**. Among all pairs $1 \le c_1 < c_2 \le 12$, exactly $12$ pairs force all three ternary digits:
   \[
   (4, 7),\ (5, 8),\ (7, 8),\ (2, 11),\ (4, 11),\ (5, 11),\ (6, 11),\ (7, 11),\ (8, 11),\ (10, 11),\ (7, 12),\ (11, 12).
   \]
   The pair **$(4, 7)$** is minimal both in $(c_2, c_1)$ lexicographic order (minimal maximum multiplier $c_2 = 7$, then minimal $c_1 = 4$) and by multiplier sum $c_1 + c_2 = 11$ (since $c_2 \ge 13$ forces $c_1 + c_2 \ge 14$). Every one of the $18$ pairs preceding $(4, 7)$ in $(c_2, c_1)$ order has an explicit sparse-block witness $m \in \{1, 2, 4\}$. Over all $27$ ordered triples of two-letter base-3 alphabets for $(4, 7)$, the height distribution is $\{0: 2,\ 1: 23,\ 2: 2\}$, the maximum cycle length is **3**, and the maximum number of inter-component edges on any path is **5**.
3. **Finite negative classifications (Finite certificate).**
   - *Base 4, $k = 4$ (all four digits), single multiplier $(x, cx)$:* every $1 \le c \le 200$ has a branching recurrent component (no forcing) and an explicit sparse-block witness $m < 4096$.
   - *Base 3, $k = 3$ (all three digits), single multiplier $(x, cx)$:* every $1 \le c \le 300$ has a branching recurrent component (no forcing). Explicit sparse-block witnesses $m < 20{,}000$ exist for $267$ of the $300$ values; the remaining $33$ values ($c \in \{16, 43, 46, 48, 49, 52, 104, 124, 127, 129, 130, 133, 136, 138, 139, 142, 144, 145, 147, 148, 151, 154, 156, 157, 160, 199, 208, 221, 227, 239, 269, 277, 296\}$) are certified by branching via Proposition 1.
   - *Base 4, $k = 4$, triple $(x, c_1 x, c_2 x)$:* no pair with $1 \le c_1 < c_2 \le 12$ forces all four quaternary digits.

*Proof.* Every claim in (1)–(3) follows from Proposition 1, Lemma 1, and the exhaustive exact graph verification in section `[1]` of [scripts/phase54_w2_ex_log_opus.py](../../scripts/phase54_w2_ex_log_opus.py). Sparse-block witnesses for $c = 1, \dots, 8$ in base 4 are $(c, m) = (1,1),(2,1),(3,1),(4,1),(5,1),(6,2),(7,3),(8,1)$; for the $18$ pairs preceding $(4, 7)$ in base 3, they are $m = 1$ for $(1,2),(1,3),(2,3),(1,4),(2,4),(3,4),(1,6),(2,6),(3,6),(4,6)$, $m = 2$ for $(1,5),(2,5),(3,5),(4,5),(5,6)$, and $m = 4$ for $(1,7),(2,7),(3,7)$. $\square$

Whether any single multiplier $c > 200$ (base 4, $k = 4$) or $c > 300$ (base 3, $k = 3$), or any base-4 triple with $c_2 > 12$, forces all $b$ digits remains **Open**.

---

## 2. Quantitative logarithmic growth via Marcovecchio's measure

We combine the sharpened structural bounds of Theorem 1 with published irrationality measures (**External input**):

- **$\ln 2$:** R. Marcovecchio, *The Rhin–Viola method for $\log 2$*, Acta Arith. **139** (2009), 147–184, Theorem 1.1: $\mu(\ln 2) \le 3.57455391 < 358/100 =: \eta_{\ln 2}$.
- **$\pi$:** D. Zeilberger and W. Zudilin, *The irrationality measure of $\pi$ is at most $7.103205334137\dots$*, Mosc. J. Comb. Number Theory **9** (2020), 407–419 ([arXiv:1912.06345v2](https://arxiv.org/pdf/1912.06345)): $\mu(\pi) \le 7.103205334137\dots < 711/100 =: \eta_\pi$.
- **Quadratic irrationals:** by Liouville's theorem (classical), every quadratic irrational $x$ satisfies $|x - p/q| \ge c_x q^{-2}$ with $\eta = 2$ directly.

For any irrational $x$ satisfying $|x - p/q| \ge c_x q^{-\eta}$ ($c_x > 0$, all integers $p, q$ with $q \ge 1$), let $H_3(N; y)$ denote the third-largest of the four base-4 digit counts of $y$ in places $1, \dots, N$, and let $H_{\min}(N; y)$ denote the least of the three base-3 digit counts of $y$ in places $1, \dots, N$.

**Theorem 2 (Paper proof using External input).** Let $x$ be irrational with $|x - p/q| \ge c_x q^{-\eta}$ ($\eta > 1$).

1. **Base 4, pair $(x, 9x)$.** For all $N \ge 2$,
   \[
   H_3(N; x) + H_3(N; 9x) \ge \frac{\log N}{4 \log \eta} - O_x(1), \qquad
   \max\big(H_3(N; x), H_3(N; 9x)\big) \ge \frac{\log N}{8 \log \eta} - O_x(1).
   \]
2. **Base 3, triple $(x, 4x, 7x)$.** For all $N \ge 2$,
   \[
   H_{\min}(N; x) + H_{\min}(N; 4x) + H_{\min}(N; 7x) \ge \frac{\log N}{2 \log \eta} - O_x(1), \qquad
   \max_{c \in \{1, 4, 7\}} H_{\min}(N; cx) \ge \frac{\log N}{6 \log \eta} - O_x(1).
   \]

*Proof.* Let $(b; c_1, \dots, c_r)$ be either $(4; 9)$ with $L_{\max} = 4$ or $(3; 4, 7)$ with $L_{\max} = 3$. Fix any tuple of two-letter base-$b$ alphabets $(S, T_1, \dots, T_r)$. By Theorem 1, the product carry automaton has no branching vertices, height $h \le 2$, maximum cycle length $L_{\max}$, and at most $t = 5$ inter-component edges on any path.

Suppose $a < b'$ are two consecutive positions at which at least one coordinate of the tuple $(x, c_1 x, \dots, c_r x)$ escapes its assigned alphabet $(S, T_1, \dots, T_r)$, so places $a+1, \dots, b'-1$ trace a valid path in the automaton. That path decomposes into at most two stays inside simple cycles of period $L \le L_{\max}$, separated and flanked by at most $5$ inter-component edges. If a cyclic stay starts after prefix length $p$ and lasts $\ell$ digits, then $x$ lies in the same closed $b^{-(p+\ell)}$-cylinder as the rational periodic series $P/Q$ whose digits follow the prefix of length $p$ and then repeat the cycle block of length $L$ (covering all-$(b-1)$ cycles whose rational limit terminates), so $Q \mid b^p (b^L - 1) \le b^p (b^{L_{\max}} - 1)$. Since $x$ is irrational, $0 < |x - P/Q| \le b^{-(p+\ell)}$. Combining with $|x - P/Q| \ge c_x Q^{-\eta}$ gives
\[
b^{-(p+\ell)} \ge c_x \big(b^{L_{\max}} - 1\big)^{-\eta} b^{-\eta p} \implies p + \ell \le \eta p + C_x,
\]
with $C_x$ uniform over all alphabet tuples. Composing at most two cyclic stays and at most $5$ inter-component edges yields $b' \le \eta^2 a + C'_x$ uniformly over all alphabet tuples.

Iterating $a_{m+1} \le \eta^2 a_m + C'_x$ via $u_m = a_m + C'_x / (\eta^2 - 1)$ gives $u_m \le \eta^{2m} u_0$. If $M$ is the number of simultaneous escape positions in $\{1, \dots, N\}$, then $N < a_{M+1} < \eta^{2(M+1)} u_0$, hence
\[
M \ge \frac{\log N}{2 \log \eta} - O_x(1),
\]
uniformly over all alphabet tuples.

For (1), choose $S$ and $T$ to be the two most frequent base-4 digits of $x$ and $9x$ in $\{1, \dots, N\}$. In base 4, the complement of a two-letter alphabet has two letters, each occurring at most $H_3(N; \cdot)$ times, so the union bound gives $2 H_3(N; x) + 2 H_3(N; 9x) \ge M$. Dividing by $2$ yields the sum bound, and averaging yields the max bound.

For (2), choose $S, T_1, T_2$ to be the two most frequent base-3 digits of $x, 4x, 7x$ in $\{1, \dots, N\}$. Because $b = 3$, the complement of a two-letter alphabet is a **single** digit, occurring exactly $H_{\min}(N; \cdot)$ times. Hence $H_{\min}(N; x) + H_{\min}(N; 4x) + H_{\min}(N; 7x) \ge M$ directly (with no factor of $2$), yielding both inequalities. $\square$

**Exact numerical constants (Finite certificate for the rational $\log$-enclosures, applied to Theorem 2).**

| constant & $\eta$ | family | sum coeff lower bound | sum coeff upper bound | max coeff lower bound |
|---|---|---|---|---|
| $\ln 2$, $\eta = 358/100$ | base 4, $(x, 9x)$ | $0.196022653$ | $0.196022654$ | $0.098011326$ |
| $\pi$, $\eta = 711/100$ | base 4, $(x, 9x)$ | $0.127453333$ | $0.127453334$ | $0.063726666$ |
| quadratic, $\eta = 2$ | base 4, $(x, 9x)$ | $0.360673760$ | $0.360673761$ | $0.180336880$ |
| $\ln 2$, $\eta = 358/100$ | base 3, $(x, 4x, 7x)$ | $0.392045306$ | — | $0.130681768$ |

The ratio $\ln(711/100) / \ln(358/100)$ lies in $(153/100, 154/100)$: Marcovecchio's bound gives a constant for $(\ln 2, 9\ln 2)$ more than $53\%$ larger than the corresponding constant for $(\pi, 9\pi)$.

**Scope limitations.** In Theorem 2, the maximizing coordinate can vary with $N$, the lower bounds are $\Omega(\log N)$ (hence supply no positive lower density and no $D^+ < 1$), and every inequality holds verbatim for every rational translate $x + r$ (with $O_{x,r}(1)$ depending on $r$).

---

## 3. Finite digit measurements

**Finite certificate (finite measurements only; zero asymptotic implication).** Certified from the $2^{-1588}$ rational enclosure of $\ln 2$:

- **Base 4 ($N = 760$ digits):** $\ln 2$ has digit counts $[181, 191, 190, 198]$ ($H_3 = 190$); $9\ln 2$ has digit counts $[197, 188, 209, 166]$ ($H_3 = 188$).
- **Base 3 ($M = 900$ digits):** $\ln 2$ has digit counts $[317, 287, 296]$; $4\ln 2$ has $[272, 276, 352]$; $7\ln 2$ has $[311, 274, 315]$.

---

## 4. Linear collapse of jointly avoiding window words

Consider a $D$-digit base-4 window of a real $y \in [0, 1)$. For two-letter alphabets $S, T \subset \{0, 1, 2, 3\}$, let $W_D(S, T)$ be the number of base-4 words $w = d_1 \dots d_D \in S^D$ for which there exists a real $u_0 \in [0, 1)$ whose first $D$ base-4 digits equal $w$ and whose multiple $9 u_0$ has its first $D$ fractional base-4 digits in $T^D$.

**Theorem 3 (Paper proof with finite certificate).**

1. $W_D(S, T)$ equals the exact number of input words $w \in S^D$ accepted by the carry automaton $\mathcal{A}(4; 9; S, T)$ from any starting state $h_0 \in \{0, \dots, 8\}$.
2. Across all $36$ ordered pairs $(S, T)$ of two-letter base-4 alphabets,
   \[
   \sum_{S, T} W_D(S, T) = O(D) \qquad (D \to \infty),
   \]
   collapsing from the single-coordinate avoiding count $6 \cdot 2^D$ (exponential) to linear growth in $D$.

*Proof.* (1) Necessity follows from the carry recurrence $h_{i+1} = 4 h_i + e_{i+1} - 9 d_{i+1} \in \{0, \dots, 8\}$ applied to $u_0$ and $h_0 = \lfloor 9 u_0 \rfloor$. Conversely, given an accepted path $(h_0, \dots, h_D)$ with labels $(d_i, e_i)$, pick any $u_D \in [h_D/9, (h_D + 1)/9)$ and set $u_0 = \sum_{i=1}^D d_i 4^{-i} + 4^{-D} u_D$. Telescoping gives $9 u_0 = h_0 + \sum_{i=1}^D e_i 4^{-i} + 4^{-D}(9 u_D - h_D)$ with $9 u_D - h_D \in [0, 1)$, so $u_0$ realizes both $w$ and $e_1 \dots e_D \in T^D$.

(2) By Theorem 1(1), every cyclic strongly connected component of $\mathcal{A}(4; 9; S, T)$ is a simple cycle, every directed path visits at most $h \le 2$ cyclic components, and every path takes at most $t \le 5$ inter-component edges. A path of length $D$ is therefore determined by its finite skeleton (the sequence of visited components, entry/exit vertices, and specific inter-component edges: finitely many choices independent of $D$) together with the split of the remaining $D - r$ steps between at most two cyclic components (at most $D + 1$ choices). Hence the total number of accepted paths—and a fortiori $W_D(S, T)$—is $O(D)$ for every pair $(S, T)$. $\square$

**Exact powerset-DP counts (Finite certificate).** Running exact subset construction over subsets of $\{0, \dots, 8\}$ in section `[4]` of the verifier counts every accepted word $w \in S^D$ exactly once:

| window length $D$ | $\sum_{S, T} W_D(S, T)$ (36 pairs) | $\max_{S, T} W_D(S, T)$ | single-alphabet $6 \cdot 2^D$ |
|---|---|---|---|
| $15$ ($q = 27$) | $196$ | $30$ | $196{,}608$ |
| $42$ ($q = 81$) | $304$ | $84$ | $26{,}388{,}279{,}066{,}624$ |
| $126$ ($q = 243$) | $640$ | $252$ | $510{,}423{,}550{,}381{,}407{,}695{,}195{,}061{,}911{,}147{,}652{,}317{,}184$ |

Thus imposing simultaneous two-letter avoidance on $(y, 9y)$ shrinks the ordered alphabet-pair incidence count $\sum_{S, T} W_D(S, T)$ from $6 \cdot 2^D$ to linear $O(D)$ (`196`, `304`, `640` at $D = 15, 42, 126$), and the union of distinct input words shrinks from $6 \cdot 2^D - 8$ to `132`, `240`, `576` respectively (confirmed in [R2-Ex-Log-Astra](r2-ex-log-review-astra.md)).

---

## 5. Mandatory controls (`2/5` and `BA-243`)

Every structural claim is checked on the two mandatory Phase 53–54 controls (section `[5]` of the verifier):

1. **Rational control $y = 2/5$ (Paper proof + Finite certificate).** In base 4, $2/5 = 0.\overline{12}_4$ and $9 \cdot (2/5) = 18/5 = 3.\overline{21}_4$. Both fractional expansions stay permanently in $\{1, 2\}$. This is consistent with Theorem 1 because $2/5$ is rational: it traces a length-2 simple cycle in $\mathcal{A}(4; 9; \{1, 2\}, \{1, 2\})$.
2. **Irrational `BA-243` control (Paper proof + Finite certificate).** Let $y$ be the `BA-243` irrational avoider whose base-4 digit pairs are $21$ at square pair indices $t = k^2$ and $12$ elsewhere, so $y$ uses only $\{1, 2\}$. Because $y$ is irrational, Theorem 1 forces $9y$ to have at least three recurrent base-4 digits. On places $1..390$ (certified from the $4^{-400}$ enclosure), $9y$ already hits **all four** base-4 digits $\{0, 1, 2, 3\}$, with its first six escapes from $\{1, 2\}$ occurring at places $2, 6, 8, 16, 18, 30$.

| mechanism | rational control $2/5$ | irrational `BA-243` control | status |
|---|---|---|---|
| $(x, 9x)$ carry automaton (Thm 1) | allowed (rational simple cycle in $\{1,2\}^2$) | $9y$ forced to $\ge 3$ recurrent digits (all 4 digits by place 390) | Paper proof + Finite certificate |
| quantitative bound (Thm 2) | does not apply (rational) | applies if $\mu(y) < \infty$; forces escapes in $9y$ | Paper proof (External input for $\ln 2$) |
| unanchored two-clock paired heads (§7) | realised on $n=126..250$ (via W1-Log Bonferroni) | realised on $n=126..250$ (via W1-Log Bonferroni); separate joint zero-free cell realised ($j=6$, first coordinate uses digit 3 so distinct from literal `2/5`/`BA-243`) | Finite certificate (barrier) |

---

## 6. Simultaneous two-clock Stoneham protection on $(x, 9x)$

Write $x = \ln 2$, $S = \alpha_{2,3} = \sum_{i \ge 1} 3^{-i} 2^{-3^i}$, and $R = x - S$. On the Phase 53–54 window $n \in J_m \cap I_p = [n_0, n_1]$ ($q = 3^m$, $q < p < 4q/3$, $L = n_1 - n_0 + 1$ shifts, $D = L + 1$ base-4 digits, $k = 2n$), define for each multiplier $M \in \{1, 9\}$ the core, remainder, and total two-digit base-4 words:
\[
u_n^{(M)} = \lfloor 16 \{2^k M S\} \rfloor, \qquad
v_n^{(M)} = \lfloor 16 \{2^k M R\} \rfloor, \qquad
w_n^{(M)} = \lfloor 16 \{2^k M x\} \rfloor.
\]

**Two-clock carry identity (Paper proof).** Since $M x = M S + M R$, we have $w_n^{(M)} \equiv u_n^{(M)} + v_n^{(M)} + c \pmod{16}$ with carry $c \in \{0, 1\}$. Consequently, whenever
\[
\big(u_n^{(M)} + v_n^{(M)}\big) \bmod 16 \in \{0, 1, 2, 3\},
\]
we have $w_n^{(M)} \in \{0, 1, 2, 3, 4\} = \{00_4, 01_4, 02_4, 03_4, 10_4\}$, forcing a base-4 zero of $M x$ at position $n+1$ or $n+2$. We call such a shift **protected** for the $M$-clock.

Because $9 = 3^2$, multiplying the Stoneham core $\alpha_{2,3}$ by $9$ preserves its 3-adic clock structure: for $m \ge 3$, the truncated head $9 S_m$ has exact 3-adic denominator $q/9 = 3^{m-2}$ while the shifted tail satisfies $9 \epsilon_n < 3/(16q) < 9/(16q)$, so $u_n^{(9)}$ agrees with the truncated clock $9 S_m$ throughout $J_m$; at $m = 2$ ($q = 9$), $9 S_2 = 3/8 + 1/512$ is dyadic and clears by $n = 5$, leaving $u_n^{(9)} = 0$ from the positive tail. The verifier reads all core words directly from the certified $2^{-1588}$ enclosure of $\alpha_{2,3}$.

**Finite certificate (protected-zero shifts for actual $\ln 2$ and $9\ln 2$).**

| $(q, p)$ | window $n$ ($L$ shifts) | $\ln 2$ protected | $9\ln 2$ protected | union (either clock) |
|---|---|---|---|---|
| $(9, 11)$ | $6..10$ ($5$) | $2$: $[6, 8]$ | $1$: $[6]$ | **2 of 5** |
| $(27, 29)$ | $15..28$ ($14$) | $2$: $[18, 21]$ | $4$: $[19, 21, 24, 25]$ | **5 of 14** |
| $(81, 83)$ | $42..82$ ($41$) | $12$: $[42,49,50,54,64,67,70,72,73,74,76,82]$ | $14$: $[43,47,48,50,53,59,60,64,65,67,69,75,80,81]$ | **23 of 41** |
| $(243, 251)$ | $126..250$ ($125$) | $29$ shifts | $32$ shifts | **55 of 125** |

### Exact Lebesgue measure of the joint unprotected remainder set

**Proposition 2 (Paper proof; exact cell partition on $9 \cdot 4^D$ intervals).** Fix a window $n_0..n_1$ ($D = n_1 - n_0 + 2$) and its core words $u_1^{(1)}, \dots, u_{D-1}^{(1)}$ and $u_1^{(9)}, \dots, u_{D-1}^{(9)}$. Partition $[0, 1)$ into $9 \cdot 4^D$ half-open cells
\[
I_t = \left[\frac{t}{9 \cdot 4^D},\ \frac{t+1}{9 \cdot 4^D}\right), \qquad 0 \le t < 9 \cdot 4^D.
\]
Writing $t = 9 A + r$ ($0 \le A < 4^D$, $0 \le r < 9$), every remainder phase $\rho = \{4^{n_0} R\} \in I_t$ has the exact same first $D$ base-4 digits (the base-4 digits $a_1 \dots a_D$ of $A$) and the exact same first $D$ base-4 digits of $\{9\rho\}$ (the low $D$ base-4 digits $e_1 \dots e_D$ of $9A + r$). Hence whether $\rho$ is unprotected on both clocks is constant on each cell $I_t$, and the exact count $N_2$ of joint-unprotected cells is computed by a low-to-high base-4 multiplication DP over states $(\text{carry}, a_j, e_j) \in \{0,\dots,8\} \times \{0,1,2,3\}^2$ (at most $144$ states per step).

*Proof.* For $\rho \in I_t$, we have $4^D \rho \in [A + r/9, A + (r+1)/9) \subset [A, A+1)$, so $\lfloor 4^D \rho \rfloor = A$. Likewise $9 \cdot 4^D \rho \in [t, t+1)$, so $\lfloor 4^D \{9\rho\} \rfloor = \lfloor 4^D \cdot 9\rho \rfloor \bmod 4^D = t \bmod 4^D = (9A + r) \bmod 4^D$. Computing $9A + r$ from least significant digit $a_D$ upward maintains the outgoing base-4 carry $c_j = \lfloor (9 a_j + c_{j+1}) / 4 \rfloor \in \{0, \dots, 8\}$ (with $c_{D+1} = r$) and produces $e_j = (9 a_j + c_{j+1}) \bmod 4$; dropping $c_1$ takes the result modulo $4^D$. Checking $(u_j^{(1)} + 4 a_j + a_{j+1}) \bmod 16 \ge 4$ and $(u_j^{(9)} + 4 e_j + e_{j+1}) \bmod 16 \ge 4$ at every $j = D-1, \dots, 1$ counts every joint-unprotected cell $I_t$ exactly once. $\square$

**Finite certificate (exact unprotected measures $\mu_1 = N_1 / 4^D$ and $\mu_2 = N_2 / (9 \cdot 4^D)$).** As a consistency check, disabling the $9x$ clock in the cell DP reproduces $9 N_1$ identically at all three levels. Here $b(\mu) = \lfloor \log_2(1/\mu) \rfloor$ denotes the exact integer bit-decay floor:

| $(q, p)$ | $D$ | single-clock $N_1$ (of $4^D$) | $\mu_1$ scale | both-clocks $N_2$ (of $9 \cdot 4^D$) | $\mu_2$ scale |
|---|---|---|---|---|---|
| $(27, 29)$ | $15$ | $19{,}131{,}876$ | $\approx 2^{-5}$ ($b=5$) | $4{,}209{,}610$ | $\approx 2^{-11}$ ($b=11$) |
| $(81, 83)$ | $42$ | $145{,}891{,}985{,}508{,}683{,}145{,}612$ | $\approx 2^{-17}$ ($b=17$) | $24{,}463{,}876{,}857{,}233{,}310$ | $\approx 2^{-32}$ ($b=32$) |
| $(243, 251)$ | $126$ | $1{,}746{,}694{,}011{,}516{,}827{,}136{,}521{,}610{,}794{,}283{,}336{,}098{,}618{,}994{,}309{,}966{,}791{,}275{,}421{,}772$ | $\approx 2^{-51}$ ($b=51$) | $62{,}361{,}648{,}149{,}920{,}039{,}256{,}448{,}231{,}534{,}008{,}830{,}248{,}147{,}528{,}462$ | $\approx 2^{-99}$ ($b=99$) |

Running both clocks nearly squares the measure decay (from $\approx 2^{-51}$ to $\approx 2^{-99}$ at $q = 243$).

### Exhaustive two-clock proxy search on paired-head lattices

For a paired-head grid $G$ (either the anchored free lattice $G_{\rm free}$ of [W1-Log §6](w1-log-paired-opus.md#6-theorem-a-anchored-pairs-exclude-the-universal-steering-countermodel) or the unanchored band modulus $M$), we search for denominator-preserving translates $\Delta = c/G$ ($c \ne 0$) whose shifted remainder phase $\rho' = \{4^{n_0}(R + \Delta)\}$ keeps the $\ln 2$ clock—or both clocks—unprotected across the entire window.

**Soundness of prefix pruning (Paper proof).** At DFS depth $d$ with base-4 prefix $A = \lfloor 4^d \rho' \rfloor$, we have $9 \cdot 4^d \rho' \in [9A, 9A + 9)$, so $M_d := \lfloor 9 \cdot 4^d \rho' \rfloor \in [9A, 9A + 8]$. For any shift $1 \le i < d$, shifting right by $2(d - i - 1)$ bits extracts $\lfloor 4^{i+1} \cdot 9\rho' \rfloor = \lfloor M_d / 4^{d-i-1} \rfloor$. Whenever $\lfloor 9A / 4^{d-i-1} \rfloor = \lfloor (9A+8) / 4^{d-i-1} \rfloor$, the $9x$ remainder word $v_i^{(9)}$ is uniquely determined across the entire interval $[A/4^d, (A+1)/4^d)$, so pruning when $(u_i^{(9)} + v_i^{(9)}) \bmod 16 \le 3$ cannot discard any joint-unprotected phase. At every leaf $d = D$, both lower and upper phase enclosures are checked for exact agreement (requiring zero ambiguous leaves), and up to $40$ surviving nonzero translates per family are independently re-checked via direct fraction arithmetic.

**Finite certificate (all five tested paired-head families, zero ambiguous leaves).**

| proxy family | grid $G$ | unprotected ($\ln 2$ clock) | unprotected (both clocks) | DFS nodes (1-clk / 2-clk) |
|---|---|---|---|---|
| $(L_{27}, S_{26})$ anchored | $25$ | **0** | **0** | $281$ / $205$ |
| $(L_{27}, S_{27})$ anchored | $54{,}675$ | $396$ | **8** | $118{,}817$ / $30{,}093$ |
| $(L_{81}, S_{80})$ anchored | $1{,}225$ | **0** | **0** | $6{,}789$ / $3{,}105$ |
| $(L_{27}, S_{26})$ unanchored band $M$ | $1{,}956{,}955$ | $18{,}234$ | **446** | $1{,}677{,}669$ / $237{,}169$ |
| $(L_{243}, S_{242})$ anchored | $125{,}250{,}125$ | *(not separately run)* | **0** | — / $3{,}130{,}517$ |

In every family, the true point ($c = 0$) is protected. Adding the $9x$ clock cuts surviving unprotected proxies by $49.5\times$ on $(L_{27}, S_{27})$ ($396 \to 8$) and $40.9\times$ on unanchored $(L_{27}, S_{26})$ ($18{,}234 \to 446$), and certifies **zero** admissible nonzero joint-unprotected translates on anchored $(L_{27}, S_{26})$, $(L_{81}, S_{80})$, and $(L_{243}, S_{242})$.

---

## 7. The unanchored two-clock translation barrier at $q = 243$

Does coupling the $9x$ Stoneham clock to the paired head $(L_q, S_{q-1})$ overcome the unanchored translation obstruction of [W1-Log §5](w1-log-paired-opus.md#5-which-countermodels-survive)? **No.** At $q = 243$, even though the joint unprotected set has Lebesgue measure $\mu_2 \approx 2^{-99}$, the unanchored odd gcd $G = \operatorname{odd}(\gcd(\operatorname{den} L_{243}, \operatorname{den} S_{242}))$ has $334$ bits—vastly larger than the $256$-bit cell resolution $9 \cdot 4^{126}$—and a fifth-order Bonferroni sieve proves that **every** cell of length $1/(9 \cdot 4^{126})$ is populated by denominator-preserving translates.

**Theorem 4 (Finite certificate with fifth-order Bonferroni proof; unanchored two-clock barrier at $q = 243$).** For the unanchored pair $(L_{243}, S_{242})$ on window $n = 126..250$ ($D = 126$):

1. The odd gcd $G$ has $334$ bits and $50$ prime factors. For each prime $\ell \mid G$, the number $r_\ell$ of residue classes modulo $\ell$ that cancel a pole of $L_{243}$ or $S_{242}$ is $r_\ell = 1$ at $\ell \in \{19, 31\}$ and $r_\ell = 2$ at the other $48$ primes.
2. Every interval of length $1 / (9 \cdot 4^{126})$ lifts to a block of at least
   \[
   H = \left\lfloor \frac{G}{9 \cdot 4^{126}} \right\rfloor = 381{,}296{,}437{,}739{,}660{,}528{,}457{,}977
   \]
   consecutive integers in $\mathbb{Z}$, whose reductions modulo $G$ are distinct since $H < G$ (handling the wraparound cell containing the initial remainder phase cleanly). Truncating inclusion–exclusion at the negative fifth-order term and bounding each congruence-count error by $1$ per class gives
   \[
   \#\{\text{admissible indices in } I_t\}
   \ge \left\lfloor H \sum_{j=0}^5 (-1)^j e_j\big((r_\ell/\ell)_\ell\big) \right\rfloor - \sum_{j=1}^5 e_j\big((r_\ell)_\ell\big)
   = 20{,}116{,}880{,}910{,}527{,}693{,}211{,}033 - 64{,}705{,}475 > 1.
   \]
   Hence every one of the $9 \cdot 4^{126}$ cells—including all $N_2 \approx 6.236 \times 10^{46}$ joint-unprotected cells—contains at least one nonzero admissible offset $\Delta = c/G$ preserving both reduced denominators, their gcd, their difference, and both exact tails.
3. **Explicit joint-unprotected witness.** Targeting the midpoint of the joint-unprotected cell selected by the DP backtracking order,
   \[
   t = 1042193097256272595132882080680689041024210728929440855018638888705077774464
   \]
   (distinct from the spatially least joint-unprotected cell $t_{\min} = 770607075364083476487885606249948460829053717392862550031112393571181128961$, where midpoint steering at $j = 0$ leaves one base-4 zero per window), the offset at step $j = 6$ gives the explicit $334$-bit grid numerator
   \[
   c = 21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003
   \]
   over $G = 24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625$ ($\Delta = c/G$, with $\gcd(c, G) = 71$) such that:
   - $\operatorname{den}(L_{243} + \Delta) = \operatorname{den} L_{243}$ and $\operatorname{den}(S_{242} + \Delta) = \operatorname{den} S_{242}$;
   - neither $\ln 2 + \Delta$ nor $9(\ln 2 + \Delta)$ has a single protected shift on $n = 126..250$;
   - in fact, **both** $\ln 2 + \Delta$ and $9(\ln 2 + \Delta)$ have **zero** base-4 digits equal to $0$ across the entire $126$-digit window (digit counts $(0, 46, 58, 22)$ and $(0, 54, 49, 23)$, so the first coordinate uses digit 3 and differs from the literal `2/5` and `BA-243` control words).
4. For reference, the same Bonferroni function reproduces [R1-Log-Astra](r1-log-review-astra.md)'s 252-bit cylinder certificate ($H = 3{,}431{,}667{,}939{,}656{,}944{,}756{,}121{,}798$, floor $= 181{,}051{,}928{,}194{,}749{,}238{,}899{,}299$, CRT error $= 64{,}705{,}475$).

**Structural conclusion.** On the three tested levels, combining the carry automaton ($9x$) with the Stoneham clock shrinks the unprotected remainder measure ($\mu_2 \approx 2^{-99}$ vs $\mu_1 \approx 2^{-51}$ at $q = 243$) and reduces surviving proxies by roughly $40\times$–$50\times$ on the two tested families with survivors, **but it cannot bypass the need for anchored band residues at $q = 243$**. Without anchors (Theorem A of [W1-Log](w1-log-paired-opus.md#6-theorem-a-anchored-pairs-exclude-the-universal-steering-countermodel)), the free denominator $G$ overwhelms the joint cell resolution $9 \cdot 4^D$. With anchors, $G_{\rm free} < 2^{q+1}$ is small enough to forbid universal steering and gives zero two-clock proxies through $q = 243$, yet proving that the designated shift-zero phase $\{4^{n_0} R\}$ itself lands outside the unprotected set at infinitely many levels still requires an arithmetic phase-location input that neither carry automata nor translation-invariant paired-head data supply.

---

## 8. Open gaps

1. **Single-coordinate recurrence for $\ln 2$ (Open).** Establishing a third recurrent base-4 digit of $\ln 2$, all three recurrent base-3 digits of $\ln 2$, or `OB-12` (all four base-4 digits infinitely often) remains **Open**. Theorem 1–2 constrain the tuples $(\ln 2, 9\ln 2)$ and $(\ln 2, 4\ln 2, 7\ln 2)$ jointly without selecting $\ln 2$.
2. **Higher single-multiplier and base-4 triple forcing (Open).** Whether any single multiplier $c > 200$ forces all four base-4 digits, whether any single multiplier $c > 300$ forces all three base-3 digits, or whether any base-4 triple $(x, c_1 x, c_2 x)$ with $c_2 > 12$ forces all four base-4 digits remains **Open**.
3. **Beyond $\Omega(\log N)$ joint lower bounds (Open).** Theorem 2's logarithmic rates come from irrationality measures and give no positive lower frequency and no discrepancy bound $D^+ < 1$.
4. **All-level anchored two-clock exclusion and phase location (Open).** Proving that anchored $(L_q, S_{q-1})$ has zero joint-unprotected translates (and that the true phase $\rho = \{4^{n_0} R\}$ is protected) for infinitely many levels $m$ remains **Open**.

---

## 9. Exact replay and provenance

**Finite certificate.** The [standalone verifier](../../scripts/phase54_w2_ex_log_opus.py) uses only the Python standard library with exact `int` and `Fraction` arithmetic. Its embedded AST audit rejects `ast.Assert`, `ast.Div`, `ast.Pow` (including every negative-exponent `**`), negative two-argument `pow`, `float` and `complex` literals, constructors, and attributes, and unsafe names and imports; its self-test verifies rejection of $13$ invalid snippets. All output is ASCII with LF line endings written via `sys.stdout.buffer`.

~~~sh
python -I -B scripts/phase54_w2_ex_log_opus.py
python -I -B -O scripts/phase54_w2_ex_log_opus.py
~~~

Replay environment: base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113` (with the verifier untracked), Windows 11 AMD64, CPython 3.13.13. Both modes exited `0` with empty stderr and byte-identical stdout: `6,191` bytes, `33` LF lines, zero CR bytes (~21–22 s per run).

- **Script SHA-256** (`scripts/phase54_w2_ex_log_opus.py`, `33,167` bytes): `ad0faf7227bf35251286850f574659c4b91ea4725281ea9ef69ce60a35412ace`
- **Stdout SHA-256** (both `-I -B` and `-I -B -O`): `6a0d467484464a35bc73f69a7e8a1d28c8d9366fb17c3d05eddd15bd637f726a`
- **Stderr SHA-256** (both modes, empty): `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**Provenance.** The infinite statements (Proposition 1, Lemma 1, Theorem 1(1)–(2), Theorem 2 using Marcovecchio 2009 / Zeilberger–Zudilin 2020 / Liouville as External inputs, Theorem 3, and Proposition 2) are paper arguments supported by the finite classifications and DP/Bonferroni certificates above. No Lean build, Hail run, or independent human peer review was performed in this lane.
