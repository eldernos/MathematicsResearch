# Independent Cross-Family Adversarial Review: Phase 96 Package C1 (`notes/phase96/BinarySearch/`)

- **Audited base commit:** `110b6d5d68c4319c7e561af54bbfbeca410cd126` (`Give binary-time permutations for fast base lists and isolate the search obstruction`)
- **Audited files:** `notes/phase96/BinarySearch/README.md` (`184` lines, `26,947` B, `0` CR bytes), `notes/phase96/BinarySearch/verify.py` (`285` lines, `9,421` B, `0` CR bytes), `notes/phase96/BinarySearch/expected.txt` (`6` lines, `371` B, `0` CR bytes), `notes/phase96/BinarySearch/.gitattributes` (`14` B)
- **Cross-checked prerequisites:** `AGENTS.md`, `docs/phase96-dispatch.md` (§Common contract & §C1), `notes/phase95/Order/README.md` (`GF-685`), `notes/phase95/Order/Effective/README.md` (`GF-686`), `reviews/phase95/B0-order-blind.md`
- **Review type:** Fresh independent cross-family adversarial mathematical and code review (authoring family: Codex; reviewing family: Gemini Neon). Every theorem, complexity accounting step, quantifier order, conditional search reduction, precision bound, and finite check was reconstructed from first principles and attacked for falsification before acceptance.
- **Overall verdict:** **`ACCEPT WITH MINOR NOTES`**
- **Finding counts:** **0 Blocker / 0 Major / 3 Minor**

> **Standing Disclaimers.** Finite computations and replay scripts certify only their explicitly evaluated finite inputs; they do not prove asymptotic discrepancy rates, infinite permutations, or complexity separations. Evidence labels remain **`Paper proof`** for §§1–4 and §§6–7, **`Conditional`** for the $\mathrm{P}=\mathrm{NP}$ and search-hypothesis theorems of §5 (and lead summary), **`Open`** for the unconditional binary polynomial-time defeat and resistant-point questions, and **`Finite certificate`** for §8 (`verify.py`). No Lean 4 formalization is claimed in Package C1, no benchmark status or classical-constant normality conclusion changes, and cross-model automated review is not independent human peer review.

---

## 1. Component Verdicts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Model & Order-to-Description Transfer (§§1–2)** | Machine contract, efficient simulation convention on $U(p, N)$, leading-one stripping, fixed polynomial clock, rational-tolerance witnessing | **ACCEPT** | 0 | 0 | 0 |
| **Local Converse & Ladder Bijection (§3)** | Equivalence with strict rate slack, parity split $s = 4z + d$, involution swaps (with inverse), two-sided Hilbert-hotel ladder $L(u, k)$ (membership only), $z = 1^m 0 w\, 0^k 1 p$ padding and least-horizon selector | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Binary Poly-Time Permutation for Fast Lists & `H` Interface (§4)** | Slot schedule $s_u = 2u\cdot 2^{\lceil\sqrt N\rceil}$, activation rule $2t_u > s_u$, `H` rank/selection interface ($R_A, Q_A$), bijectivity, inverse $\le 2(b-1)$, deadlines, full bit-time accounting, $h \ge 2$ and log-description equivalence | **ACCEPT** | 0 | 0 | 0 |
| **Separation Lemma, $\mathrm{P}=\mathrm{NP}$ Barrier, TFNP Hardness & Sharp Cap (§5)** | Diophantine separation $\|qx\| > 2^{-8\ell(q)^2 - 4}$, uniform $8B^2 + B + 6$ exact star budget, tie/swap-invariant grid-cell test, natural-law case split + unary NP self-reduction, TFNP hardness implication, sharp $b_j \le 2j^d$ scheduler | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Precision Control, Unary & Every-Length Variant (§6)** | $p = 2N(N-1)+5$ for $b \le 4^N$, $N=16, b=2^{32}$ half-turn control (37 vs. 485 bits), circular stability of extreme discrepancy, $N = L\ell(h) + (h \bmod L)$ upper-rate bound $(\ln 2)/L$ | **ACCEPT** | 0 | 0 | 0 |
| **Restricted Resistance & Remaining Gap (§7)** | Bounded-displacement $|b_j - (j+1)| \le K$ and bounded-bit-slack $\ell(j) \le \ell(b_j) \le \ell(j) + c$ classes, injection vs. permutation distinction, honest barrier boundaries | **ACCEPT** | 0 | 0 | 0 |
| **Finite Certificate & Verifier (`verify.py`, §8)** | Zero-float/zero-assert AST purity, isolated `-I -B` and `-I -B -O` replays matching `expected.txt`, mutation resistance (9/10 external mutations rejected; 1 unexercised `4j` window bound noted as Minor) | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Total** | Phase 96 Package C1 (`notes/phase96/BinarySearch/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

---

## 2. Adversarial Mathematical & Complexity Audit

### 2.1 Machine Contract, Rational Witnessing, and Order-to-Description Transfer (`README.md:9-43`)

- **Rational-tolerance witnessing (`README.md:18`):** Because $J(N, \epsilon)$ is nondecreasing in $\epsilon$ and $I(\epsilon)$ is continuous on $(0, 1)$, if $\liminf \ln J(N, \epsilon)/N < I(\epsilon)$ then picking rational $q < \epsilon$ close to $\epsilon$ gives $\liminf \ln J(N, q)/N \le \liminf \ln J(N, \epsilon)/N < I(q)$, and symmetrically if $\limsup \ln J(N, \epsilon)/N > I(\epsilon)$ then picking rational $q > \epsilon$ close to $\epsilon$ gives $\limsup \ln J(N, q)/N \ge \limsup \ln J(N, \epsilon)/N > I(q)$. Both early and late deviations are witnessed at a rational tolerance.
- **Simulation overhead (`README.md:35-43`):** The note properly isolates the polynomial simulation assumption $U(h_M w, N) = M(w, N)$ in time $\mathrm{poly}_M(1 + |w| + \ell(N) + T_M(w, N))$, noting that plain optimality plus a literal branch alone does not prevent exponential simulation slowdowns. Stripping the leading `1` from canonical binary $j \ge 1$ yields a payload $w$ of length $\ell(j) - 1$ (empty at $j = 1$, preserving leading zeros at $j = 2^k$). At $j \le 2^{rN}$, $|h_M w| \le \lfloor rN \rfloor + |h_M|$ under one fixed polynomial clock in $N$, independent of whether the test is instantaneous or persistent and without identifying a witnessing length $M \ge N$.

### 2.2 Local Converse, Disjoint-Range Swaps, and Two-Sided Ladder Bijection (`README.md:45-80`)

- **Direction 1 $\Rightarrow$ 2 (`README.md:47-50`):** Taking all nonempty canonical binary words $z$ with map $z \mapsto b_z - 1 \ge 1$ and full image $\mathbb{Z}_{\ge 1}$ gives $\ell(J) \le r'N + 1 \le rN$ for $r' < r < a(\epsilon)$ and large $N$, preserving binary polynomial-time inversion when present.
- **Direction 2 $\Rightarrow$ 1 (`README.md:50-63`):** Let $D_c = \{z \in D : f(z) \equiv c \pmod 2\}$ for $c \in \{0, 1\}$, $d = 1 - c$, donor slots $S_c = \{4z + d : z \in D_c\}$, and target set $T_c = f(D_c) = \{t \in f(D) : t \equiv c \pmod 2\}$.
  - **Disjointness and injectivity:** Donors satisfy $s \equiv d \pmod 4$ (parity $d$), targets satisfy $t \equiv c = 1 - d \pmod 2$ (residues $\{c, c+2\} \pmod 4$), and ladder points $L(u, k) = 4\cdot 2^{k-1}(2u-1) + 2 + d$ ($u, k \ge 1$) satisfy $L(u, k) \equiv 2 + d \pmod 4$. Across $\mathbb{Z}/4\mathbb{Z}$, the three classes partition residues cleanly: $\{0\}, \{1, 3\}, \{2\}$ for $d = 0$, and $\{1\}, \{0, 2\}, \{3\}$ for $d = 1$. Since $q = 2^{k-1}(2u-1)$ bijects $\mathbb{Z}_{\ge 1}^2$ onto $\mathbb{Z}_{\ge 1}$, $L$ is injective onto $\{m \ge 1 : m \equiv 2 + d \pmod 4,\ \lfloor m/4 \rfloor \ge 1\}$, leaving $m = 2 + d$ fixed.
  - **Involution (with efficient inverse):** Disjoint transpositions $s \leftrightarrow t$ on $S_c \leftrightarrow T_c$ define a binary poly-time involution (both forward and inverse call $f^{-1}$ only on recognized targets $T_c$ in time $\mathrm{poly}(\ell(t))$).
  - **Two-sided ladder bijection (membership alone):** For each active pair $(s, t)$, the two-sided chain $\cdots \to L(s, 2) \to L(s, 1) \to s \to t \to L(t, 1) \to L(t, 2) \to \cdots$ has pairwise disjoint vertices within and across active pairs (since $S_c \cap T_c = \varnothing$, $s(z)$ and $f(z)$ are injective, and $L$ is injective). Every vertex has unique predecessor and unique successor, and all remaining points are fixed, establishing a bijection $\mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$. Forward evaluation at $i$:
    - $i \in S_c$: evaluate $f(\lfloor i/4 \rfloor)$ in $\mathrm{poly}(\ell(i))$;
    - $i \in T_c$: return $L(i, 1) = 8i - 2 + d$ in $O(\ell(i))$ using only target membership;
    - $i = L(a, k)$ ($q = \lfloor i/4 \rfloor \ge 1$, $k = 1 + v_2(q)$, $a = ((q \gg (k-1)) + 1)/2 < i$): decide $a \in S_c$ or $a \in T_c$ in $\mathrm{poly}(\ell(a)) \le \mathrm{poly}(\ell(i))$; shift $q$ right by 1 (or emit $a$ if $k = 1$) for $a \in S_c$, or shift $q$ left by 1 for $a \in T_c$ in $O(\ell(i))$. No branch calls $f^{-1}$.
  - **Rate bound and pigeonhole:** For $z \in D_c$, $s = 4z + d \le 4(2^{|z|}-1) + 1 < 2^{|z|+2}$. Infinitely many hits split across $c \in \{0, 1\}$, so at least one of the two fixed permutations hits infinitely often by $2^{rN + 2}$.
- **Application to $U$ and least-horizon selector (`README.md:65-78`):** Words $z = 1^m 0 w\, 0^k 1 p$ ($m = |w| = \ell(N)$, $k = \lceil\sqrt N\rceil$) are uniquely parsed, start with `1`, preserve empty and leading-zero $p$, and satisfy $|z| = |p| + 2m + k + 2 > \sqrt N$, so every valid word passes $N \le |z|^2$ while padded-time attacks are rejected before simulation (see Minor `C1-m3a` on the bit-length pretest). If a poly-time selector $S(t)$ recovers the unique deterministic valid pair at the least horizon $N^* \le N$ producing $t$, then accepting $z \iff S(f(z)) = z$ gives a poly-time decidable injective subfamily with poly-time image membership (`valid(S(t)) and f(S(t)) == t`) placing every horizon-$N$ hit using $N^* \le N$, hence at trial $< 2^{rN + o(N)}$. Timeout-and-verify works identically for a promised poly-time inverse with known polynomial bound.

### 2.3 Binary Poly-Time Permutation for Fast Lists and `H` Interface (`README.md:82-108`)

- **Slot schedule and activation (`README.md:84-88`):** Concatenating all requests of a $\mathrm{poly}(N)$-time generator in increasing $(N, \text{list order})$ as $(u, t_u)$ ($u \ge 1$, $t_u = b - 1 \ge 1$) with $s_u = 2u\cdot 2^{\lceil\sqrt N\rceil}$ yields strictly increasing even slots satisfying $s_u \ge 4u$. Activating $(s_u, t_u)$ iff $2t_u > s_u$ and $t_u$ has not been requested earlier is equivalent to $2t_u > s_u$ and $t_u \notin T_{\text{prev}}$ because any earlier inactive request $u_0 < u$ already satisfies $2t_u \le s_{u_0} < s_u$.
- **Finite interface for `H` (`README.md:90-98`):** Audited every hypothesis and conclusion:
  - Given distinct positive pairs with injective projections $S \leftrightarrow T$, even slots, $s < 2t$, and $u$-th smallest slot $\ge 4u$:
    - $R_S(2k) = 2k - \#(S \cap [1, 2k]) \ge k$ (at most $k$ even integers in $[1, 2k]$, in fact even $R_S(2k-1) \ge k$);
    - $R_T(2k-1) \ge k$ because every $t \in T \cap [1, 2k-1]$ pairs with a distinct slot $s < 2t \le 4k - 2 < 4k$, and at most $k - 1$ slots lie below $4k$ since the $k$-th smallest slot is $\ge 4k$.
  - Since $R_A(0) = 0$ increases by $+1$ exactly at free points and $0$ at elements of $A$, $Q_A(k) = \min\{v \ge 1 : R_A(v) \ge k\}$ is well-defined within $[1, 2k]$, lands on a free point with $R_A(Q_A(k)) = k$, and satisfies $Q_A(R_A(v)) = v$ for every free $v$. Thus $j \mapsto Q_T(R_S(j))$ and $t \mapsto Q_S(R_T(t))$ are mutual bijections between $\mathbb{Z}_{\ge 1} \setminus S$ and $\mathbb{Z}_{\ge 1} \setminus T$, so combining with $S \leftrightarrow T$ and adding $1$ produces a bijection $\mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$.
  - **Bounds:** Every target $t$ appears by $2t$ ($s < 2t$ if active; $Q_S(R_T(t)) \le 2R_T(t) \le 2t$ if free), giving inverse position $\le 2(b-1)$. Every off-active output has $b_j = Q_T(R_S(j)) + 1 \le (2R_S(j) - 1) + 1 \le 2j$. Every request $(s_u, t_u)$ appears by $s_u$ (at $s_{u_0} \le s_u$ if activated at first occurrence $u_0$, or by $2t_u \le s_{u_0} \le s_u$ if never activated, including the boundary $2t_u = s_u$).
- **Bit-time accounting (`README.md:100-108`):** Audited for hidden exponential scans or unit-cost arithmetic:
  - **Forward at $j$:** Generating all active pairs with $s_u \le 4j$ determines $j \in S$, $R_S(j)$, and $T \cap [1, 2j]$ completely (since every active $t \le 2j$ has $s < 2t \le 4j$, and all earlier duplicates have smaller slots). Binary search on $[1, 2j]$ computes $Q_T(R_S(j)) \le 2j - 1$. (Note: $4j$ cannot be shrunk to $2j$; see Minor `C1-m1`.)
  - **Inverse at $b = t + 1$:** Generating $s_u \le 2t$ determines $t \in T$, $R_T(t)$, and $S \cap [1, 2t]$ completely (every active $t' \le t$ has $s' < 2t' \le 2t$), sufficing for binary search on $[1, 2t]$.
  - **Horizon stopping bound:** Any request at horizon $N$ has $s_u \ge 2 \cdot 2^{\lceil\sqrt N\rceil} = 2^{\lceil\sqrt N\rceil + 1}$. Hence $s_u \le V < 2^{\ell(V)}$ implies $\lceil\sqrt N\rceil + 1 \le \ell(V) - 1$, so $N \le (\ell(V) - 2)^2 < \ell(V)^2$ for all $V \ge 1$, regardless of empty lists. Running the $\mathrm{poly}(N)$-time generator for $1 \le N \le \ell(V)^2$ takes $\mathrm{poly}(\ell(V))$ bit time and emits $\mathrm{poly}(\ell(V))$ total requests of $\mathrm{poly}(\ell(V))$ total bits; deduplication, slot shifts, comparisons, counting, and $O(\ell(V))$ binary-search iterations all run in $\mathrm{poly}(\ell(V))$ bit time (with $V = 4j$ or $V = 2t$). No prefix enumeration over $1, \dots, j$ occurs.
  - **Rates and variants:** Through horizon $N$, $u \le N^{O(1)}$, giving $\ln J / N \le (\lceil\sqrt N\rceil \ln 2 + O(\ln(2N)))/N = O(N^{-1/2}) \to 0$. Replacing $\sqrt N$ by $N^{1/h}$ ($h \ge 2$) gives recovery bound $\ell(V)^h$ and rate $O(N^{-(h-1)/h})$. The $C\log_2(2N)$ program-list equivalence is valid since $\sum_{m=0}^{\lfloor\log_2((2N)^C)\rfloor} 2^m < 2(2N)^C = \mathrm{poly}(N)$ (see Minor `C1-m3b`).

### 2.4 High-Priority Attack: Separation Lemma, $\mathrm{P}=\mathrm{NP}$ Conditional Barrier, TFNP Hardness, and Sharp Cap (`README.md:110-155`)

- **Separation Lemma (`README.md:112-118`):** Suppose $\|qx\| \le 2^{-8\ell(q)^2 - 4}$ for integer $q \ge 2$, and set $M = 8\ell(q) \ge 16$. For $1 \le i < M$, $q^{i-1}\|qx\| < 2^{\ell(q)(8\ell(q)-2)} \cdot 2^{-8\ell(q)^2 - 4} = 2^{-2\ell(q) - 4} < 1/16$. Thus $\{q^i x\} \notin [1/8, 7/8)$ for all $1 \le i < M$, giving $D_M(x; q) \ge 3/4 - 1/M \ge 11/16 > 1/2$, so natural $J_{\mathrm{E}}(M, 1/2) < q < 2^{\ell(q)}$ and $(\ln J_{\mathrm{E}})/M < (\ln 2)/8 < 1/2 \le 2(1/2)^2 \le I(1/2)$. Infinitely many such $q$ contradict the natural instantaneous extreme lower rate at $1/2$.
- **Uniform exact star comparison budget (`README.md:120-125`):** For irrational $x$, let $q_0 \ge 2$ be the onset of the Separation Lemma and $m_0 = \min_{1 \le q < q_0} \|qx\| > 0$ (covering $q = 1$; see Minor `C1-m3c`). Since $b \ge 2$ implies $\ell(b) \ge 2$, $B = \ell(N) + \ell(v) + N\ell(b) > 2N$ uniformly in $v \ge 1, b \ge 2$. Choosing $N_0 = N_0(x)$ so $2^{-8(2N_0)^2 - 4} < m_0$ guarantees $\|qx\| > 2^{-8B^2 - 4}$ for ALL $1 \le q \le Nvb^{N-1} < 2^B$, ALL $N \ge N_0$, uniformly in $v, b$. At precision $p = 8B^2 + B + 6$, every $q \in \{b^i, Nvb^i\}$ ($0 \le i < N$) satisfies $|q\hat x - qx| < 2^B \cdot 2^{-8B^2 - B - 6} = 2^{-8B^2 - 6} < \frac{1}{4}\|qx\|$. Hence:
  1. $\lfloor b^i\hat x \rfloor = \lfloor b^i x \rfloor$ and $\lfloor Nvb^i\hat x \rfloor = \lfloor Nvb^i x \rfloor$, so every sample retains its exact open grid cell $c_i = \lfloor Nv\{b^i x\} \rfloor = \lfloor Nv\{b^i\hat x\} \rfloor$;
  2. Neither $\{b^i x\}$ nor $\{b^i\hat x\}$ lies on the grid $\frac{1}{Nv}\mathbb{Z}$;
  3. **Swap/tie invariance verified:** Even if two approximate samples swap order or tie inside the same cell $c$, the sorted cell sequence $c_1 \le \cdots \le c_N$ is identical to that of the true sorted samples $y_1 < \cdots < y_N$. Because every star threshold $\frac{k}{N} - \frac{u}{v} = \frac{kv - Nu}{Nv}$ and $\frac{k-1}{N} + \frac{u}{v} = \frac{(k-1)v + Nu}{Nv}$ is a grid point, $\frac{k}{N} - y_k > \frac{u}{v} \iff c_k < kv - Nu \iff \frac{k}{N} - \hat y_k > \frac{u}{v}$ and $y_k - \frac{k-1}{N} > \frac{u}{v} \iff c_k \ge (k-1)v + Nu \iff \hat y_k - \frac{k-1}{N} > \frac{u}{v}$ identically! (Also verified by exact rational script in scratch.)
- **$\mathrm{P}=\mathrm{NP}$ conditional barrier (`README.md:5, 127-134`):**
  - **Crucial structural check (why `GF-667` is NOT used):** In `GF-667` (`notes/phase95/Order/Effective/README.md` §6), the iterated squaring $t_{j+1} = t_j^2/4$ produces a uniform base bound $B$ that is doubly exponential in $N$ (exponentially many bits in $N$), which would NOT give a $\mathrm{poly}(N)$-bit NP witness! Package C1 avoids this pitfall completely by splitting on the **full natural law**:
    - If a polynomial-time approximable irrational $x$ fails the full natural law, natural order $b_j = j + 1$ is already an efficiently invertible binary poly-time permutation violating the full typical law.
    - If $x$ satisfies the full natural law, then for every fixed integer $k \ge 2$, the natural star rate $I(1 - 1/k)$ is finite, so $F_{\mathrm{S}}(N, 1 - 1/k) \le 2^{N^2}$ eventually (witness bit-length $\le N^2 + 1 = \mathrm{poly}(N)$!).
  - **NP membership and bit complexity:** On input $(1^N, k, \pi)$ with $N$ in **unary** (critical so $|s| \le N^2 + 1$ and verifier runtime are polynomial in input length), $2 \le k \le N$, and $|\pi| \le N^2 + 1$, guessing the remaining $N^2 + 1 - |\pi|$ bits yields $b \in [2, 2^{N^2}]$ with $\ell(b) \le N^2 + 1$, $B = O(N^3)$, precision $p = 8B^2 + B + 6 = O(N^6)$, powers $b^i$ of $O(N^3)$ bits, and exact rational star evaluation + sorting in $\mathrm{poly}(N)$ bit time. Hence the prefix completion language is in $\mathrm{NP}$.
  - **Self-reduction and zero advice:** Under $\mathrm{P}=\mathrm{NP}$, one fixed deterministic poly-time decider $A$ (dependent only on $x$, no nonuniform advice) scans $k = N, \dots, 2$ ($N - 1$ calls) for the largest feasible $k^*$, then extends $\pi$ bit by bit ($N^2 + 1$ calls), strips leading zeros, and outputs `[b]` (or `[]` if none). Total time is $\mathrm{poly}(N)$. Since $k^*(N) \to \infty$ under the natural law, for every fixed $\epsilon < 1$ we have $D_N^\star(x; b_N) > \epsilon$ eventually, and §4 converts this generator into one stateless binary poly-time permutation (with binary poly-time inverse) achieving limit rate $0$ for all four tests at every fixed tolerance. Every step is airtight.
- **Necessary hardness condition / TFNP implication (`README.md:5, 135-138`):** If a poly-time $x$ obeys the full law on every efficiently invertible binary poly-time permutation, it obeys the full natural law (so $x$ is irrational). Fixing $k = 2$ and a single constant onset $N_1 \ge \max(2, N_0)$ beyond which $F_{\mathrm{S}}(N, 1/2) \le 2^{N^2}$ and exactness holds, the relation $R(w, y)$ (requiring $b \in [2, 2^{N^2}]$ passing the $k = 2$ star predicate on $w = 1^N$ for $N \ge N_1$, and a fixed trivial string otherwise) is polynomially balanced, poly-time decidable, and total ($\mathrm{TFNP}$). Any poly-time list (a fortiori any deterministic poly-time solver) succeeding on infinitely many unary lengths $N \ge N_1$ would yield via §4 an efficiently invertible binary poly-time permutation with lower rate $0 < I(1/2)$ at $1/2$, contradiction. Hence $\mathrm{TFNP} \not\subseteq \mathrm{FP}$ (even i.o. on unary inputs) and $\mathrm{P} \ne \mathrm{NP}$.
- **Sharp magnitude under least-winner search (`README.md:140-155`):** Using $s_0 = 0$ and $s_N = 2\max\{s_{N-1}/2 + 1, N 2^{\lceil\sqrt N\rceil}, R(g_N)\}$ ($R(b) = \lceil b^{1/d}\rceil$, $g_N$ the generator's output matching $f_N$ eventually; see Minor `C1-m2`): $s_N$ is strictly increasing, even, $\ge 4N$, and satisfies $s_N \le V \implies N < \ell(V)^2$. Exact integer $d$-th roots cost $\mathrm{poly}(N)$ bit time by bisection, $\ell(s_N) = \mathrm{poly}(N)$, active slots obey $b_j = g_N \le (j/2)^d \le 2j^d$ (at $d = 1$ no slot activates since $2(g_N - 1) < 2g_N \le s_N$, reducing cleanly to natural order), ordinary slots obey $b_j \le 2j \le 2j^d$, and unrolling gives $s_N \le 2N + 2N 2^{\lceil\sqrt N\rceil} + 2\max_{i \le N} R(g_i)$ with upper rate $\le I(\epsilon)/d$ matching the lower bound from $F \le 2J^d$.

### 2.5 Precision Repair, Unary Construction, Every-Length Variant, and Restricted Resistance (`README.md:157-178`)

- **Precision & negative control (`README.md:159-165`):** For $b \le 4^N = 2^{2N}$ and $0 \le i < N$, $b^i \cdot 2^{-p} \le 2^{2N(N-1)-p} = 1/32$ at $p = 2N(N-1)+5$. At $N = 16, b = 2^{32}$, $p = 485$ gives sharp bound $1/32$ while old $2N + 5 = 37$ permits $\delta = 2^{-481}$, producing a half turn $b^{15}\delta = 1/2$ at $i = 15$. Complementation expresses $D_N$ as $\sup_{A \text{ arc}} E_N(A)$, so moving points by $\le 1/32$ shifts $D_N$ by $\le 1/16$ (valid even when an enlarged arc wraps the whole circle), and $\max_k(k/N - y_k) + \max_k(y_k - (k-1)/N)$ handles ties exactly by taking last/first ranks.
- **Every-length unary variant (`README.md:171-172`):** For fixed integer $L \ge 16$ and $N = L\ell(h) + (h \bmod L)$, whenever $2^{m-1} \ge L$ the $2^{m-1}$ stages $h \in [2^{m-1}, 2^m - 1]$ hit every residue $r \in \{0, \dots, L-1\}$, serving every $N = Lm + r$ by trial $2h < 2^{m+1}$ with upper rate $\le (\ln 2)/L \le (\ln 2)/16 < 1/8 \le I(1/4)$. Search ceiling $4^N < 4^L (2h)^{2L}$ is polynomial in value $j$ for each fixed $L$, and imposes a polynomial magnitude cap forcing a positive lower rate $\ge I(1/4)/(2L)$ under the natural law at $1/4$.
- **Restricted resistance (`README.md:174-178`):** Under $|b_j - (j+1)| \le K$, $F - 1 - K \le J \le F - 1 + K$ whenever $F < \infty$ (and both $\infty$ if $F = \infty$). Under $\ell(j) \le \ell(b_j) \le \ell(j) + c$, $j/2 < 2^{\ell(j)-1} \le b_j < 2^{\ell(j)+c} \le 2^{c+1}j$ holds strictly for all $j \ge 1$, giving $F/2^{c+1} < J < 2F$ for permutations and $J > F/2^{c+1}$ for injections.

---

## 3. Code Audit, Isolated Replays, and Mutation Controls (`notes/phase96/BinarySearch/verify.py`)

### 3.1 Static Purity & Line-Ending Audit
- `README.md`: `26,947` B, `0` CR bytes, SHA-256 `b714663bd9042975a4826e8257eaf282ff465ba81f2116e71ee232d2ae004963`
- `verify.py`: `9,421` B, `0` CR bytes, SHA-256 `e716aa000cff6ab4e2783dade30690287686a54474634886ef74459488faa9c5`
- `expected.txt`: `371` B, `0` CR bytes, SHA-256 `dc89c696394a09924fdf25a25ecf06ca03b3dab1dcb38e9b52eae264fe1173ba`
- Python `ast` audit of `verify.py`: `0` `float`/`complex` literals, `0` `float()`/`complex()` calls, `0` true-division (`/`) operators, `0` `assert` statements; imports stdlib only (`sys`, `fractions.Fraction`, `math.isqrt`). Checked `1 + isqrt(n - 1) == ceil(sqrt(n))` exact for all $n \ge 1$; verified forward `perm(i, c, backwards=False)` never calls the target inverse; verified `active-edges = 4096 - floor(4096/5) = 3277`, `tickets = 80`, `size = 2560`, `horizons = (16+17+31)*7 = 448`.

### 3.2 Isolated Scratch Replays (Python `3.13.13`)
Copied `verify.py` alone into two fresh isolated scratch directories outside the repository:

| Mode | Command | Exit | `stdout` bytes | `stderr` | SHA-256 | Matches `expected.txt` |
| --- | --- | ---: | ---: | --- | --- | --- |
| Standard | `python -I -B verify.py` | `0` | `371` | empty (`0` B) | `dc89c696394a09924fdf25a25ecf06ca03b3dab1dcb38e9b52eae264fe1173ba` | Yes (byte-identical) |
| Optimized | `python -I -B -O verify.py` | `0` | `371` | empty (`0` B) | `dc89c696394a09924fdf25a25ecf06ca03b3dab1dcb38e9b52eae264fe1173ba` | Yes (byte-identical) |

### 3.3 Deliberate External Mutation Controls (Both `-I -B` and `-I -B -O`)
Ten targeted mutations were applied to isolated copies of `verify.py` and executed under both `python -I -B` and `python -I -B -O`:

| # | Mutation | `-I -B` exit | `-I -B -O` exit | Rejection / Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | `2 * target > slot` $\to$ `>=` | `1` | `1` | `ValueError: complement ordering` |
| 2 | `local(4 * j, source)` $\to$ `local(2 * j, source)` | `0` | `0` | **Passed on `tickets` fixture** (see Minor `C1-m1`; fails on dense fixture `dense(1) = (3,5,7,9,11,13)` at `j = 7`) |
| 3 | `local(2 * t, source)` $\to$ `local(t, source)` | `1` | `1` | `ValueError: inverse` |
| 4 | `limit.bit_length() ** 2 + 1` $\to$ `limit.bit_length() + 1` | `1` | `1` | `ValueError: large output` |
| 5 | Ladder residue `+ 2 + d` $\to$ `+ d` | `1` | `1` | `ValueError: inverse` |
| 6 | Precision `p = 2*n*(n-1) + 5` $\to$ `+ 4` | `1` | `1` | `ValueError: sample error` |
| 7 | Strict equality `not equal > 3/8` $\to$ `>=` | `1` | `1` | `ValueError: strict` |
| 8 | Separation exponent `8 * bit_length**2` $\to$ `2 * bit_length**2` | `1` | `1` | `ValueError: propagation` |
| 9 | Unary deadline `1 << (m + 1)` $\to$ `1 << m` | `1` | `1` | `ValueError: unary deadline` |
| 10 | Header `"101"` $\to$ `"111"` | `1` | `1` | `ValueError: header` |

Independent scratch scripts also verified: (a) §5 exact grid-cell star invariance under within-cell ties and swaps; (b) §4 stress tests with empty horizons, exact boundary $2t = s$, duplicate active/inactive targets, and large targets (`50001`); and (c) §5 sharp magnitude cap $s_N$ and unrolled upper bound across $d \in \{1, 2, 3\}$.

---

## 4. Findings Ledger

**Counts:** **0 Blocker / 0 Major / 3 Minor**

### Blocker Findings (0)
None.

### Major Findings (0)
None.

### Minor Findings (3)

1. **`C1-m1` (Minor — `notes/phase96/BinarySearch/verify.py:21-25, 62`) — `4j` local window cutoff is unexercised by the `tickets` fixture:**
   - *Detail:* In `order(j, source)` (`verify.py:62`), the §4 cutoff `local(4 * j, source)` is mathematically necessary: on `dense(1) = (3, 5, 7, 9, 11, 13)` (empty for $n > 1$), at $j = 7$ the true output is `order(7, dense) = 11`, whereas shortening `4 * j` to `2 * j` omits the active pair $(s_4, t_4) = (16, 9)$ and outputs `10`, colliding with `order(16, dense) = 10`. Because `tickets(n)` (`verify.py:21-25`) is sparse enough that every free $j \in [1, 2560]$ has $Q_T(R_S(j)) \le j$, mutating `local(4 * j, source)` to `local(2 * j, source)` passes `verify.py` with exit `0` and identical `expected.txt` output.
   - *Impact:* Zero impact on mathematical correctness or the actual code in `verify.py` (which uses `4 * j` faithfully); minor gap in mutation coverage only.
   - *Resolution test:* If `verify.py` is later revised, add a small dense-target control (e.g. `dense(1) = (3, 5, 7, 9, 11, 13)`) checking `order(7, dense) == 11` and verifying that replacing `4 * j` with `2 * j` exits nonzero in both `python -I -B` and `python -I -B -O`.

2. **`C1-m2` (Minor — `notes/phase96/BinarySearch/README.md:141-152`) — Symbol compression $f_N$ vs. total generator output in the sharp-magnitude recurrence:**
   - *Detail:* Line 141 assumes a polynomial-time generator outputting the least numerical instantaneous star failure $f_N$ *eventually*, "with any valid base returned otherwise" (line 142 specifies fallback `2`). Lines 145 and 150–152 then write $R(f_N)$ and $R(f_i)$ directly in the slot recurrence and unrolled bound, although $f_i$ can be $+\infty$ at small $i$ (e.g. $i = 1$ when $\epsilon \ge \max(\{x\}, 1 - \{x\})$). Reading $f_i$ in lines 145–152 as the generator's total output $g_i \ge 2$ (equal to $f_i$ eventually, with finite prefix absorbed into $C_\delta$) makes the proof completely rigorous.
   - *Impact:* Purely notational; no mathematical gap.
   - *Resolution test:* Distinguish the generator's total output (e.g. $g_N$) from $f_N$ in lines 145–152 and note that $g_i = f_i$ eventually so $g_i \le C_\delta\exp((I(\epsilon)+\delta)i)$ for all $i \ge 1$.

3. **`C1-m3` (Minor — `notes/phase96/BinarySearch/README.md:69-70, 105, 120`) — Three brief implicit implementation/edge details:**
   - *Detail:* (a) At §3 line 69 ("After parsing $w$ reject if $N > |z|^2$ before any long loop"), checking $N > |z|^2$ in $\mathrm{poly}(|z|)$ time without forming an $O(|z|)$-bit integer relies on first rejecting whenever $m = |w| > 2\ell(|z|) + 1$ (which already implies $N \ge 2^{m-1} > |z|^2$). (b) At §4 line 105, the converse logarithmic-description reduction relies implicitly on §2's efficient-simulation convention on $U$. (c) At §5 line 120 ("For irrational $x$ the finitely many smaller $q$ have a positive minimum distance"), the Separation Lemma proof uses $b = q \ge 2$, so $q = 1$ (needed for $b^0 = 1$) belongs to that finite small-$q$ prefix.
   - *Impact:* None on mathematical validity; all three facts hold as stated.
   - *Resolution test:* Confirm by inspection if revised that §3 mentions the bit-length pretest $m > 2\ell(|z|) + 1$, §4 line 105 references §2's simulation convention, and §5 line 120 notes $q \ge 1$ includes $q = 1$ in the finite prefix.
