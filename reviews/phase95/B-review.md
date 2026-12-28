# Independent adversarial review: Phase 95 Package B (Order & Effective)

- **Audited base commit:** `761a4d58ac469d7d67e1a9e6769f039f551c4d99`
- **Packages audited:**
  - **B1–B2:** `notes/phase95/Order/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
  - **B3:** `notes/phase95/Order/Effective/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase95-dispatch.md` (§Common contract, §B1–B3), `reviews/phase95/B0-order-blind.md`, `notes/phase95/Index/README.md`, `notes/phase95/Hidden/README.md`, `notes/phase93/Effective/Selection.md`, `notes/phase94/Typicality/Selection.md`, `notes/phase93/Applications/README.md`, `notes/phase94/FirstFailure/README.md`
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of Codex-authored Phase 95 Package B (B1, B2, and B3). Every proof step, inequality, quantifier, boundary case, diagonal argument, complexity claim, Decision Table entry, and finite verifier was independently reconstructed and tested for falsification.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any infinite permutation, asymptotic rate, measure-theoretic limit, or digit/normality claim about any classical constant (including $\sqrt{2}$). Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for the mathematical arguments and **Finite certificate** for the verifier transcripts. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **B1** | `notes/phase95/Order/README.md` (§Tests, §B1, §Quantifiers): polynomial Weyl search, dovetailed certification, $O(\log N)$ / $O((\log N)^2)$ family bounds, sub-schedule defeat, constructive target-independent obstruction, rational case, primary-source comparison | **ACCEPT** | 0 | 0 | 0 |
| **B2** | `notes/phase95/Order/README.md` (§B2, §Scheduler interface, §Finite certificate) & `notes/phase95/Order/verify.py`: exact star supremum $U_N$, sharp $I(\epsilon)/d$ lower bound & all-$N$ attainment, multi-tolerance interleaving, general & oscillating caps, verifier replay | **ACCEPT** | 0 | 0 | 0 |
| **B3** | `notes/phase95/Order/Effective/README.md` & `notes/phase95/Order/Effective/verify.py`: syntactic enumerations, repair operator, continuous tests & onset selection, C1 joint tuples, GF-667 primitive-recursive diagonalization, unary poly-time defeat, finite-state transducers, Decision Table, verifier replay | **REVISE** | 0 | 1 | 2 |
| **Total** | Package B (`Order/` + `Order/Effective/`) | **REVISE (B3 only)** | **0** | **1** | **2** |

All eight files under `notes/phase95/Order/` and `notes/phase95/Order/Effective/` are pure LF (0 CR bytes). All internal file links and section anchors in both `README.md` files resolve cleanly.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (1)

1. **[B3 · Major] Insufficient input precision (`2N+5` bits instead of `2N(N-1)+5` bits) breaks the circular sample error bound in the unary / value-polynomial-time defeat proof** (`notes/phase95/Order/Effective/README.md` §7, line 260).
   - *Quoted text:* *"At stage $h\ge1$ take $N=16\,\mathrm{bitlength}(h)$ and search $2\le b\le4^N$ for approximate extreme discrepancy above $3/8$, using $2N+5$ bits of $x$. Circular sample error is at most $1/32$."*
   - *Falsification:* The samples are $\{b^i x\}$ for $0 \le i \le N - 1$ with $b \le 4^N = 2^{2N}$. Multiplying an approximation $\hat x$ satisfying $|\hat x - x| \le 2^{-p}$ by $b^i$ amplifies the error by up to $b^{N-1} \le 2^{2N(N-1)}$, not $2^{2N}$. With $p = 2N + 5$, the claimed $1/32$ circular error bound holds only for $i \in \{0, 1\}$ and fails for every $2 \le i \le N - 1$ whenever $b$ is near $4^N$. Explicitly, at $h = 1$, $N = 16$, $b = 4^{16} = 2^{32}$, the stated precision $2N + 5 = 37$ allows $|\hat x - x| < 2^{-37}$, which falsifies both soundness directions of the $3/8$ filter:
     - **False negative (misses a true $> 1/2$ failure):** take $x \in (0, 10^{-1000})$ irrational and $\hat x = \frac{1}{43 \cdot 2^{32}}$ ($|\hat x - x| < 2^{-37}$). Then true $D_{16}(x; 2^{32}) > 0.999 > 1/2$, while approximate $D_{16}(\hat x; 2^{32}) = \frac{31}{86} \approx 0.3605 < 3/8$.
     - **False positive (accepts a $< 1/4$ pass):** take $x$ irrational arbitrarily close to $\frac{1}{47 \cdot 2^{32}}$ and $\hat x = 0$ ($|\hat x - x| < 2^{-37}$). Then true $D_{16}(x; 2^{32}) \approx \frac{48049946625}{201863462912} \approx 0.2380 < 1/4$, while approximate $D_{16}(\hat x; 2^{32}) = 1 > 3/8$.
   - *Impact & exact repair:* This is a genuine mathematical error in the specified algorithm on line 260, so B3 requires revision before acceptance. However, the theorem statement itself (unary / value-polynomial-time defeat of polynomial-time names) and the Decision Table remain completely true: replacing `$2N+5$ bits of $x$` with `$2N(N-1)+5$ bits of $x$` (or `$2N^2+5$ bits of $x$`, matching §6 line 251's $(N-1)\lceil\log_2 B\rceil$ factor and `B0-order-blind.md` §6's $O(N_k^2)$ bits) restores $|b^i \hat x - b^i x| \le 2^{2N(N-1)} \cdot 2^{-(2N(N-1)+5)} = 1/32$ for all $0 \le i < N$. Because $N = 16\,\mathrm{bitlength}(h) = O(\log(2j))$, the required precision is $O(N^2) = O((\log(2j))^2)$, so approximating $x$ and sorting the $N$ rational samples still runs in time $\mathrm{poly}(\log(2j))$ per candidate and $\mathrm{poly}(j)$ overall.
   - *Resolution test:* Update line 260 to specify $2N(N-1)+5$ (or $2N^2+5$) bits of $x$, verify $b^{N-1} \cdot 2^{-p} \le 1/32$ for all $2 \le b \le 4^N$ and $0 \le i < N$, and verify that the bit-length/runtime sentence on line 262 remains $\mathrm{poly}(\log(2j))$ per candidate.

### Minor findings (2)

1. **[B3 · Minor] Implicit transcendence bridge ensuring $x \in \operatorname{int}(J_0)$ during §5 onset search** (`notes/phase95/Order/Effective/README.md` §4 lines 146–154, §5 lines 200–208).
   - *Observation:* §4 builds cutoff certificates $\chi$ on closed rational subintervals strictly interior to $J_0$ and notes *"Every transcendental interior point lies in some plateau."* §5 bisects the closed interval $J_0$ and asserts *"The plateau cover gives termination."*
   - *Assessment:* Completely sound as written because $J_0$ is chosen with **rational** endpoints (line 146), both of which are algebraic and hence excluded by $\Phi(x) \le 1$ via $\sum_i V_i$ (forcing $x \in \operatorname{int}(J_0)$). Adding one explicit clause (*"transcendence excludes the rational endpoints of $J_0$, so $x \in \operatorname{int}(J_0)$"*) during the B3 revision would make the deduction completely self-evident.

2. **[B3 · Minor] Negative controls in `Order/Effective/verify.py` are inline boolean checks rather than exception-raising rejection tests** (`notes/phase95/Order/Effective/verify.py` lines 57, 72–73, 154 vs. `notes/phase95/Order/verify.py` lines 13–21, 219–233).
   - *Observation:* All four claimed negative controls (`duplicate`, `constant-budget`, `repeated-shared-cost`, `hard-coded-transfer`) are genuinely checked in exact integer arithmetic, and transcript mismatch rejection is enforced in both `-I -B` and `-I -B -O` modes. Unlike `Order/verify.py`'s `reject(reason, action)` helper (which verifies that `audit()`/`plan()` actually throw `ValueError(reason)` on mutated inputs), `Order/Effective/verify.py` checks these four cases via direct boolean `require(...)` predicates.
   - *Assessment:* Non-blocking. Independent mutation testing (Section 6 below) confirmed that mutating `repair()`, `audit_budget()`, `transduce()`, or the tail ratio formula in `Order/Effective/verify.py` causes immediate nonzero failure.

## 3. Adversarial mathematical audit — B1 (`notes/phase95/Order/README.md`, lines 1–126)

1. **Conventions, indices, and rate function $I(r)$ (lines 1–35):**
   - Matches the dispatch contract: samples $y_i = \{b^i x\}$ ($0 \le i < N$) with terminating radix expansions, half-open intervals, strict failure ($D > \epsilon$), equality passes, $J_{\rm PE} \le J_{\rm E}, J_{\rm PS} \le J_{\rm S}$.
   - Natural-order equivalence: $b_j = j+1 \implies J = F - 1$; positive finite limit of $(\log J)/N$ is equivalent to the same limit for $(\log F)/N$ since $J, F \to \infty$ with $F = J + 1$.
   - Rate properties: $\partial_q^2 D(q\Vert p) = 1/(q(1-q)) \ge 4 \implies I(r) \ge 2r^2$; finite via $p = (1-r)/2$; joint convexity from $d^2(a\log(a/b)) = (da - (a/b)db)^2/a \ge 0$, implying convexity and hence continuity of $I$ on $(0,1)$. All verified.

2. **Polynomial Weyl existence and dovetailed certification (lines 37–46):**
   - For irrational $x$, $L \ge 2$, $0 < w < 1$, any nonzero $h \in \mathbb Z^{L-1}$ gives $P(b) = x\sum_{i=1}^{L-1} h_i b^i$ with irrational leading coefficient.
   - Van der Corput induction on degree: replacing $z_b = e(P(b))$ by $H^{-1}\sum_{r=0}^{H-1} z_{b+r}$ alters the length-$B$ mean by at most $H/B \le 2H/B$; Cauchy–Schwarz yields diagonal $1/H$ plus off-diagonal degree-$(k-1)$ polynomials with irrational leading coefficient $k(r-s)\alpha$ ($r \ne s$). Stone–Weierstrass and continuous ramp approximation give limiting hit density $w^{L-1} > 0$ for any open product box in $(0,1)^{L-1}$.
   - Dovetailed enclosure test: at round $t$, test unused $2 \le b \le t+2$ with width-$2^{-t}$ closed rational enclosure $[p_t, q_t]$ of $x$; set $a_i = \lfloor b^i p_t \rfloor$ and require $a_i < b^i p_t \le b^i q_t < a_i + w$ for $1 \le i < L$. Since $w < 1$, this certifies $b^i x \in (a_i, a_i + w) \subset (a_i, a_i+1)$ and hence $0 < \{b^i x\} < w$. Conversely, every genuine hit has positive finite margin $\delta > 0$ across its $L-1$ coordinates, so once $b^i 2^{-t} < \delta$, $a_i$ matches $\lfloor b^i x \rfloor$ and certification succeeds. Guaranteed termination without any oracle.

3. **All lengths, zeroth sample, injectivity/surjectivity, families, and rationals (lines 48–63):**
   - Stages $j \ge 2$ with $L = 2^j$, $w = 1/j$: hit at position $2j - 3$, least-unused filler at $2j - 2$. Every output is fresh; after $k$ filler steps, $\{2, \dots, k+1\}$ is covered by induction, proving surjectivity and computability of both the permutation and its inverse ($\pi(b) \le 2(b-1)$).
   - Zeroth sample: for $1 \le N \le L$, $y_1, \dots, y_{N-1} \in (0, 1/j)$ while $y_0 = \{x\}$ is unrestricted, giving at least $N-1$ hits in $[0, 1/j)$ and $D_N^\star(x; b) \ge E_N([0, 1/j)) \ge 1 - 1/N - 1/j$. For $N \ge 3$, $j = \lceil \log_2 N \rceil \ge 2$ satisfies $N \le 2^j$ and $1 - 1/N - 1/j \to 1 > \epsilon$, yielding $J_{\rm S} \le 2\lceil\log_2 N\rceil - 3 = O(\log N)$ and all four rates $0$ independently of $\epsilon$.
   - Finite list of $r$ irrationals: $r$ fresh searches + 1 filler per stage, cumulative count $(r+1)(j-1) = O(\log N)$. Uniformly computable sequence: members $1, \dots, j$ + 1 filler at stage $j$, cumulative count $\sum_{k=2}^j (k+1) = O(j^2) = O((\log N)^2)$ per fixed member; separate fresh bases avoid any joint rational-independence requirement.
   - Rational $x = a/q$ ($q \ge 1$): any base $b \ge 2$ divisible by $q$ (e.g. $b = 2$ for $q = 1$) sends $\{b^i x\} = 0$ for all $i \ge 1$; letting $v \downarrow 0$ on $[0, v)$ gives $D_N^\star \ge 1 - 1/N$. Its fixed position in any permutation bounds all four indices eventually. Input promise is explicitly noted (no decidability test for rationality).

4. **Sub-schedule defeat and quantifier non-interchangeability (lines 65–76):**
   - Recursive horizon $L_1 = 1$, $L_j > L_{j-1}$, $L_j \ge 2^j$ with $s(L_j) > (j+1)A_{j+1}$ (dovetailing strict lower enclosures if $s$ is real-valued). For $L_{j-1} < N \le L_j$ ($j \ge 3$), nondecreasing $s$ gives $s(N) \ge s(L_{j-1}) > j A_j$, while $N \le L_j$ gives the same $1 - 1/N - 1/j$ bound and $N > 2^{j-1}$ preserves $O(\log N)$ / $O((\log N)^2)$. Thus $J \le A_j < s(N)/j$, i.e. $J = o(s(N))$.
   - Quantifier obstruction: for a computable absolutely normal $x$ (GF-664) and any computable permutation, fixed rational $\epsilon$, $J(N, \epsilon) \to \infty$ (eventual passage of every finite prefix) and is finite and computable for $N > 1/(1-\epsilon)$ (via B2's decidable star test and surjectivity). Recursively choosing $N_k > N_{k-1}$ with $J(N_k) > k^2$ yields a computable nondecreasing divergent $s$ ($s(N) = 1$ for $N < N_1$, $k$ on $[N_k, N_{k+1})$) with $J(N_k)/s(N_k) > k$. Sound.

5. **Constructive target-independent obstruction (lines 78–97):**
   - For fixed computable injection $\mathcal L$, set $\eta = 2^{-r}$, $G = 8/\eta = 2^{r+3}$, $\ell = r+3$, so $B = b^\ell \ge 2^{r+3} = G$.
   - Splitting $\{b^i x\}_{i<N}$ by $i \bmod \ell$: each row starts at Lebesgue-uniform $\{b^a x\}$ and has length $m_a \ge \lfloor N/\ell \rfloor \ge N/(2\ell)$ for $N \ge 2\ell$. Weighted averaging + complementation + $1/G$-grid outward rounding ($\le 2/G = \eta/4$) + base-$B$ first-digit covering ($\le 2/B \le \eta/4$) converts $D_N > \eta$ into a $\mathrm{Bin}(m_a, p)$ excess $> m_a(p + \eta/2)$ on one of $\le G^2$ grid arcs, bounded by $\exp(-m_a \eta^2 / 2) \le \exp(-N\eta^2/(4\ell))$.
   - With $K = 8\ell/\eta^2 \ge 32\ell > 2\ell$, testing $2^{\lfloor N/K \rfloor}$ positions yields measure at most $\ell G^2 \cdot 2^{\lfloor N/K \rfloor} \exp(-2N/K) \le \ell G^2 \cdot 2^{-\lfloor N/K \rfloor}$ (verified: $2\lfloor N/K \rfloor \log 2 < 2N/K$). Summing over $N \ge K t_r$ groups $K$ values per quotient $q \ge t_r$, giving $2 K \ell G^2 2^{-t_r} < 2^{-r-2}$; total cover measure $< 1/4$, so $\operatorname{meas}(S) > 3/4$.
   - Closed covers have uniformly computable intersection measure with any closed rational interval $Q$ via explicit geometric tails and finite rational interval union arithmetic. Choosing $I_n \subset \operatorname{int}(I_{n-1})$ of length $\le 2^{-n}$ disjoint from the first $n$ enumerated closed covers and rational singletons with $\operatorname{meas}(I_n \cap S) > 0$ terminates (because deleting finitely many closed sets disjoint from $S$ plus null points preserves positive residual measure) and guarantees the nested limit $x$ is computable, irrational, and lies in $S$ even though $S$ is not closed. Monotonicity of $2^{\lfloor N/K \rfloor}$ gives persistent lower rate $\ge (\log 2)/K > 0$ at $\eta = 2^{-r}$, hence positive lower rates at every fixed $\epsilon$. Sound.

6. **Metric comparison and primary-source context (lines 99–126):**
   - Verified the summarized oriented near-pair constants: $b^i + c^k \ge 2c^s \implies H^{s-1} \le (b^i+c^k)/(2c)$, $|ub^i - vc^k| \le \frac{2K}{c-1}(ub^i + vc^k)$, $|\log(z/c)| \le 8K/(k(c-1))$, $|z - c| \le 32K/k$.
   - External literature comparisons (Church 1940, Schnorr 1971, Rute, Bienvenu–Hölzl–Kräling–Merkle, Becher–Slaman, Lutz–Mayordomo, Wall 1949, Maxfield 1953) are clearly separated as non-input **External input** context, explicitly distinguishing base-order choice from fixed-base digit subsequence selection, with no classical-constant normality overclaim.

## 4. Adversarial mathematical audit — B2 (`notes/phase95/Order/README.md`, lines 128–266)

1. **Necessary cost (lines 130–140):**
   - For any permutation (even noncomputable) and any of the four tests, $F \le b_J$ and $J \le \pi(F)$ whenever $F < \infty$ (eventually automatic under natural rate $I > 0$). Thus $b_j \le C j^d \implies \liminf N^{-1}\log J \ge I/d$ and $\pi(b) \le C' b^a \implies \limsup N^{-1}\log J \le a I$, including for persistent tests since $F$ and $J$ minimize over the identical set of failing bases.

2. **Exact star-discrepancy supremum $U_N$ and decidability of $f_N$ (lines 142–164):**
   - For irrational $x$, $0 < z_1 < \dots < z_N < 1$ are distinct and irrational; $D_N^\star = \max_{1 \le k \le N} \max(k/N - z_k, z_k - (k-1)/N)$, with every candidate irrational so strict comparison with rational $\epsilon$ terminates without inter-candidate tie-breaking.
   - Exact supremum $U_N = \max(1 - 1/N, z, 1 - z)$ for $z = \{x\}$:
     - *Upper bound (all $N \ge 1$):* since $z \in \{z_1, \dots, z_N\}$, $z_1 \le z \le z_N$. For $k < N$, $k/N - z_k < 1 - 1/N$; for $k = N$, $1 - z_N \le 1 - z$; for $k > 1$, $z_k - (k-1)/N < 1 - 1/N$; for $k = 1$, $z_1 \le z$. Moreover, every strict-inequality term is $< 1 - 1/N$ strictly, so even at rational equality $1 - 1/N = \epsilon \ge \max(z, 1-z)$ (where $z, 1-z$ are irrational, hence strictly $< \epsilon$), no base can strictly exceed $\epsilon$.
     - *Lower bound:* $N = 1$ gives $D_1^\star = \max(z, 1-z) = U_1$; for $N \ge 2$, the B1 open-box lemma places $\{b^i x\}_{1 \le i < N}$ arbitrarily close to $0$ (approaching $1 - 1/N$), inside $(0, z)$ (realizing $1 - z$), or inside $(z, 1)$ (realizing $z$).
   - Thus $f_N = \infty \iff U_N \le \epsilon$, which is decidable even at rational equality $1 - 1/N = \epsilon$ (exact rational test on $1 - 1/N \le \epsilon$, irrational refinement on $z \le \epsilon$ and $1 - z \le \epsilon$). When $U_N > \epsilon$, sequential search from $b = 2$ terminates at exact $f_N$. Replacing $\infty$ by dummy $t_N = 2$ keeps the stream total with only finitely many dummies (all $N > 1/(1-\epsilon)$ have finite $f_N$).

3. **Single-tolerance scheduler across all lengths $N$ (lines 166–189):**
   - $m_0 = 0$, $m_N = \max(m_{N-1} + 2, 2 R_d(t_N))$ produces strictly increasing even deadlines; odd slots are all fillers, giving $\ge \lceil j/2 \rceil$ fillers through slot $j$ and $\pi(b) \le 2(b-1)$.
   - Polynomial cap: fillers satisfy $b_j \le j + 1 \le 2 j^d$; fresh requests satisfy $t_N \le (m_N/2)^d < 2 m_N^d$. Sharpness of $C \ge 2$ follows immediately from $b_1 \ge 2$.
   - Unrolled recurrence: $m_N = \max(2N, \max_{1 \le i \le N}\{2 R_d(t_i) + 2(N-i)\}) \le 2N + 2\max_{i \le N} R_d(t_i)$ verified by induction. Absorbing the finite prefix gives $t_i \le A_\delta e^{(I+\delta)i}$ for all $i \ge 1$ without assuming monotonicity of $f_N$, yielding $\limsup N^{-1}\log m_N \le (I+\delta)/d$. Since $f_N$ appears by position $m_N$ (whether fresh or previously used), $J_{\rm S}(N, \epsilon) \le m_N$ for ALL large $N$, not merely a subsequence, realizing all four limits $I/d$ (including $d = 1$).

4. **Multi-tolerance interleaving and general/oscillating caps (lines 191–224):**
   - Disjoint progressions $P_k = \{2^k(2h - 1) : h \ge 1\}$ ($\Delta_k = 2^{k+1}$) partition the positive even integers by exact 2-adic valuation, preserving odd fillers, $b_j \le 2j^d$, and $\pi(b) \le 2(b-1)$. Slot $j$ even inspects only stream $k = v_2(j)$ up to the first deadline $\ge j$, requiring no cross-stream lookahead. Induction confirms $m_{k,N} \le N\Delta_k + 2\max_{i \le N} R_d(t_{k,i})$, realizing $I(\epsilon_k)/d$ simultaneously for all rational tolerances satisfying the hypothesis and squeezing all real tolerances by continuity when all rationals qualify.
   - General nondecreasing computable cap $g(j) \ge j + 1$: $r(t) = \min\{j : g(j) \ge t\} \le t - 1$ is computable; replacing $2 R_d(t)$ by $r(t)$ preserves $b_j \le g(j)$ (fillers $\le j+1 \le g(j)$, fresh requests $g(m) \ge g(r(t)) \ge t$) and still satisfies $m_N \ge 2N$ (hence $\ge \lceil j/2 \rceil$ fillers and $\pi(b) \le 2(b-1)$ even when $r(t_N)$ is odd in the single-stream version; $m_{k,N} \in P_k$ stays even in the multi-stream version). Both lower bounds ($I/u$ for $\liminf$, $I/l$ for $\limsup$ via $N = \lceil \log g(j)/(I-\delta)\rceil$) and both attainment bounds ($I/l$ via $g(j) \ge j^a$ for $a < l$, $I/u$ via $N = \lfloor \log g(j)/(I+\delta)\rfloor$, including the $u = \infty$ case where $\log(N\Delta_k + j)/N \to 0$) were independently verified.
   - Oscillating superpolynomial cap $g(j) \ge j + 1$: first slot in $P_k$ after $m_{k,N-1}$ with $g(j) \ge t_{k,N}$ always exists ($g(j) \ge j+1$) and gives $m_{k,N} \le N\Delta_k + j_a + \max_{i\le N}\lceil t_{k,i}^{1/a}\rceil$ for every $a > 0$, hence limit $0$.
   - Formalization interface (lines 230–239): all four items are cleanly stated, self-contained, and verified (including $c(j(N-1)-N) > aNj \iff (N-1)/N - 1/j > a/c$).

## 5. Adversarial mathematical audit — B3 (`notes/phase95/Order/Effective/README.md`)

1. **Syntactic enumerations and repair operator (§1, lines 1–41):**
   - Exact formula $F'(p) = \log((p+d)(1-p)/(p(1-p-d))) - d/(p(1-p))$, strict convexity along $q = p+d$, and converging tangent brackets $F(l) + (u-l)F'(l) \le I(d) \le F(l)$ verified.
   - Repair operator (malformed $\mapsto 0$; keep if $\ge 2$ and absent from repaired prefix, else emit least unused $\ge 2$) is total, injective, preserves every valid injective prefix by induction, and avoids any totality/injectivity/surjectivity decision.
   - Unary primitive-recursive syntax enumeration yields primitive-recursive repaired rows (finite sequence coding + bounded search $\le j+1$) and a total computable joint interpreter. Clocked bit machines with clock $c(1+n)^k$ capture all binary polynomial-time injections unchanged; prefix simulation to $j$ takes time $\mathrm{poly}(j)$ with pointer advances $\le j$. Sound.

2. **Continuous tests, list-independent budgets, and localization (§§2–4, lines 43–181):**
   - **Lower test $L_{e,N}$ (3):** Grid box/complement rounding moves volume by $\le 2D/g$; discarding $s = \lfloor \delta N \rfloor$ initial points preserves excess $> d$; $D$-dimensional Fejér majorant $U_G$ bounds 1D tail integral by $(1-2a)/(4Ma^2) < 1/(4Ma^2)$ and union over $D$ axes by $D/(4Ma^2) < \gamma/2$, giving $1_G \le U_G \le 2$ even on closed faces. For $b \ge b_0 > K+1$ with $K/(b_0-1) \le \kappa$, nonzero frequency rows satisfy $\xi = b^l(h_l + v)$ with $\|v\|_\infty \le \kappa$ and $b^l \ge b_0^s$, yielding (3): $\int L_{e,N}\,d\nu \le B r^N (z_0^{N-s} + A C^{N-s} b_0^{-\sigma s}) \le B(1+A)\alpha^N$ for $N \ge 2/\delta$ (using $z_0 < 1$, $N - s \ge (1-\delta)N$, $s \ge \delta N/2$).
   - **Shared small bases $Z_k$ (4):** Paid once per localized row across all $2 \le b < b_0$. Square expansion with $b^l - b^i \ge 2^{l-1}$ gives $\int |S_n|^2\,d\nu \le (1 + 2A/(1-\omega)^2)/n$, so $\int Z_k\,d\nu \le C_0/k^2$. For $k^2 \le N < (k+1)^2$, $Z_k < 1$ bounds empirical mass of $G$ at $k^2$ by $p + \gamma + d/4$, and square-to-square drift is at most $2(2k+1)/k^2 < d/4$, preventing excess $> d$ (hence preventing extreme failure, which needs $> d + \delta$).
   - **Upper test $U_{e,N}$ (5):** Retained set $m \ge M - (H - 2) > M/2$ for $H = \lfloor \lceil R^N \rceil / 2 \rfloor \ge 4K_+ + 2 \ge 6$ (noting $K_+ \ge 1$ automatically from $1/(4(K_++1)u^2) < \zeta < 1$ and $u < 1/2$). Boundedness $0 \le W_b \le 1$ gives Fourier coefficient absolute sum $\le (2K_+ + 1)^n = C_+^n$. Modal binomial bound gives effective $\mu \ge a^{-n}$ and $W_b < (2a)^{-n} \le \mu/2$ on passage. Oriented partner count $b \ge c \ge H$ via Bernoulli's inequality gives $j|z' - c| \le 4 c \xi = 8 K_+ c/(c-1) \le 16 K_+$, hence $\le 2Q m N^2$ ordered near pairs with $Q = (1+32K_+)K_+^2$. Along the first axis, (2) applies with unit direction $e_1 \in \mathcal H_K$ and $v = 0$ regardless of $K_+$. Charging $E = A C_+^{2n} H^{-\sigma(s-1)}$ on all $m^2$ pairs and $2\mu$ additionally on near pairs yields (5): $\int U_{e,N}\,d\nu \le 32 Q N^2 (a/R)^N + 4A 2^{-N}$ with monotone eventual thresholds in $N$.
   - **Localization & changing densities (§4):** Safe rational interval $J_0$ avoids $0$ and poles/zeros of $f', f''$; algebraic criterion $(S'/f')' \equiv 0 \iff S \in \mathbb Q + \mathbb Q f$ ensures all exceptional points are algebraic; piecewise integration by parts with $C^2$ periodized bump $p_L(L^8 f)$ ($L = 3^{d_j}$) yields harmonic bound $C_j L^{-2}$ (splitting at $|\phi'| < \sqrt T$) and large-$|t|$ bound $C_j L^{10}/|t|$, split at $|t| = L^{16}$ to achieve (6) with $\sigma = 1/16$, $A = 2(B_i+1)$, atomless computable probability $\lambda$, and closed support condition (7) forcing ternary zeros at places $8d_j + 1 \dots 9d_j$. Verified line by line.

3. **Computable selection, onset algorithm, and C1 joint extension (§5, lines 183–217):**
   - Budget split $q_i = 2^{-i-3}$ with $T_{\rm small}(L_i) \le q_i/2$ and $T_{\rm list}(L_{ie}) \le q_i 2^{-e-1}$ gives $\int P\,d\lambda \le 1/8$ for the unscaled nonnegative sum $P$; adding height-4 algebraic avoidance tents $V_i$ ($\int V_i\,d\lambda < 2^{-i-3}$) gives $\int \Phi\,d\lambda \le 5/8 < 1$ for $\Phi = 4P + \sum_i V_i$.
   - Bisection retaining $\int_{D'}\Phi\,d\lambda < \lambda(D')$ is semidecidable and guarantees $\lambda(D') > 0$, $\Phi(x) \le 1$ (transcendence, hence $x \in \operatorname{int}(J_0)$ — Minor 1), and $x \in \operatorname{supp}(\lambda)$ (automatic satisfaction of every closed condition (7) without extra distance rows).
   - Once $\chi_i(x) > 1/2$ is certified, $4 P(x) \le 1$ forces every unweighted test $Z_k, L_{e,N}, U_{e,N}$ in row $i$ below $1/2 < 1$, yielding computable onset $N_0 = \max(L_i^2, L_{ie})$ with $\lfloor r^N \rfloor < J_{\rm PE} \le J \le J_{\rm S} \le \lceil R^N \rceil$ and strict rate error $< \eta$ (since $J_{\rm PE} > r^N$ and $(\log 2)/N < \eta/4 < \eta/2$ by $L_{ie} > 4/\eta$).
   - C1 joint extension: minimal exclusions $T$ ($|T| \ge 2$) give non-affine $f_T = \sum_{k\in T} t^k$; Laurent uniqueness equates eligibility with $T \not\subseteq S$; excluded $S$ fail base-3 joint uniformity via sum projection $\pi_T$ modulo 1, hence fail (1) on all four indices (via $D_N \le 2^D D_N^\star$) on every permutation and every list containing base 3, with the sharp caveat for lists omitting 3. Sound.

4. **Diagonalization (§6, lines 219–256):**
   - **B1 zero-rate defeat:** Self-contained proof that the computable defeating permutation cannot be primitive recursive on the selected point, ruling out any uniformly total enumeration of all computable permutations. Sound.
   - **GF-667 primitive-recursive approximation impossibility:** Every constant in the uniform cap ($d = N-1$, $r = (1-\beta)/4$, $K = \lceil 8d/r^{d+1}\rceil$, $t_0 = r^d/4$, $t_{j+1} = t_j^2/4$, $T = t_{d-1}$, $L = \lceil 1/T\rceil$, $Q = d! K L^{d-1}$, $S = \sum_{j=0}^{d-1}(Q+1)^j$, $B = 1 + \max(Q, \lceil S/(2rT)\rceil)$) was independently verified, including the degenerate $N = 2$ ($d = 1$) base case ($B = 8193$, empty shift product). Both cases ($\|qx\| < r/S$ using $b = q+1$ vs. van der Corput + periodic tent smoothing) hold for every real $x$.
   - Circular stability $|D_N(y') - D_N(y)| \le 2\xi$ and the tie/zero-safe rational formula $\max_i(i/N - y_i) + \max_i(y_i - (i-1)/N)$ were independently checked (noting $\max_i(i/N - y_i) \ge 1 - y_N > 0 = f(0)$ and $\max_i(y_i - (i-1)/N) \ge y_1 \ge 0$). At $\beta = 1 - 1/(4N)$ and precision $p = (N-1)\lceil\log_2 B\rceil + \lceil\log_2(16N)\rceil$, sample error is $\le 1/(16N)$, discrepancy error $\le 1/(8N)$, so $\tilde D_N > 1 - 1/(2N)$ is guaranteed to succeed and certifies true $D_N > 1 - 1/N$. Two-slot emission gives a primitive-recursive permutation with primitive-recursive inverse ($\pi(b) \le 2(b-1)$) and both extreme rates zero. Completely airtight.

5. **Complexity accounting, unary defeat, finite-state transducers, and Decision Table (§7, lines 258–291):**
   - Finite test costs (writing cost $\sum l_j$, $(2K+1)^{DN}$ / $(2K_++1)^N$ Fourier rows, $O((n')^2)$ PGF evaluation of $W_b$, frequency bit length $O(N l_j + \log(N(K+K_+)))$, phase precision $p + i l_j$): all verified.
   - **Unary / value-polynomial-time defeat (lines 260–262):** `N = 16 * bitlength(h)`, $4^N \le (2h)^{32}$, $I(1/2) \le D(3/4\Vert 1/4) = (\log 3)/2 < \log 4$, $J_{\rm E}(16m, 1/4) \le 2^m \implies$ lower rate $\le (\log 2)/16 < 1/8 \le I(1/4)$, and unary/streaming/binary model distinctions are all valid — **except** for the **Major finding** on line 260 (`2N+5` bits instead of `2N(N-1)+5` bits). Openness of binary poly-time defeat is accurately stated.
   - Superpolynomial binary poly-time involution ($2^m \leftrightarrow 2^{2m^2}$ for odd $m \ge 3$, disjoint odd vs. even exponents) and diagonalized linear-magnitude non-poly-time permutation (swapping $(2e, 2e+1)$ to disagree with clocked machine $e$): verified.
   - Finite-state transducers: canonical LSB-first output of length $L = n + k$ ($0 \le k \le c$) satisfies $j/2 < 2^{n-1} \le b_j < 2^{n+c} \le 2^{c+1} j$; linear inverse on permutations forces (1) on every natural-law target; DP inverse over $c+1$ candidate input lengths runs in linear bit time; carry invariant $0 \le \text{carry} \le \max(q, a)$ and canonical MSB for $b_j = qj + a$ verified.
   - Decision Table (lines 274–288): every row matches its stated quantifiers and proof scope (once Major 1 on line 260 is repaired); finite-horizon minimization trap is accurately exposed; explicit no-benchmark-change disclaimer is present.

## 6. Independent verifier replay, AST audit, and corruption tests

Executed on Windows CPython `3.13.13` in isolated scratch directories outside the repository checkout.

### 6.1 `notes/phase95/Order/verify.py` (B1–B2)

- **File SHA-256:** `verify.py` (`9245` B, 0 CR) `804606271141a61341d9f528031b05e0612296a1e8431536d7348cb1bf846cdf`; `expected.txt` (`473` B, 0 CR) `94a861a004b4bae7438758301748cce670f234e6d30125d102edef2af42eba81`.
- **AST audit:** 0 `Assert` nodes, 0 `float`/`complex` constants or names, 0 `TrueDiv` (`/`) operators; stdlib-only imports (`itertools.product`, `math.isqrt`, `pathlib.Path`, `sys`).
- **Isolated replay:**
  - `python -I -B verify.py` (alone): exit `0`, empty stderr, `473` B stdout, SHA-256 `94a861a004b4bae7438758301748cce670f234e6d30125d102edef2af42eba81` (exact match).
  - `python -I -B -O verify.py` (alone): exit `0`, empty stderr, `473` B stdout, identical SHA-256.
  - `python -I -B verify.py --check expected.txt` & `python -I -B -O verify.py --check expected.txt`: both exit `0`, empty stderr, identical `473` B stdout.
- **Deliberate transcript corruptions:** flipping the last byte to `!` or flipping a middle bit caused exit `1`, empty stdout, and `transcript mismatch` on stderr in both `-I -B` and `-I -B -O` modes.
- **Independent cross-checks & code-mutation tests:**
  - Independent 256-bit integer `isqrt` recomputation of $\sqrt{2}$ first star failures for $N = 1 \dots 8$ at $1/2, 1/3, 2/3, 1/4$ matched `verify.py` identically (`[2, 3, 5, 10, 10, 10, 217, 27]`, `[2, 2, 2, 3, 4, 4, 4, 4]`, `[None, None, None, 4517, 449, 2098, 2098, 2979]`, `[2, 2, 2, 2, 2, 2, 2, 4]`).
  - Mutating copies of `verify.py` in scratch directories (`root` off-by-one, omitting `t in used` reuse check, tightening polynomial cap to `j**d`) triggered immediate `ValueError` rejections (`unnecessary delay`, `duplicate output`, `polynomial cap`).

### 6.2 `notes/phase95/Order/Effective/verify.py` (B3)

- **File SHA-256:** `verify.py` (`6630` B, 0 CR) `aada96d9bdd889162685bd6698224e8802e91a42be0673e685ed46cc4837da32`; `expected.txt` (`411` B, 0 CR) `1b32319b9d11455982859153d186c34ddeb59b24b04dd3a9b3fec138f8342452`.
- **AST audit:** 0 `Assert` nodes, 0 `float`/`complex` constants or names, 0 `TrueDiv` (`/`) operators; stdlib-only imports (`itertools.product`, `pathlib.Path`, `sys`).
- **Isolated replay:**
  - `python -I -B verify.py` (alone): exit `0`, empty stderr, `411` B stdout, SHA-256 `1b32319b9d11455982859153d186c34ddeb59b24b04dd3a9b3fec138f8342452` (exact match).
  - `python -I -B -O verify.py` (alone): exit `0`, empty stderr, `411` B stdout, identical SHA-256.
  - `python -I -B verify.py --check expected.txt` & `python -I -B -O verify.py --check expected.txt`: both exit `0`, empty stderr, identical `411` B stdout.
- **Deliberate transcript corruptions:** flipping the last byte to `!` or flipping a middle bit caused exit `1`, empty stdout, and `transcript mismatch` on stderr in both `-I -B` and `-I -B -O` modes.
- **Code-mutation tests:** mutating copies of `verify.py` in scratch directories (removing duplicate check in `repair`, replacing shared budget by `rows*shared`, dropping bit-0 swap in `transduce`, corrupting tail ratio denominator) triggered immediate `ValueError` rejections (`invalid result`, `shared budget`, `arithmetic control`, `geometric tail`).
