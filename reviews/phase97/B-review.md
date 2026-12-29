# Phase 97 Package B Adversarial Review

- **Target package:** `notes/phase97/Depth/` (`README.md`, `verify.py`, `expected.txt`)
- **Base commit:** `7ab11156bf0b00e0f1a7743b3127e3895521f4e7`
- **Reviewer:** Independent cross-family adversarial review (Gemini Neon, independent of Codex GPT-6.3 Astra)
- **Overall verdict:** **ACCEPT WITH MINOR NOTES**
- **Finding counts:** `0` Blocker, `0` Major, `2` Minor

> **Scope disclaimer:** Cross-model review is not independent human peer review. Finite verifier replays check finite arithmetic controls only and do not certify infinite limits, uncomputable minima, or asymptotic theorems.

## 1. Per-Component Verdicts

| Component | Locators | Verdict | Findings |
|---|---|---|---|
| Base pin & file hygiene | `7ab11156bf0b00e0f1a7743b3127e3895521f4e7`, `notes/phase97/Depth/` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |
| §1 · B1 endpoint (`GF-695`, linear cap $B(N)=\lceil cN\rceil$) | `notes/phase97/Depth/README.md:5-21` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |
| §2 · Two PR clocks under one linear cap ($2^N+B+2$ vs. $2^{N^9}+B+2$) | `notes/phase97/Depth/README.md:23-43` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |
| §2 · Joint reselection strengthening of `GF-696` | `notes/phase97/Depth/README.md:45-46` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |
| §3 · Countable hierarchy under polynomial cap $B(N)=(A+4)N^{32}$ | `notes/phase97/Depth/README.md:47-175` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |
| §4 · B2 ($B(N)=2N$ rate-1 continuum & `GF-695` $\omega(\sqrt{m})$ timed prefix complexity) | `notes/phase97/Depth/README.md:176-225` | **ACCEPT WITH MINOR NOTES** | 0 Blocker, 0 Major, 1 Minor (`M1`) |
| §5–§6 · Prior art, scope & Lean 4 finite interface for Package I | `notes/phase97/Depth/README.md:226-256` | **ACCEPT WITH MINOR NOTES** | 0 Blocker, 0 Major, 1 Minor (`M2`) |
| §7 · Isolated verifier replay, AST audit & corruption tests | `notes/phase97/Depth/README.md:257-268`, `notes/phase97/Depth/verify.py:1-225`, `notes/phase97/Depth/expected.txt:1-6` | **ACCEPT** | 0 Blocker, 0 Major, 0 Minor |

## 2. Adversarial Mathematical Audit

### 2.1. §1 · B1 Endpoint on the `GF-695` Point (`README.md:5-21`)
- **Lower bound and literal adequacy:** Adding the cap $B(N)=\lceil cN\rceil$ cannot decrease the minimum, so `GF-695` §3 preserves $\liminf C_x^t(N,\epsilon;B)/N \ge a(\epsilon)$ for every PR clock $t$ and all four scans. By natural order, the least instantaneous star winner $F_*$ has bit length $L_* = (a+o(1))N$, so $c>a$ gives $L_* \le B(N)$ eventually and $t(N) \ge B(N)+2 \ge L_*+2$ admits the Prefix-0 literal program of length $L_*+1$ in $\le L_*+2$ steps for all four scans.
- **Total computable slow search and onset separation:** On the transcendental point $x$ of `GF-695` §3, irrationality excludes integer boundaries $b^i x \in \mathbb{Z}$, ties $(b^k - b^i)x \in \mathbb{Z}$ ($0 \le i < k < N$), and rational-threshold equalities on sorted jumps $j/N - z_j$ and $z_j - (j-1)/N$. Exhaustive search over $2 \le b \le 2^{B(N)}-1$ with fallback `2` (and inactive handling when $B(N)<2$) therefore halts on every $N$ without knowing an onset, succeeds eventually on all four scans, and yields a total computable running-maximum clock $\ge B+2$. If actual search times fell below a fixed PR clock infinitely often, the `GF-695` lower bound at that PR clock would fail; hence the slow clock eventually exceeds every PR clock. Computable onset from `GF-695` §3 (plus a supplied copy-time onset) versus non-uniformity of an abstract eventual clock promise is accurately distinguished.

### 2.2. §2 · Two PR Clocks Under One Linear Cap & `GF-696` Strengthening (`README.md:23-46`)
- **Finite scan cylinders and persistence:** With $n_i=\lfloor\log_2 b^i\rfloor$ and $s=\lceil\log_2(M+1)\rceil+4$, $b^i < 2^{n_i+1}$ strictly gives $b^i(x-\widehat x_i) < 2^{1-s} = \rho$ even for a noncanonical binary sum with all-ones tail. Circular stability bounds $|\widehat D_M - D_M| \le 2\rho$ (including arcs enlarging to the full circle, where $\epsilon < 2\rho$ makes $\widehat D_M \ge 0 > \epsilon - 2\rho$ trivial). The sorted jump sum $\max_j(j/M-z_j)+\max_j(z_j-(j-1)/M)$ remains exact with ties and $z_1=0$. Including all $1 \le N \le M$ at length $M$ covers persistent extreme; finitely many small bases $b < b_0$ are split modulo $l$ ($2^l \ge b_0$) and paid once (not multiplied by $2^{dM}$).
- **Robust star shell:** At precision $P=M(\ell(2H)+1)+M^2+20$, scaled error is $< 2^{-M^2}=\delta$. Cut avoidance costs $\le 6MH\delta$ under fair digits; off the cut no wrap occurs, order statistics shift by $< \delta$, and `GF-664` bounds passage at $e_2$ by $CM^3(u/\lambda)^M$ ($u<\lambda$). Avoidance certifies a true star hit at $\epsilon$ once $\delta < e_1 - \epsilon$.
- **Bounded selection and $T(N)=2^{N^9}+B(N)+2$:** With $\le 2M+1$ kept tests per $M$ (one fixed star test, $\le M-1$ normality gap tests, one largest qualifying nested lower test, and $\le M$ height-enumerated rational star triples with $1<\lambda<2^c$ tested by exact integer powers), filtering at $2^{-4\lfloor\sqrt M\rfloor}$ makes the unconditional tail beyond $V=O((n+1)^2)$ satisfy $2^n \sum_{M>V} \Pr(\text{tests at } M) < 2^{-n-4}$. Thus the full conditional sum stays below $3/16 < 1$. For $t(N)=2^N+B(N)+2$, the decoder shell uses $P=O(N^2)$ bits, hence $M \le V(P)=O(N^4)$. Every event at such $M$ reads $O(M^2)=O(N^8)$ digits; enumerating all $2^{O(N^8)}$ fair prefixes with $2^{O(M)}=2^{O(N^4)}$ per-prefix work (and exact $O(N^8)$-bit common-denominator sums) fits inside $2^{O(N^8)} \ll 2^{N^9}$ eventually, even after $O((T+1)\log(T+2))$ compilation overhead. Normality cylinders for $2 \le b \le M$ and gaps $1/j$ exclude dyadic rationals (including all-ones tails), yielding an irrational absolutely normal computable point.
- **Joint reselection strengthening of `GF-696` (`README.md:45`):** For each fixed polynomial cap $M^j$ (or $cM^j$), required prefixes have length $P=O(M^{j+1})$, so `GF-696` (5) forces at most $H(P)=O_j((\log M)^3)=o(M)$ bits uniformly in the stride schedule. Conditioning on the schedule preserves exponential decay of both the polynomial-cap lower tests at $2^N$ and rational star upper tests. Filtering in the independent source bits yields an effective tail $<1/8$ alongside `GF-696`'s $<1/8$, leaving the `GF-696` forcing, decoder (whose outputs $2^{d_N}$ have exponential bit length and thus evade every polynomial-cap exclusion), and $1/16$ uncapped limit intact.

### 2.3. §3 · Countable Hierarchy Under Polynomial Cap $B(N)=(A+4)N^{32}$ (`README.md:47-175`)
- **§3.1 Window geometry and row density:** For $k\ge 2$, $<k^3(2k^8+1)$ values in $[k^{32},2k^{32}]$ are excluded, so admissible $D_k$ exists for all $k\ge 2$ and is found in $\mathrm{poly}(k)$ time. Reserved windows of length $W_k=k^4$ are strictly disjoint with gap $\ge \max(k,l)^8 - \max(k,l)^4 \to \infty$, and $b_k = 2^{D_k} v_k$ has exact bit length $D_k+Ak+1 \le (A+3)k^{32} < B(k)$. Exact minimization of $D(q\Vert p)$ via integer powers of $(q/p)^h((1-q)/(1-p))^{k-1-h}$ drives $p \to p_* \in (0,1-\epsilon)$ and $q \to p_*+\epsilon \in (\epsilon,1)$. Even when $v_k$ is divisible by a large power of $2$ (e.g., $u_k=0$, $f=2^{Akj}$), writing $f = 2^e f_{\mathrm{odd}}$ shows $w \mapsto f w \bmod 2^{W_k}$ hits every multiple of $2^e$ with exact multiplicity $2^e$, so grid spacing is $2^e / 2^{W_k} \le f 2^{-W_k} \le 2^{(Ak+1)k-W_k} < 1/k$ eventually; both word-set fair fractions are $p+O(1/k)$ and $1-p+O(1/k)$, and all continuations (including all-ones tails) satisfy $D_k^\star(x,b_k) \ge h/k - p > \epsilon$. Because the target intervals $[1/k,p-1/k)$ and $[p+1/k,1-1/k)$ are disjoint, the subset is uniquely recovered from the words, validating density bound (1) $\le 2^{(a+o(1))k}$ and prefix density $2^{O(1+P^{1/16})}$ (summing $O(k)$ over $k \le P^{1/32}$).
- **§3.2 Nonresonant conditional estimate and marked-row summation:** Short bases $\log_2 b < M^8$ read $\le M^9+s$ bits and pay only $2^{O(M^{9/16})}=2^{o(M)}$ prefix density, so §2 covers both short competing bases and normality tests. For long bases $M^8 \le \log_2 b \le B(M)$, every touched row satisfies $\Omega(M^{8/33}) \le k \le O_A(M^{33/32})$, so $W_k = O_A(M^{33/8}) = o(M^8)$; extended blocks $\widetilde B_i$ are disjoint, ordered, past all finitely fixed coordinates, and each meets at most one window. Under nonresonance (2), each meeting and pair $1 \le |h|,|h'| \le J$ admits at most $2M+1$ integer factors $v_k$, giving independent row mark probabilities $\le \mathrm{poly}_J(M)2^{-l_k}$. Conditional on factors $v_k$, replacing marked rows' windows by fair bits and conditioning on unmarked subsets $T_k$ makes each extended block independent of the prefix through $m=\min(n_i-s,Q_{kj})$. For both endpoint orderings ($n_i-s \le Q$ and $Q < n_i-s$), the discrete subcell event embeds in the continuous torus rectangle $E^+ \times I_W^+$, and the Fejér-convolved ramp majorant of fixed degree $J$ yields nonzero frequencies $|F|2^{-m}$ exceeding $M$ (both nonzero, by negation of (2) and $Q-m \ge 0$), $\ge 2^s$ ($h \neq 0, h'=0$, since $m \le n_i-s$), or $\ge f \ge 2^{Ak}$ ($h=0, h' \neq 0$, since $m \le Q$). Iterated conditional Chernoff gives $\le 2^{-a'M}$ under the modified law. Restoring marked rows costs $\le 2^{(a+\xi)S}$ ($S=\sum_{k\in\mathcal M} k$). In (3), both branches of $\min(1, 2^{-a'M+(a+\xi)S})$ hold rigorously for $0 < 2\xi < r \le a$ (since $a-r+3\xi > 0$ makes the $S < a'M/(a+\xi)$ exponent strictly increasing to its maximum at $S=a'M/(a+\xi)$), and $\sum_{\mathcal M} 2^{-\xi S} = \prod_{k\ge 2}(1+2^{-\xi k}) < \infty$.
- **§3.3–§3.4 Infinite-stage preservation, recursion, and decoder budgets:** Monotone poly-time $l_{ik}$ satisfies $Ak \ge l_{1k} \ge l_{2k} \ge \cdots \ge 0$ and $l_{ik}/k \to r_i$ (with exact zeros on a declared zero tail). For every $M>V$ and $i\ge 1$, $\lfloor 2x \rfloor - \lfloor x \rfloor \ge \lfloor x \rfloor$ ($x=\sqrt M/2^i$) yields $w_i(M)/w_{i-1}(M) \le 2^{-\lfloor\sqrt V/2^i\rfloor}$, and $m-\lfloor m/2^i\rfloor \ge \lfloor m/2^i\rfloor$ yields the same ratio for new events against weight $2^{\lfloor\sqrt M\rfloor}$ (whose start-of-stage expectation is $< 2^{-i-13}$). Choices through step $k$ of stage $i$ have start-of-stage probability $\ge 2^{-P(k)}$ for $P(k)=10(A+1)(k+1)^6$, so $V=4^i(P(k)+i+k+10)^2$ bounds the conditional omitted tail by $2^{-i-k-9} < 2^{-i-k-6}$. Total budget plus step errors across all stages is $< 5/192 < 1/4 < 1$. Finite-cylinder stabilization transfers the expectation bound to the next stage's product law $\mu_{i+1}$, preserving every frozen exclusion from earlier stages across all later stages and guaranteeing no earlier forced pattern or later-revealed target base leaks into faster clocks (instantaneously or persistently). Recomputing frozen cutoffs from their own stage starts keeps the stage recursion well-founded. School arithmetic on $2^{\mathrm{poly}(k)}$ rational probabilities via products of denominators stays within bit length and time $2^{\mathrm{poly}(k)}=E_1(\mathrm{poly}(k))$. Enlarged simulations $t_i(N)^N$ fit inside $E_i(\mathrm{poly}_i(k))$, while the stage-$i$ decoder runs stages $<i$ through step $N$ in time $\mathrm{poly}(N)$ ($i=1$) or $E_{i-1}(\mathrm{poly}_i(N))$ ($i\ge 2$), strictly below $E_i(N) < t_i(N)$ eventually (absorbing polynomial translation overheads in both directions).

### 2.4. §4 · B2 Relative Digit Information (`README.md:176-225`)
- **§4.1 Rate-1 continuum under $B(N)=2N$:** The least power of two $d \ge N$ satisfies $d+1 \le 2N$ for all $N \ge 1$. Infinitely many forced zeros rule out all-ones tails, so $\{2^{jd}x\} < 2^{-h}$ for all $0 \le j < N$, giving $D_N^\star(x, 2^d) \ge 1-2^{-h} > \epsilon$ at every $N \ge 1$ with one fixed poly-time program. The forced count $g(m)=\Theta_h(\sqrt m)$ is computable, $\nu$ is computable and atomless, $\nu$-a.s. absolute normality follows from $2^{g(P)}=2^{O_{b,h}(\sqrt M)}$, Kraft gives $\nu(\exists m, K(w_m) < m-g(m)-c) \le 2^{-c}$, gamma-coding $m$ plus free bits gives the matching upper bound, and counting bounds $C(w_m\mid m)$. Rate-1 prefix complexity, $\nu$-Martin-Löf randomness, and fair Martin-Löf randomness (failed everywhere on the support via unbounded fair-coin capital $2^{g(m)}$) are cleanly separated without conflation. (See Minor Finding `M1` below on the parenthetical digit-access checker remark at line 186.)
- **§4.2 Compression from cheap answers:** Dovetailing programs of length $\le \lfloor dM \rfloor$ on $N \le M$ yields uniformly c.e. open sets of fair mass $\le 2^{-\gamma M}$, giving unrestricted lower rate $\ge a(\epsilon)$ on every fair Martin-Löf random real. Under computable cap $L(M) \ge 1$ and $m=ML(M)+s+1$, enumerating distinct $m$-bit words in the cylinders gives $K(w_m) \le m-\gamma M + O(\log M)$ at the witnessing length $M$, matching $\Omega(\sqrt m)$ for linear caps and $\Omega(m^{1/(p+1)})$ for degree-$p$ polynomial caps.
- **§4.3 Reverse direction and `GF-695` $\omega(\sqrt m)$ timed prefix complexity:** With $N=\lfloor\sqrt{m/c}\rfloor$ ($cN^2 \le m < c(N+1)^2$) and $a(e_2) < c' < c$, circular error through time $N-1$ for $b < 2^{\lceil c'N \rceil}$ is $< 2^{-(c-c')N^2+N}=o(1)$. Extreme discrepancy stability certifies that the natural star winner at $e_2$ triggers $\widehat D_N > e_1$ and every accepted base fails true instantaneous extreme at $\epsilon$. Encoding $m$ via Elias gamma ($2\lfloor\log_2 m\rfloor+1$ bits) plus the $\le 2m$-bit string program yields a PR base clock on `GF-695` §3's fixed point $x$, giving $\liminf C_{\mathrm{str}}^u(x{\upharpoonright}m\mid m)/\sqrt m \ge a(\epsilon)/\sqrt c$. Since $I(\epsilon) \ge \epsilon\ln(1/(1-\epsilon))-\ln 2 \to \infty$ as $\epsilon \uparrow 1$ while $x$ and $u$ remain fixed, taking $c \in (a(\epsilon), a(\epsilon)+1)$ drives the lower bound to $+\infty$.

### 2.5. §5–§6 · Prior Art, Scope & Lean 4 Finite Specification (`README.md:226-256`)
- The prior-art table (§5) accurately distinguishes the present relational-minimum results from Daylight–Koolen–Vitányi, Bennett logical depth, computational depth (AFMV), Church place selection, and Levin–Schnorr.
- The finite specification (§6) is self-contained, directly formalizable in Lean 4 without a global halting table, and cleanly separates $\min(t,B) < L$ (empty feasible set by output speed $\ell(b) \le s$) from $t < L+2$ (which excludes a runtime-$(L+2)$ literal but not a faster non-literal program). (See Minor Finding `M2` below on line 252.)

## 3. Isolated Verifier Replay, AST Audit & Corruption Tests

Copied **only** `notes/phase97/Depth/verify.py` and `notes/phase97/Depth/expected.txt` to a fresh scratch directory outside the repository.

- **Exact replay (`python -I -B verify.py` and `python -I -B -O verify.py`):**
  - Exit status: `0` (both modes)
  - Stderr: `0` bytes (both modes)
  - Stdout: `331` bytes, `0` CR bytes (pure LF), exact byte-for-byte match with `expected.txt`
  - SHA-256: `e360a47605732afd84ea8a10f9c8818eaf1051581ebe9d702642d2847b5ae8b1` (both modes)
- **AST audit of `verify.py` (7,718 bytes, 0 CR bytes):**
  - Float constants: `0`
  - Complex constants: `0`
  - True division `/` or `/=` (`ast.Div`): `0`
  - `assert` statements (`ast.Assert`): `0`
  - `float` / `complex` name references: `0`
- **External corruption tests (4 deliberate mutations, run under both `-I -B` and `-I -B -O`):**
  1. Mutating star threshold `Q(7, 16)` to `Q(3, 4)` (`verify.py:66`): exit `1`, `0` stdout bytes, `ValueError: own winner` in both modes.
  2. Mutating admissible cell count `len(cells) == 192` to `193` (`verify.py:45`): exit `1`, `0` stdout bytes, `ValueError: cell count` in both modes.
  3. Mutating equal-cap cost `check_cost(grid[31, 13], 4)` to `5` (`verify.py:141`): exit `1`, `0` stdout bytes, `ValueError: cost` in both modes.
  4. Mutating window sample bound `Q(1, 4)` to `Q(1, 8)` (`verify.py:56`): exit `1`, `0` stdout bytes, `ValueError: actual hit` in both modes.

All 11 internal `reject(...)` controls in `verify.py` also execute and match `expected.txt`.

## 4. Findings Ledger

### Blockers (`0`)
None.

### Majors (`0`)
None.

### Minors (`2`)

1. **`M1` — Small-$d$ edge case in the illustrative digit-access checker remark (`notes/phase97/Depth/README.md:186`):**
   - **Observation:** Line 186 illustrates ruling out an all-ones tail after each forced window $\{jd+1,\dots,jd+h\}$ by reading "the next multiple of $d$ [which] starts another forced window when $j+1<d$, and a power of two larger than $d^2+h$ supplies one otherwise." When $d < h$ (which happens for small horizons $N < h$, e.g., $\epsilon=7/8 \Rightarrow h=4$ and $N=2 \Rightarrow d=2, j=0$), $(j+1)d+1 \le jd+h$, so the next multiple's window start lies *inside* the current window rather than strictly after position $jd+h$.
   - **Impact:** None on the main theorem or proof of §4.1 (all points in the support have infinitely many forced zeros, and the asymptotic/fixed-program claims are unaffected).
   - **Suggested cleanup:** Use the single forced zero at position $d'+1$ for the least power of two $d' > d^2+h$ uniformly for all $0 \le j < N$ (which simultaneously rules out the all-ones tail after every window at every $N \ge 1$ with 1 extra read), or restrict the $(j+1)d+1$ shortcut to $d \ge h$.

2. **`M2` — Implicit monotonicity premise in Package I specification item 2 (`notes/phase97/Depth/README.md:252`):**
   - **Observation:** Item 2 states "Absence of $H(t',B',k)$ gives $k < m(t,B)$" without explicitly repeating $t \le t'$ and $B \le B'$ from item 1.
   - **Impact:** Editorial only; clear from context immediately following item 1.
   - **Suggested cleanup:** State $t \le t'$ and $B \le B'$ explicitly in item 2 (or write $\neg H(t,B,k) \Rightarrow k < m(t,B)$ and combine with item 1) when formalizing in Package I.
