# Missing-digit sets, exact carry transducers, moment-Farkas certificates and carry-controlled partial transfer

Phase 46, Wave I, Campaigns I and II, independent `W1-A-Alternative-Sonnet` (`claude-sonnet-5-5`, high). Replay: [phase46_a_alternative_sonnet.py](../../scripts/phase46_a_alternative_sonnet.py).

**Cross-provider AI review is not independent human peer review.** This note is a mathematical write-up by a language model. Nothing here is `Kernel-verified`; no Lean file was written or built; no benchmark status (`BC-01`…`BC-50`, `BF-01`…`BF-27`) changes; no registry entry is created. The scripts' finite computations are *finite measurements or exhaustive finite verifications of combinatorial identities*. They support the asymptotic statements and never replace their proofs.

## 0. Verdict

**No classical digit-occurrence question is resolved.** For $\pi$ (`BC-08`), $e$ (`BC-16`), $\ln 2$ (`BC-09`), $\sqrt2$ (`BC-01`) and every other roster constant, the questions "does the digit $d$ occur infinitely often in base $b$?", "do `00` and `11` both occur infinitely often in binary?" and "is the lower frequency positive?" stay `Open`. What this note adds is a set of independent *tools*, each with a sharp scope, and a set of *barriers* that show exactly where each tool stops.

| # | Result | Content | Label |
|---|---|---|---|
| 2.1 | Entropy / dimension of $K_F$ | exact growth rates; $\dim_H=\log\rho/\log b$ | `Paper proof` (+ `External input`: Parry, Furstenberg) + `Finite certificate` |
| 2.2 | **Barrier B1** | a typical point of any missing-digit or golden-mean Cantor set is transcendental, has finite irrationality exponent $\le 2/s$, has *maximal* complexity and equidistributes over its sub-alphabet; it still has no digit $d$ | `Paper proof` |
| 2.3–2.4 | **Carry transducer** | exact finite automaton for $y=mx+r$; $x$ and $mx+r$ cannot both lose a digit/word unless $x$ is eventually periodic, in an explicit census | `Paper proof` + exact `Finite certificate` |
| 2.5 | **Barrier B2** | $K_d-K_d$ contains an interval; additive structure cannot exclude $d$ | `Paper proof` + `Finite certificate` |
| 3.2 | **Binary imbalance criterion** | $n_{11}-n_{00}=(\#1-\#0)+O(1)$ exactly; sign changes of the digit imbalance force `00` or `11` infinitely often | `Paper proof`; consequences for named constants are `Conditional` |
| 3.3 | **Moment–Farkas certificate** | exact minimal order $k^*(b,d)$ of uniform digit-power moments that forces $\liminf C_d(N)/N>0$, with rational dual polynomials, sharp | `Paper proof` + exact `Finite certificate`; application to named constants `Conditional` |
| 3.5 | Power-radix transfer | exact aligned/overlapping offset decomposition and lifting of missing digits | `Paper proof` + `Finite certificate` |
| 4.2–4.5 | **Carry-controlled partial transfer** | exact $\Delta$-stability, absorber lemma, sparse-perturbation theorem, sharp kill thresholds $1/b$ and $1/6$ | `Paper proof` + `Finite certificate` |
| 4.6–4.8 | **Counterexamples** | positive-density $R$, sparse $R$ with carry cascades (non-normal $A$), normal $A$ and normal $R$ with $A+R\equiv y$ arbitrary | `Paper proof` + `Finite certificate` |
| 5 | Classical constants | finite digit measurements only | `Finite certificate` (measurement) |

Evidence labels follow `docs/research-objectives.md`: `Paper proof`, `Conditional` (a hypothesis not known for the object it is applied to), `Finite certificate`, `External input`, `Open`.

## 1. Setting

Fix a radix $b\ge2$, $x\in(0,1)$ with expansion $x=\sum_{n\ge1}d_nb^{-n}$ (not ending in $(b-1)^\infty$). For a finite set $F$ of forbidden words, $\Sigma_F\subset\{0,\dots,b-1\}^{\mathbb N}$ is the set of sequences containing no word of $F$ and $K_F=\{\sum d_nb^{-n}:d\in\Sigma_F\}$. Write $x\in K_F^{\rm tail}$ if some tail $d_{n_0+1}d_{n_0+2}\cdots$ lies in $\Sigma_F$ ("the tail avoids $F$"). The missing-digit set is $K_d=K_{\{(d)\}}$; the binary golden-mean sets are $K_{11}$ and $K_{00}$. Let $s_F=\dim_HK_F$.

**Proposition 1.1 (tail avoidance is orbit hitting).** $x\in K_F^{\rm tail}$ iff the orbit $\{b^nx\}$ eventually stays in $K_F$; for $F=\{w\}$ this says the orbit eventually avoids the cylinder $I_w$.

**Barrier 1.2 (finite data are irrelevant).** For every $N$ and every prefix $u$ of length $N$ there is $y\in K_F^{\rm tail}$ whose expansion begins with $u$ (if $\Sigma_F\ne\emptyset$ it contains a periodic sequence, so $y$ can even be rational). Hence no finite computation, however long, bears on tail avoidance. `Paper proof` (trivial; recorded because every digit-statistics table in §5 is a *measurement*, not evidence for or against exclusion).

## 2. Part I. Missing-digit Cantor sets and forbidden-word subshifts

### 2.1 Entropy and dimension

Let $A_F$ be the transfer matrix on admissible $(L-1)$-words ($L$ the longest word of $F$) and $\rho=\rho(A_F)$ its spectral radius.

**Theorem 2.1.** The number of admissible words of length $n$ is $\le C\rho^n$, and $\dim_HK_F=\log\rho/\log b$ when $A_F$ is irreducible. `Paper proof` for "$\le$" (cover $K_F$ by the $\le C\rho^n$ cylinders of length $n$); equality is the classical Parry–Furstenberg–Falconer theorem (`External input`, not re-proved).

`Finite certificate` (script S1, exact integers): binary words avoiding `11` or `00` number exactly $F_{n+2}$ for $n\le30$; with $\phi=(1+\sqrt5)/2$,

$$0.6942<\log_2\phi\le0.6943,\qquad 0.6309<\log_3 2\le0.6310,\qquad 0.7924<\log_4 3\le0.7925,\qquad 0.9542<\log_{10}9\le0.9543,$$

proved by the integer tests $\phi^{10000}>2^{6942}$ (via $\phi^n=(L_n+F_n\sqrt5)/2$) and $b^p\le(b-1)^{10^4}<b^{p+1}$. Transfer-matrix enclosures (Collatz–Wielandt on exact integer powers $A^{96}$): base 2 avoiding `010`: $[0.8062,0.8151]$; `000` or `111`: $[0.8718,0.8812]$; base 3 avoiding `11`: $[0.9125,0.9156]$, avoiding `01`: $[0.8729,0.8776]$; base 10 avoiding `47`: $[0.9947,0.9958]$; binary avoiding both `00` and `11`: entropy $0$ (only $0101\cdots$).

### 2.2 Barrier B1: no "soft" invariant excludes a missing digit

**Theorem 2.2 (B1).** Let $K$ be (i) $K_d$ with $b\ge3$, or (ii) the golden-mean set $K_{11}$ or $K_{00}$, with $s=\dim_HK$ ($s=\log_b(b-1)$, resp. $\log_2\phi$). Let $\nu$ be the Bernoulli measure uniform on the allowed digits, resp. the Parry measure. For $\nu$-almost every $x$:

1. $x$ is irrational and **transcendental**;
2. its irrationality exponent satisfies $\mu(x)\le 2/s$ (so $\mu(x)\le 3.170$ for $K_1\subset[0,1]$, base 3; $\le2.882$ for $K_{11}$);
3. every admissible word occurs with its $\nu$-frequency; in particular the factor complexity is **maximal**, $p_x(n)=N_n\asymp\rho^n$, and the allowed digits are equidistributed within the sub-alphabet;
4. $x$ has no digit $d$ (resp. no word `11`), at any position.

*Proof.* (1) $\nu$ is non-atomic and algebraic numbers are countable. (3) The ergodic theorem for the Bernoulli/Parry (mixing Markov) measure. (4) By definition. (2) For a cylinder $I_w$ of level $n$, $\nu(I_w)\le C\rho^{-n}$ (Bernoulli: $(b-1)^{-n}$; Parry: $u_{w_1}v_{w_n}\rho^{-(n-1)}$ with positive eigenvectors). A ball of radius $r\in(b^{-n-1},b^{-n}]$ meets at most $3$ cylinders of level $n$ (checked in S2), so $\nu(B(y,r))\le3C(br)^s$. For $\tau>2/s$ and $q\in[2^k,2^{k+1})$ there are $\le4^{k+1}$ pairs $(p,q)$, so $\sum\nu(B(p/q,q^{-\tau}))\ll\sum_k2^{k(2-\tau s)}<\infty$; Borel–Cantelli gives $\mu(x)\le\tau$ a.e. $\square$

`Finite certificate` (S2): the ball-covering count $\le\lfloor\ell b^n\rfloor+2$, and $F_{n+2}\le2\phi^n$ for $n<60$. The dimension enclosures above give the numbers $2/s$.

**Corollary 2.2′ (what cannot exclude a missing digit).** None of: irrationality; transcendence; finite irrationality exponent (explicitly $\le2/s$); superlinear (indeed exponential, maximal) subword complexity; uniform digit distribution *within* the allowed alphabet; can by itself exclude "the tail misses a digit/word". The same holds on the low-complexity side: base-$b$ expansions over $\{0,\dots,b-1\}\setminus\{d\}$ coded by a Sturmian word have $p(n)=n+1$ and are transcendental (Adamczewski–Bugeaud 2007, `External input`), so a missing digit is also compatible with minimal complexity. `Paper proof` + `External input`.

**What unconditional digit-count results do exist.** For an algebraic irrational $\alpha$ of degree $D$, the number of binary `1` digits among the first $N$ is $>cN^{1/D}$ (Bailey–Borwein–Crandall–Pomerance 2004) and $p_\alpha(n)/n\to\infty$ (Adamczewski–Bugeaud 2007). Both are `External input`; neither excludes a missing digit $d\ne0$ in a base $\ge3$, so for $\sqrt2$ the missing-digit question (Mahler's problem) stays `Open`. The Cantor measure $\nu$ of a $b$-adic missing-digit set is not Rajchman ($\hat\nu(b^k)=\hat\nu(1)$ for all $k\ge0$, because the factors $\varphi(b^{k-j})$ with $j\le k$ equal $\varphi(0)=1$), so exponential-sum decay of $\{b^nx\}$ cannot be turned into exclusion either; I found no usable Fourier or Mahler-measure criterion and say so.

### 2.3 The carry transducer

Fix $b$, an integer $m\ge1$ and a rational $r\in[0,1)$. Write $r=0.g_1g_2\cdots$ in base $b$ (eventually periodic), $\rho_j=\{b^jr\}$, $u_j=\{b^jx\}$, and the **carry**
$$c_j=\lfloor mu_j+\rho_j\rfloor\in\{0,\dots,m\}.$$

**Lemma 2.3 (recurrence).** With $y=mx+r$ and digits $e_j$ of $\{y\}$:
$$m\,d_j+g_j+c_j=b\,c_{j-1}+e_j,\qquad 0\le e_j<b.$$
*Proof.* $mu_{j-1}+\rho_{j-1}=(md_j+g_j+mu_j+\rho_j)/b$, and $\lfloor(\text{integer}+t)/b\rfloor=\lfloor(\text{integer}+\lfloor t\rfloor)/b\rfloor$. $\square$

Hence $(d_j)$ is a path in the finite graph $G=G_{b,m,r}$ with vertices $(\rho_j,c_j)$ (plus a bounded memory of the last digits of $x$ and $y$ when words of length $>1$ are forbidden), edges $(\rho_{j-1},c_{j-1})\xrightarrow{d_j,e_j}(\rho_j,c_j)$ for all $(d_j,c_j)$ satisfying the recurrence and the avoidance constraints on $d_j$ and $e_j$. Conversely every infinite path with bounded carries satisfies $mx+r=c_0+0.e_1e_2\cdots$ (telescope the recurrence), so paths and joint members correspond except for $b$-adic rational ambiguities (countably many points).

**Theorem 2.3 (joint tail avoidance).** Let $F_x,F_y$ be forbidden word sets and $J=\{x:\ x\in K_{F_x}^{\rm tail},\ mx+r\in K_{F_y}^{\rm tail}\}$. Then (a) the tail of the digit sequence of every $x\in J$ is a path of the trimmed graph $G$; (b) $\dim_HJ\le\max_{\rm SCC}\log\rho/\log b$, with equality by the same argument as Theorem 2.1; (c) if every strongly connected component of the trimmed $G$ is a single cycle (**zero entropy**), every $x\in J$ is eventually periodic, i.e. rational. `Paper proof`.

*Script S4.* The recurrences and graph membership are verified exhaustively on 46,522 (string, position) pairs for $(b,m,r)\in\{(3,2,0),(3,5,0),(4,3,\tfrac12),(3,2,\tfrac12),(10,7,\tfrac13),(2,3,\tfrac25)\}$. The zero-entropy test (every SCC has as many edges as vertices) is exact integer graph arithmetic. Positive entropies are certified by exact characteristic polynomials (Faddeev–LeVerrier with exact integer division), Descartes and sign-change bracketing, and integer-power logarithm enclosures.

### 2.4 The census and its consequences

**Theorem 2.4 (exclusion census).** `Paper proof` of the transducer; the lists are exact `Finite certificate`. If $x\notin\mathbb Q$, then in each of the following cases $x$ and $mx$ (resp. $x+\tfrac12$) cannot both tail-avoid the digit/word:

1. **Base 3, digit 1, $m=2$.** Every irrational $x$ has the ternary digit $1$ infinitely often, or so does $2x$. *Hand proof:* if $x$ has tail digits in $\{0,2\}$, write them $2\varepsilon_j$ with $\varepsilon_j\in\{0,1\}$. Then $2x=4\sum\varepsilon_j3^{-j}$ and $4=3+1$, so the digit of $2x$ at position $j$ is $\varepsilon_j+\varepsilon_{j+1}\in\{0,1,2\}$ with no carry. It avoids $1$ iff $\varepsilon_j=\varepsilon_{j+1}$ for all large $j$, i.e. $\varepsilon$ is eventually constant and $x\in\mathbb Z[1/3]$. The automaton returns exactly the cycles $0$ and $2$.
2. **Base 3, any digit $d\in\{0,1,2\}$.** Zero entropy for $m\in\{2,5,6,8,11,14,15,18,24,26\}$ ($d=1$), and additionally $m=17,23$ for $d\in\{0,2\}$; all $2\le m\le30$ checked. Every other $m\le30$ has positive entropy ($m=3$ is a mere shift and keeps the full dimension $\log_32$).
3. **Base 4, digits 1 and 2, $m\in\{2,8\}$** (all $2\le m\le30$ checked); for digits $0$ and $3$ *no* multiplier $m\le30$ gives zero entropy.
4. **Binary, $x$ avoids `11` and $3x$ avoids `11`** (equally `00` and `00`): zero entropy, only eventually periodic $x$.
5. **Translation, base 3, digit 1:** $x$ and $x+\tfrac12$ cannot both tail-avoid $1$ unless $x$ is eventually periodic. For $r\in\{\tfrac14,\tfrac25,\tfrac18,\tfrac1{10}\}$ the joint set keeps positive dimension ($\le0.315,0.315,0.157,0.315$); for $r=\tfrac13$ the dimension is the full $\log_32$ (expected: $\tfrac13=0.1_3$ changes only one digit).
6. **Base 10:** for every digit $d$ and every $2\le m\le8$ the joint set has dimension $\le0.931$ and positive; the method gives *no* exclusion.

**Corollary 2.4′ (conditional-free statements about named constants).** $\pi$, $e$, $\ln2$, $\sqrt2$ are irrational. Hence for each constant $\alpha$: at least one of $\alpha,2\alpha$ has the ternary digit $1$ infinitely often; at least one of $\alpha,3\alpha$ has `11` infinitely often in binary (and likewise `00`); at least one of $\alpha,\alpha+\tfrac12$ has the ternary digit $1$ infinitely often; at least one of $\alpha,2\alpha$ has the base-4 digit $1$ infinitely often (and the digit $2$). `Paper proof` + exact `Finite certificate`. These are statements about *pairs*; no single constant's question is decided. I claim no priority: related questions about rational multiples of Cantor-set points (Mahler's problem) are in the literature (e.g. Schleischitz, Nagy) and I did not review it beyond recalling its existence.

**Exact growth rates for positive cases** (S4, exact characteristic polynomials):

| $(b;\ \text{constraint};\ m)$ | char. polynomial of dominant SCC | $\rho$ | $\dim_H$ |
|---|---|---|---|
| $3;\ d=1;\ 4$ | $x^2-x-1$ | $\phi$ | $\log_3\phi\in(0.4373,0.4386)$ |
| $3;\ d=1;\ 7$ | $x^4-2x^3+x^2-1=(x^2-x-1)(x^2-x+1)$ | $\phi$ | same |
| $4;\ d=0;\ 2$ | $x^2-3x+1$ | $\phi^2$ | $\log_4\phi^2=\log_2\phi\in(0.6933,0.6946)$ |
| $4;\ d=0;\ 3$ | $x^2-2x$ | $2$ | $\tfrac12\in(0.4993,0.5006)$ |
| $2;\ \texttt{11}/\texttt{11};\ 5$ | $x^4-x^3-1$ | $\approx1.38$ | $\in(0.4640,0.4653)$ |
| $2;\ \texttt{11}/\texttt{11};\ 7$ | $x^4-x^2-x=x(x^3-x-1)$ | plastic number | $\log_2\rho_{\rm pl}\in(0.4046,0.4060)$ |

(The enclosure widths are the integer-power resolution $1/1500$, not mathematical uncertainty.)

### 2.5 Barrier B2: additive structure

**Theorem 2.5 (B2).** Let $b\ge3$, $d\in\{0,\dots,b-1\}$, $T=\{a-c:a,c\ne d\}$ (symmetric, $M=\max T$) and $s=M/(b-1)$. If every gap between consecutive elements of $T$ is $\le2s$, then $K_d-K_d\supseteq[-s,s]$. The hypothesis holds for $3\le b\le12$ and all $d$: $s=1$ for interior $d$ and $s=(b-2)/(b-1)$ for $d\in\{0,b-1\}$.

*Proof.* Given $t\in[-s,s]$ choose $t_1\in T$ nearest to $bt$; then $|bt-t_1|\le s$ (gaps $\le2s$, and $bt\le bs=M+s$ at the ends), so the residual stays in $[-s,s]$; iterate. Each digit is $a-c$ with $a,c\ne d$. $\square$ `Finite certificate`: the gap condition for $b\le12$, and exact greedy telescoping for 427 targets (S3); e.g. $\tfrac12=u-v$ with $u,v\in C_3$ to $3^{-40}$.

**Consequences.** Every real in an interval is a difference of two numbers each missing $d$ (note $K_d$ is closed under $a\mapsto b-1-a$, so sums behave the same way). So no criterion of the form "if $\alpha\in K_d+K_d$" or "if $\alpha=u-v$ with $u,v$ missing $d$" excludes anything. This is why §2.4 is pair-specific: the joint set $K\cap(K+r)$ is nonempty (for $|r|\le s$) but may be countable, and the transducer decides when.

## 3. Part II. Exact symbolic and LP certificates

### 3.1 Flow identities

**Lemma 3.1 (Kirchhoff).** For a word $d_1\cdots d_N$ with pair counts $n(a,c)=\#\{i<N:(d_i,d_{i+1})=(a,c)\}$,
$$\sum_cn(a,c)-\sum_cn(c,a)=[d_1=a]-[d_N=a]\quad(\text{each }a).$$
Hence normalized pair frequencies of any prefix are within $1/N$ of the circulation polytope. `Paper proof`; exhaustive `Finite certificate` on 11,469 words (all binary words to length 12, ternary to length 7).

### 3.2 Binary `00` and `11`: the imbalance theorem

Let $Z_N,O_N$ count the digits $0,1$ among $d_1\cdots d_N$, $\Delta_N=O_N-Z_N$, $n_{aa}(N)$ the number of $i<N$ with $d_i=d_{i+1}=a$, and $e_i=+1$ if $d_i=0$, $-1$ if $d_i=1$.

**Lemma 3.2 (exact).** $n_{11}(N)-n_{00}(N)=\Delta_N+\tfrac12(e_1+e_N)$, and $n_{aa}=\#\{i\le N:d_i=a\}-\#\{\text{maximal }a\text{-runs}\}$. *Proof.* Count zeros, resp. ones, with multiplicity in adjacent pairs: $2n_{00}+n_{01}+n_{10}=2Z_N-[d_1=0]-[d_N=0]$ and $2n_{11}+n_{01}+n_{10}=2O_N-[d_1=1]-[d_N=1]$; subtract. $\square$ Exhaustive on 32,766 binary words.

**Theorem 3.2 (imbalance criterion).** Let $x$ be irrational with binary digits $d_n$.

(a) If `00` occurs only finitely often, then $\Delta_N\to+\infty$ and $n_{11}(N)=\Delta_N+O(1)\to\infty$.
(b) If `11` occurs only finitely often, then $\Delta_N\to-\infty$.
(c) Consequently, if $\Delta_N\le0$ for infinitely many $N$ then `00` occurs infinitely often; if $\Delta_N\ge0$ for infinitely many $N$ then `11` occurs infinitely often. In particular, if $\Delta_N=0$ infinitely often, both do.
(d) For every $N$: $n_{00}(N)\ge\max(0,-\Delta_N-1)$ and $n_{11}(N)\ge\max(0,\Delta_N-1)$.

*Proof.* If both `00` and `11` occurred finitely often the tail would alternate and $x$ would be rational. So if `00` is finite, $n_{11}\to\infty$; Lemma 3.2 gives $n_{11}=n_{00}+\Delta_N+O(1)$ with $n_{00}$ bounded. (b), (c), (d) follow identically. $\square$ `Paper proof`.

**Conditional corollary.** For $\alpha\in\{\pi,e,\ln2,\sqrt2\}$ in base 2: if the imbalance $\Delta_N(\alpha)$ changes sign (or vanishes) infinitely often, both `00` and `11` occur infinitely often. The hypothesis is not known for any of them. `Conditional`.

**Sharpness and scope.** The criterion is an implication, not an equivalence: a number tail-avoiding `00` must have $\Delta_N\to\infty$, but $\Delta_N\to\infty$ does not force `00` to stop. It is also the exact bridge between the golden-mean set (§2.1, typical $\Delta_N\approx0.447N$) and digit counts. The imbalance data for the four constants are in §5 (finite measurements only).

### 3.3 Moment–Farkas certificates

Let $\pi^{(N)}_a=C_a(N)/N$ be the empirical digit distribution of $d_1\cdots d_N$, so $m_j^{(N)}=\frac1N\sum_{n\le N}d_n^j=\sum_a\pi^{(N)}_aa^j$ exactly. Let $M_j=\frac1b\sum_{a=0}^{b-1}a^j$ be the uniform moments.

**Theorem 3.3.** For $1\le k\le b-1$ define
$$v(b,d,k)=\min\Big\{\pi_d:\ \pi\in\Delta^{b-1},\ \sum_a\pi_aa^j=M_j\ (j\le k)\Big\}.$$
(a) **Certificate.** If $p(a)=y_0+y_1a+\cdots+y_ka^k$ satisfies $p(a)\le[a=d]$ for all $a\in\{0,\dots,b-1\}$, then every $\pi$ feasible above has $\pi_d\ge E_{\rm unif}[p]=\sum_jy_jM_j$. By LP duality $v(b,d,k)$ is the maximum of $E_{\rm unif}[p]$ over such $p$, attained at a rational polynomial.
(b) **Frequency.** If $\frac1N\sum_{n\le N}d_n^j\to M_j$ for $j\le k$, then $\liminf C_d(N)/N\ge v(b,d,k)$. With tolerances $\eta_j\ge\limsup|m^{(N)}_j-M_j|$: $\liminf C_d(N)/N\ge E_{\rm unif}[p]-\sum_j|y_j|\eta_j$.
(c) **Sharpness.** Let $k^*(b,d)=\min\{k:v(b,d,k)>0\}$. For $k<k^*$ there is a rational probability vector on $\{0,\dots,b-1\}\setminus\{d\}$ with the same first $k$ moments, hence periodic sequences, and a $\nu$-typical point in the sense of Theorem 2.2, that satisfy the hypotheses of (b) up to $k$ moments and have **no digit $d$ at all**.

*Proof.* (a) $\sum_a\pi_a p(a)\le\pi_d$ and the left side equals $\sum_jy_jM_j$. (b) Every limit point of $\pi^{(N)}$ is feasible. (c) A vertex of the polytope has support of size $\le k+1$ and rational weights (Vandermonde system), giving the vector; sample it. $\square$ `Paper proof`.

`Finite certificate` (S6). The LP is solved exactly by enumerating all vertex supports (every $(k+1)$-subset: Vandermonde systems are invertible) for the primal and all tight sets of the dual; **strong duality is asserted** (primal vertex value equals dual polynomial value) for every $(b,d,k)$, and the dual polynomial is re-verified against the indicator. Results:

| $b$ | $d$ | $k^*(b,d)$ | $v(b,d,k^*)$ | dual polynomial $p$ (coefficients of $1,a,a^2,\dots$) |
|---|---|---|---|---|
| 3 | 1 | 2 | 1/3 | $0,\ 2,\ -1$, i.e. $p(a)=2a-a^2=1-(a-1)^2$ |
| 3 | 0 | 2 | 1/3 | $1,\ -\tfrac32,\ \tfrac12$ |
| 3 | 2 | 2 | 1/3 | $0,\ -\tfrac12,\ \tfrac12$ |
| 4 | 0, 3 | 2 | 1/6 | e.g. $d=0$: $1,\ -\tfrac43,\ \tfrac13$ |
| 4 | 1, 2 | 3 | 1/4 | e.g. $d=1$: $0,\ 3,\ -\tfrac52,\ \tfrac12$ |
| 10 | 0, 9 | 4 | 1/150 | e.g. $d=0$: $1,-\tfrac{133}{90},\tfrac{149}{270},-\tfrac7{90},\tfrac1{270}$ |
| 10 | 1, 8 | 6 | 3/280 | |
| 10 | 2, 7 | 8 | 1/14 | |
| 10 | 3, 6 | 8 | 1/30 | |
| 10 | 4, 5 | 9 | 1/10 | full Vandermonde |

In base 10 the *middle* digits 4 and 5 need all nine moments, i.e. the whole uniform law: no proper subfamily of digit-power constraints forces them. Base 3: the mean alone gives only $0$ (mass $\tfrac12,\tfrac12$ on $\{0,2\}$), the mean and the second moment force $\pi_1\ge\tfrac13$. The robust form is checked on a perturbed measure ($\pi_1=\tfrac1{50}$ equals $\tfrac13-\eta_2$, equality because $p$ touches the indicator at all three digits).

**Scope.** The hypotheses of (b) are exactly "$k$ digit-power sums have uniform leading order". They are implied by simple normality and by nothing weaker known for any classical constant. `Conditional` for $\pi,e,\ln2,\sqrt2$. The carry law below shows that mean constraints on $x$ and $mx$ jointly are constraints on the carry mean.

**Lemma 3.4 (carry-sum law).** If $mU$ is computed by schoolbook multiplication with carries $c_j$, then $s_b(mU)=m\,s_b(U)-(b-1)\sum_jc_j$. Hence if $x$ and $mx$ have limiting mean digit $(b-1)/2$, the limiting mean carry is $(m-1)/2$. `Paper proof` (each carry removes $b$ from one position and adds $1$ to the next); exhaustive on 7,200 products $(b,m,U)$.

### 3.5 Power radix: aligned versus overlapping occurrences

Let $B=b^k$. A base-$B$ digit is a block of $k$ consecutive base-$b$ digits.

**Theorem 3.5.** (a) *Offset decomposition.* For a $b$-word $w$ of length $L$ and offset $j\in\{0,\dots,k-1\}$, occurrences at positions $\equiv j\pmod k$ correspond bijectively to $B$-windows (one $B$-digit if $j+L\le k$, two consecutive $B$-digits otherwise) lying in a set $S_j(w)$; and $C_w=\sum_jC_w^{(j)}$ exactly. Therefore
$$\liminf f^{(b)}_w\ge\frac1k\sum_{j=0}^{k-1}\liminf f^{(B)}(S_j(w)),\qquad \limsup f^{(b)}_w\le\frac1k\sum_j\limsup f^{(B)}(S_j(w)).$$
(b) *Aligned lifting.* If $k\mid L$, $w$ is a $B$-word $W$ of length $L/k$ and $f^{(b)}_w\ge\frac1kf^{(B)}_W$.
(c) *Missing digits lift exactly.* The $b$-digit $d$ occurs infinitely often iff the $B$-digit lies infinitely often in the set $S^d$ of $B$-digits containing a $b$-digit $d$; $|B\setminus S^d|=(b-1)^k$, so $K_d^{(b)}=K_{S^d}^{(B)}$ with the same dimension.
(d) *Avoiding a single $B$-digit is strictly weaker:* $\log(B-1)/\log B>\log(b-1)/\log b$ for $k\ge2$, since $b^k-1>(b-1)^k$.
(e) *No converse:* periodic $0470\,0470\cdots$ in base 10 has overlapping count of the word `47` equal to the number of periods, and base-100 aligned count $0$.

`Paper proof`; exhaustive `Finite certificate` on 55,713 strings, i.e. 167,139 (string, word-length) pairs ($b=2,k\in\{2,3\}$; $b=3,k=2$; all words to length 3, all offsets, decoding of $B$-windows).

## 4. Part III. Partial coverage and carry control in $x=A+R$

Throughout $x=A+R$ with $A=\sum a_nb^{-n}$, $R=\sum r_nb^{-n}$, $x$ taken mod 1. Let $P=\{n:r_n\ne0\}$ be the support of $R$ and
$$\Delta=\{n:\ x_n\ne a_n\},\qquad \Delta_N=\Delta\cap[1,N].$$

**Lemma 4.1 (carry localization).** Let $c_n\in\{0,1\}$ be the carry *into* digit $n$ from the right ($c_n=1$ iff $\sum_{k>n}(a_k+r_k)b^{n-k}\ge1$). Then $x_n=(a_n+r_n+c_n)\bmod b$ and $c_{n-1}=[a_n+r_n+c_n\ge b]$. In particular if $r_n=0$: a carry survives through digit $n$ iff $a_n=b-1$ and $c_n=1$. Hence $\Delta=\{n:(r_n+c_n)\not\equiv0\bmod b\}$. `Paper proof` (the integer $a_n+r_n+c_n+\{\text{tail}\}/b$ argument of Lemma 2.3); verified digit by digit on 1,200 random $(A,R)$ pairs in bases 2, 3, 10.

**Theorem 4.2 ($\Delta$-stability).** For every word $w$ of length $L$ and every $N$,
$$\big|\#\{\text{occ. of }w\text{ in }x_1\cdots x_N\}-\#\{\text{occ. of }w\text{ in }a_1\cdots a_N\}\big|\le L\,|\Delta_N|.$$
Hence $\limsup f_x(w)\ge\limsup f_A(w)-L\bar\delta$ and $\liminf f_x(w)\ge\liminf f_A(w)-L\bar\delta$ with $\bar\delta=\limsup|\Delta_N|/N$. `Paper proof` (an occurrence of $w$ in $A$ disjoint from $\Delta$ is an occurrence in $x$); checked on 1,200 random instances.

**Lemma 4.3 (absorber).** Let $p\le q$ with $q\ge p+L$, $r_n=0$ for $p\le n<q$, and $a_q+r_q\le b-2$. Then $x_n=a_n$ for all $p\le n<q$; in particular an occurrence of $w$ ($|w|=L$) at $[p,p+L)$ in $A$ is an occurrence in $x$ *whatever $R$ does to the right of $q$*. *Proof.* The carry out of digit $q$ is $\lfloor(a_q+r_q+c_q)/b\rfloor=0$ since $a_q+r_q+c_q\le b-1$; below $q$ the digits $a_n\le b-1$ with $r_n=0$ and no incoming carry produce none. $\square$ `Paper proof`; checked on 12,000 planted occurrences ($b\in\{2,3,10\}$, several words). **Sharpness of the absorber:** $47999+00001=48000$ destroys the occurrence of `47`.

**Theorem 4.4 (disjoint-window transfer).** Suppose $R$ vanishes on windows $W_i$ (disjoint, increasing), and in each $W_i$ with $i\in I$ the sequence $A$ has an occurrence of $w$ at $p_i$ followed (inside $W_i$, at a position $q_i\ge p_i+L$) by a digit $\le b-2$. Then $x$ has an occurrence of $w$ at every $p_i$, $i\in I$. Thus: (i) if $I$ is infinite, $w$ occurs infinitely often in $x$; (ii) if the set $\{p_i\}$ has lower density $\delta$, then $\liminf f_x(w)\ge\delta$. `Paper proof` (Lemma 4.3 with $q=q_i$).

Normality of $A$ alone does not place an absorber before the seams that an adversarial $R$ selects; Theorem 4.5 quantifies how little such an $R$ can do when its support is sparse.

**Theorem 4.5 (sparse perturbation of a normal number).** Let $\Lambda_m(N)$ be the number of positions $\le N$ lying in maximal runs of $b-1$ of length $\ge m$ in $A$. Then for every $m\ge1$
$$|\Delta_N|\le(m+1)\,|P\cap[1,N]|+\Lambda_m(N)+m,\qquad \Lambda_m(N)\le m\cdot\#\{\text{occ. of }(b-1)^m\text{ in }a_1\cdots a_N\}.$$
(The additive $m$ accounts for a carry entering $[1,N]$ from a source beyond $N$; the script verifies the bound without it, for strings whose sources all lie inside.) Consequently, if $A$ is normal in base $b$ and $P$ has density zero, then $\Delta$ has density zero and $x=A+R$ is normal in base $b$ (all word frequencies $b^{-L}$).

*Proof.* A position $n\notin P$ lies in $\Delta$ only if a carry reaches it; a maximal block of such positions has all positions but its leftmost inside a run of $b-1$'s, and each block starts at a position of $P$ (the source). Each block therefore contributes $\le 1$ to $|\Delta\setminus P|$ outside a run of $b-1$'s, and its run part is a segment of a maximal run. Runs of length $<m$ contribute $\le m-1$ per block, hence $\le(m-1)|P|$; runs of length $\ge m$ contribute $\le\Lambda_m$; blocks number $\le|P|$. Total $\le|P|+|P|+(m-1)|P|+\Lambda_m$. For the second bound, a run of length $\ell\ge m$ has $\ell\le m(\ell-m+1)$ positions and contains $\ell-m+1$ occurrences of $(b-1)^m$. Finally $\Lambda_m/N\le m\cdot b^{-m}(1+o(1))$ by normality; let $N\to\infty$, then $m\to\infty$, and apply Theorem 4.2 for every $L$. $\square$ `Paper proof`; the two inequalities are checked on 900 adversarial instances with units placed at run ends.

**Theorem 4.6 (sharp perturbation thresholds).** Let $A$ be normal.
(a) *Single digit.* To obtain $x$ with no occurrence of the digit $d$ one needs $\liminf|\Delta_N|/N\ge1/b$, and $1/b$ is attained: replace each $d$ by $d+1$ ($d<b-1$; the case $d=b-1$ is the mirror image under $a\mapsto b-1-a$); $R=\sum_{a_n=d}b^{-n}$ has *support density exactly $1/b$* and there are no carries. So the bound $f_x(d)\ge1/b-\bar\delta$ of Theorem 4.2 is sharp.
(b) *Binary `00`.* To obtain $x$ avoiding `00`, $\liminf|\Delta_N|/N\ge1/6$, attained by flipping every second zero in each zero run (no carries, $R=\sum_{\text{flipped}}2^{-n}$). The same holds for `11`. The generic bound of Theorem 4.2 gives only $1/8$ for $L=2$, $b=2$; the true threshold is larger because a run of $\ell$ zeros needs $\lfloor\ell/2\rfloor$ changes.

*Proof of (b).* A zero-run of length $\ell$ in $A$ contains $\ell-1$ adjacent pairs $(n,n+1)$ with $a_n=a_{n+1}=0$; since $x$ has no `00`, each such pair has $x_n=1$ or $x_{n+1}=1$, i.e. contains a changed digit; a changed digit lies in $\le2$ pairs, so $\ge\lceil(\ell-1)/2\rceil=\lfloor\ell/2\rfloor$ changes are needed, and flipping every second zero achieves it without creating `00`. In a normal sequence the density of maximal zero-runs of length exactly $k$ is $2^{-(k+2)}$, so the cost density is $\sum_{k\ge2}\lfloor k/2\rfloor2^{-(k+2)}=\tfrac38\sum_{j\ge1}j4^{-j}=\tfrac16$. $\square$

`Finite certificate`: min Hamming distance to `00`-free words equals $\sum\lfloor\ell/2\rfloor$ over all binary words of length $\le12$ (exhaustive); the partial sums $\sum_{j\le J}3j2^{-2j-3}=\tfrac16-\tfrac23\,4^{-(J+1)}\,(J+1-J/4)$ hold exactly for $J\le40$.

### Counterexamples (barriers B3–B5)

**Counterexample 4.7 (B3: normal $A$, positive-density $R$).** $A$ normal, $R=\sum_{a_n=d}b^{-n}$. Then $x=A+R$ has *no* digit $d$ and no carries occurred. Scope: this is the extremal case of Theorem 4.6(a); for support density $<1/b$ the digit $d$ keeps lower frequency $\ge1/b-\text{density}$. `Paper proof` + `Finite certificate` (3,000-digit example, support density $306/3000$).

**Counterexample 4.8 (B4: non-normal $A$ with positive lower frequency; sparse $R$; carry cascades).** In base 10 let $A=0\ \prod_{i\ge1}(9^i\,0\,1^i)$ and add $1$ to the last $9$ of each run, so $R$ has exactly one nonzero digit per block. Then $A$ has lower frequency of the digit $9$ at least $\tfrac25$ at every prefix longer than 20, $R$ has $\sim\sqrt N$ nonzero digits among the first $N$, and $x=A+R$ has **no digit 9 at all** ($x\in K_9$, a missing-digit Cantor set). Each carry cascades through its entire run, so $|\Delta_N|/N\to\tfrac12$ although $|P\cap[1,N]|/N\to0$. This shows that in Theorem 4.5 the hypothesis "$A$ normal" cannot be weakened to "positive lower frequency of $w$", and that support density of $R$ does not control $\Delta$ without run control on $A$. `Paper proof` + `Finite certificate` (60 blocks: 60 nonzero digits of $R$ among 3,721 positions, $x$ has no 9).

**Counterexample 4.9 (B5: $A$ and $R$ both normal).** Fix any $y\in(0,1)$ (e.g. $y\in K_d$, or $y$ rational) and let $R=\{y-A\}$. The map $A\mapsto\{y-A\}$ preserves Lebesgue measure, so for Lebesgue-almost every $A$ both $A$ and $R$ are normal in every base, and $A+R\equiv y\pmod1$ has whatever digit structure $y$ has. In particular normality, uniform coverage and positive word frequencies of *both summands* do not constrain the tail of the sum. `Paper proof`.

**Consequence for partial-coverage transfer.** Every transfer theorem must control the carry-reach of $R$ into $A$: through (i) the density of $P$ and the run structure of $A$ (Theorem 4.5), or (ii) explicit absorbers (Lemma 4.3, Theorem 4.4). Bare positivity of word frequencies of $A$ is insufficient (Counterexample 4.8), as is bare size or smoothness of $R$ (Counterexample 4.7: support density, not magnitude, is what matters; $R$ above has magnitude $<b^{-1}$ but changes a fraction $1/b$ of the digits).

## 5. Classical constants: finite measurements only

Script S9 computes $\sqrt2$, $e$, $\ln2$, $\pi$ to 6,000 binary, 3,000 ternary, 3,000 quaternary and 1,500 decimal places with rigorous guard-digit control (the integer part $\lfloor x\,b^M\rfloor$ is asserted identical at both ends of the error interval), checks each decimal string against the 50 known leading digits, and checks base-4 digits against pairs of binary digits. Identity-level checks pass (Lemma 3.2 on every constant). **These numbers are measurements; they are evidence neither for nor against any statement of this note (Barrier 1.2).**

| constant | zeros / ones (6,000 bits) | $n_{00}$ / $n_{11}$ | $\Delta_N>0$, $<0$, $=0$ at $N$ = | first `00` / `11` |
|---|---|---|---|---|
| $\sqrt2$ | 3014 / 2986 | 1534 / 1506 | 1933, 3955, 112 | 8 / 2 |
| $e$ | 2951 / 3049 | 1463 / 1560 | 5934, 41, 25 | 12 / 3 |
| $\ln2$ | 3019 / 2981 | 1483 / 1444 | 2917, 3054, 29 | 5 / 3 |
| $\pi$ | 3017 / 2983 | 1517 / 1484 | 4, 5990, 6 | 1 / 11 |

Longest digit-free stretch in the computed prefix (digit in brackets): $\sqrt2$: base 3 $17\,(1)$, base 4 $27\,(2)$, base 10 $61\,(3)$; $e$: $23\,(0)$, $27\,(1)$, $67\,(5)$; $\ln2$: $16\,(0)$, $26\,(1)$, $73\,(1)$; $\pi$: $21\,(0)$, $28\,(3)$, $77\,(4)$. Every constant shows the ternary digit 1 within its first 60 ternary digits.

## 6. Status table for the weakest classical questions

| Question | What this note gives | Status |
|---|---|---|
| Every decimal digit infinitely often for $\pi,e,\ln2,\sqrt2$ | Moment–Farkas: needs $k^*\le9$ uniform digit-power sums (middle digits need all 9); transducer: nothing in base 10 ($m\le8$) | `Open` |
| Ternary digit 1 for $\pi,e,\ln2,\sqrt2$ | at least one of $\alpha,2\alpha$ has it infinitely often (Cor. 2.4′); single-constant question | `Open` |
| Binary `00` and `11` | Theorem 3.2 (imbalance sign changes, Conditional); at least one of $\alpha,3\alpha$ has `11` infinitely often (Cor. 2.4′) | `Open` |
| Positive lower frequency of any digit | Theorem 3.3 (needs $k^*$ moment constraints, Conditional) | `Open` |
| Transfer to $x=A+R$ | Theorems 4.2–4.6, sharp thresholds $1/b$, $1/6$ | `Paper proof` (general statements) |
| Missing digit excluded by irrationality / transcendence / exponent / complexity | **Refuted as a method**: Theorem 2.2 | `Paper proof` |

## 7. Barrier index

- **B1** (Thm 2.2, Cor 2.2′): no soft invariant excludes a missing digit or word.
- **B2** (Thm 2.5): $K_d-K_d$ contains an interval; additive criteria are vacuous.
- **B3** (Counterex. 4.7): positive-density perturbation destroys any digit at the exact threshold $1/b$.
- **B4** (Counterex. 4.8): sparse $R$ plus carry cascades kill a digit when $A$ is only positively covered.
- **B5** (Counterex. 4.9): $A,R$ normal does not constrain $A+R$.
- **B6** (Barrier 1.2): finite prefixes and finite statistics are irrelevant.
- **B7** (Thm 3.3(c)): $k<k^*$ moment constraints are compatible with a missing digit; $k^*$ is exact.
- **B8** (§2.4): in base 10, and for digits 0, 3 in base 4, no tested multiplier produces zero entropy.

## 8. Lean formalization recommendations

No Lean was written here. Suggested modules (check `NormalityChecker/CarryClosure.lean` for overlap before adding):

1. `CarryLocalization.lean`: Lemma 4.1 on finite digit lists, then the infinite-sequence version through $c_n=\lfloor\cdot\rfloor$; Theorem 4.2 as a counting lemma ($|\mathrm{occ}_x-\mathrm{occ}_A|\le L|\Delta|$, finite version by induction on prefixes); Lemma 4.3 (absorber).
2. `RunCarryBound.lean`: $|\Delta|\le(m+1)|P|+\Lambda_m$ and $\Lambda_m\le m\,\mathrm{occ}((b-1)^m)$ (purely finite combinatorics, good for `omega`/`decide` on bounded cases and a general induction); then Theorem 4.5 for normal $A$ using the project's normality predicate.
3. `BinaryImbalance.lean`: Lemma 3.2 (induction on words), Theorem 3.2(a)–(d); the proof that "no 00 and no 11 eventually" forces eventual periodicity.
4. `FlowIdentity.lean`: Lemma 3.1 and its use as a circulation-polytope bound.
5. `MomentFarkas.lean`: Theorem 3.3(a) is a one-line sum inequality; the certificate table for $b\in\{3,4,10\}$ is `norm_num` over `Finset.range b` with the rational polynomials above. Theorem 3.3(b) from limit points via compactness of the simplex.
6. `CarryTransducer.lean`: Lemma 2.3 (the recurrence), the base-3 $m=2$ case by the hand proof (needs only $\varepsilon_j+\varepsilon_{j+1}\ne1\Rightarrow\varepsilon_j=\varepsilon_{j+1}$), and a generic checker `zero_entropy (G : Graph)` decidable by SCC edge counting; instantiate on the census graphs with `decide`.
7. `PowerRadixOffsets.lean`: Theorem 3.5(a),(c) (exact counting identity $C_w=\sum_jC_w^{(j)}$ and the $(b-1)^k$ count).

Priorities for a single Lean sprint: (2), (3) and the base-3 case of (6): they are short, general, and block the most repeated informal arguments.

## 9. Reproducibility

```
python  scripts/phase46_a_alternative_sonnet.py
python -O scripts/phase46_a_alternative_sonnet.py
PYTHONUTF8=1 python scripts/portal.py check --strict
```

The script has zero runtime floats and no true division: Section S0 walks its own AST and rejects float/complex literals, `float()`, `/`, `assert` statements, forbidden imports, float format specs and any second `open()`. All checks go through `require()`, which raises `CheckFailure` (not `assert`), so `python` and `python -O` run the same checks; S0 also checks that `require(False, …)` actually raises. The audit is script-local and does not cover `fractions.py` internals, which only int/`Fraction` operands reach in this run. Heavy parts: S7 (55,713 strings) and S9 (digit generation); total runtime 45–60 s per run. Both interpreter modes exit 0 and print byte-identical output apart from the single line reporting the interpreter mode (about $1.4\cdot10^7$ individual `require()` calls).

This note changes no registry entry, benchmark, theorem index, Lean file, figure or README line. Cross-provider AI review is not independent human peer review; every `Paper proof` above awaits human refereeing, and every `External input` is cited from memory of the literature and should be rechecked against the primary sources before any promotion to a registered result.
