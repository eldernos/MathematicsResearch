# Missing-digit sets, exact carry transducers, moment-Farkas certificates and carry-controlled partial transfer

Phase 46, Wave I, Campaigns I and II, independent `W1-A-Alternative-Sonnet` (`claude-sonnet-5-5`, high). Replay: [phase46_a_alternative_sonnet.py](../../scripts/phase46_a_alternative_sonnet.py). This revision repairs every Critical, Moderate and actionable Minor finding of the cross-provider audit [r4-review-aalt-sol.md](r4-review-aalt-sol.md).

**Cross-provider AI review is not independent human peer review.** This note is a mathematical write-up by a language model. Nothing here is `Kernel-verified`; no Lean file was written or built; no benchmark status (`BC-01`…`BC-50`, `BF-01`…`BF-27`) changes; no registry entry is created. The scripts' finite computations are *finite measurements or exhaustive finite verifications of combinatorial identities*. They support the asymptotic statements and never replace their proofs.

**What changed after the R4 audit.** (1) Theorem 2.3 and the verifier now use the *tail graph*, whose start nodes carry every phase of the forward orbit of $r$ (the old strict graph, which demanded avoidance already in the transient prefix, can miss the component that carries the tails; §2.3 gives a counterexample that the script checks). (2) Theorem 4.5 is restated and re-proved with the run clipped at the right end of the prefix (the second inequality needs $+(m-1)$). (3) The support-density lower bound of Theorem 4.6 and Counterexample 4.7 is false and is replaced by a statement about changed positions, with an explicit counterexample for the support density. Moderate items: canonical expansions and endpoints (§1), reducible subshifts (§2.1), golden-mean frequencies and signs (§2.2), the Fourier scope (§2.2), the full difference *and sum* interval (§2.5), subfamilies of moments (§3.3), long words in the power-radix transfer (§3.5), the limit in the cost $1/6$ (§4), outward rounding of every displayed upper bound, and the strength of the script's own audit (§9). The ledger at the end of §9 lists each finding with its location.

## 0. Verdict

**No classical digit-occurrence question about $\pi$ (`BC-08`), $e$ (`BC-16`), $\ln 2$ (`BC-09`) or $\sqrt2$ (`BC-01`) is resolved.** For these four constants the questions "does the digit $d$ occur infinitely often in base $b$?", "do `00` and `11` both occur infinitely often in binary?" and "is the lower frequency positive?" stay `Open`. Other roster constants are different: the [benchmark roster](../../docs/benchmarks/classical-constants.toml) already records decimal normality of Champernowne and Copeland–Erdős and binary normality of the binary Stoneham control, so their digit and word frequencies in those bases are settled, and this note does not touch them. (Each of the binary digits $0,1$ occurs infinitely often for every irrational number, independently of the pair-word questions below.) What this note adds is a set of independent *tools*, each with a sharp scope, and a set of *barriers* that show exactly where each tool stops.

| # | Result | Content | Label |
|---|---|---|---|
| 2.1 | Entropy / dimension of $K_F$ | exact growth rates; $\dim_H=\log\rho/\log b$ | `Paper proof` (+ `External input`: Parry, Furstenberg) + `Finite certificate` |
| 2.2 | **Barrier B1** | a typical point of any missing-digit or golden-mean Cantor set is transcendental, has finite irrationality exponent $\le 2/s$, has *maximal* complexity and its sub-alphabet frequencies; it still has no digit $d$ | `Paper proof` |
| 2.3–2.4 | **Carry transducer** | exact tail automaton for $y=mx+r$ (all phases of the orbit of $r$); $x$ and $mx+r$ cannot both lose a digit/word unless $x$ is eventually periodic, in an explicit census | `Paper proof` + exact `Finite certificate` |
| 2.5 | **Barrier B2** | $K_d-K_d$ and $K_d+K_d$ are full intervals; a membership test in these sums carries no information inside the interval | `Paper proof` + `Finite certificate` |
| 3.2 | **Binary imbalance criterion** | $n_{11}-n_{00}=(\#1-\#0)+O(1)$ exactly; sign changes of the digit imbalance force `00` or `11` infinitely often | `Paper proof`; consequences for named constants are `Conditional` |
| 3.3 | **Moment–Farkas certificate** | exact minimal order $k^*(b,d)$ of the *prefix* of uniform digit-power moments $1,\dots,k$ that forces $\liminf C_d(N)/N>0$, with rational dual polynomials, sharp for prefixes | `Paper proof` + exact `Finite certificate`; application to named constants `Conditional` |
| 3.5 | Power-radix transfer | exact aligned/overlapping offset decomposition and lifting of missing digits | `Paper proof` + `Finite certificate` |
| 4.2–4.5 | **Carry-controlled partial transfer** | exact $\Delta$-stability, absorber lemma, sparse-perturbation theorem (clipped-run repaired), sharp kill thresholds $1/b$ and $1/6$ in changed positions | `Paper proof` + `Finite certificate` |
| 4.6–4.9 | **Counterexamples** | positive-density $R$, support density is the wrong measure, sparse $R$ with carry cascades (non-normal $A$), normal $A$ and normal $R$ with $A+R\equiv y$ arbitrary | `Paper proof` + `Finite certificate` |
| 5 | Classical constants | finite digit measurements only | `Finite certificate` (measurement) |

Evidence labels follow `docs/research-objectives.md`: `Paper proof`, `Conditional` (a hypothesis not known for the object it is applied to), `Finite certificate`, `External input`, `Open`.

## 1. Setting

Fix a radix $b\ge2$. Every $x\in[0,1)$ has a unique *canonical* expansion $x=\sum_{n\ge1}d_nb^{-n}$ not ending in $(b-1)^\infty$, and the canonical expansion of $\{bx\}$ is its shift. For a finite set $F$ of forbidden words, $\Sigma_F\subset\{0,\dots,b-1\}^{\mathbb N}$ is the set of sequences containing no word of $F$, $K_F=\{\sum d_nb^{-n}:d\in\Sigma_F\}$ is the (closed) geometric set, and
$$K_F^{\rm can}=\{x\in[0,1):\ \text{the canonical expansion of }x\text{ lies in }\Sigma_F\}\subseteq K_F .$$
Write $x\in K_F^{\rm tail}$ if the canonical expansion has a tail $d_{n_0+1}d_{n_0+2}\cdots$ in $\Sigma_F$ ("the tail avoids $F$"). The missing-digit set is $K_d=K_{\{(d)\}}$; the binary golden-mean sets are $K_{11}$ and $K_{00}$. Let $s_F=\dim_HK_F$. Pointwise, $K_F$ and $K_F^{\rm can}$ differ only at $b$-adic rationals that have a second expansion ending in $(b-1)^\infty$; the statements below are *eventual* statements about canonical tails, so these countably many points never matter for irrational $x$.

**Proposition 1.1 (tail avoidance is orbit hitting).** $x\in K_F^{\rm tail}$ iff $\{b^nx\}\in K_F^{\rm can}$ for some $n$, equivalently for all large $n$. For $F=\{w\}$ this says that the orbit eventually avoids the half-open cylinder $I_w=[0.w,\,0.w+b^{-|w|})$. *Proof.* The canonical expansion of $\{b^nx\}$ is the $n$-fold shift of that of $x$. $\square$ (A $b$-adic rational has an orbit that lands at $0$, whose expansion $0^\infty$ is unique, so the eventual form is the right one.)

**Barrier 1.2 (finite data are irrelevant).** Suppose $\Sigma_F$ contains a periodic sequence $v^\infty$ in which $v$ is not the constant word $(b-1)^{|v|}$. Then for every $N$ and every prefix $u$ of length $N$ the rational $y=0.u\,v^\infty$ has the canonical expansion $u\,v^\infty$ (it does not end in $(b-1)^\infty$) and lies in $K_F^{\rm tail}$. Hence no finite computation, however long, bears on tail avoidance. For the missing-digit sets ($b\ge3$) and for $K_{11},K_{00}$ such a periodic admissible tail exists (for example $(01)^\infty$ for the golden-mean sets, and any allowed digit other than $b-1$, repeated, for $K_d$). The hypothesis cannot be dropped: if the only admissible sequence is $(b-1)^\infty$ (for instance $F$ forbids every other digit), no canonical tail exists and $K_F^{\rm tail}=\varnothing$. `Paper proof` (trivial; recorded because every digit-statistics table in §5 is a *measurement*, not evidence for or against exclusion). The barrier shows that tail behaviour is underdetermined by any finite data in these sets; it leaves intact finite occurrence statements (a certified occurrence of a word at a certified position) and genuinely parameter-specific deductions from certified digits.

## 2. Part I. Missing-digit Cantor sets and forbidden-word subshifts

### 2.1 Entropy and dimension

Assume $\Sigma_F\ne\varnothing$ (otherwise $K_F=\varnothing$). Let $A_F$ be the transfer matrix on admissible $(L-1)$-words ($L$ the longest word of $F$), $\rho=\rho(A_F)$ its spectral radius, and $N_n$ the number of admissible words of length $n$.

**Theorem 2.1.** (a) $N_n\le C\,(1+n)^{\kappa}\rho^n$ for constants $C,\kappa$ (the polynomial factor comes from Jordan blocks and chains of components of maximal radius), and $N_n\le C\rho^n$ if $A_F$ is irreducible. (b) $\dim_HK_F\le\log\rho/\log b$ in general: cover $K_F$ by the $N_n$ cylinders of length $n$; the polynomial factor does not affect the exponent. (c) $\dim_HK_F=\log\rho/\log b$: for irreducible $A_F$ this is the classical Parry–Furstenberg–Falconer theorem, and in general the radius $\rho$ is attained on an irreducible component whose subshift lies in $\Sigma_F$, so equality persists (`External input`, not re-proved). `Paper proof` for (a)–(b).

A reducible example shows why the hypothesis matters: binary words avoiding `10` number exactly $n+1$, the transfer matrix $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ has spectral radius $1$, and the dimension is $0$. The set avoiding both `00` and `11` consists of exactly the two alternating sequences $0101\cdots$ and $1010\cdots$.

`Finite certificate` (script S1, exact integers): binary words avoiding `11` or `00` number exactly $F_{n+2}$ for $n\le30$; with $\phi=(1+\sqrt5)/2$,

$$0.6942<\log_2\phi<0.6943,\quad 0.6309<\log_3 2<0.6310,\quad 0.7924<\log_4 3<0.7925,\quad 0.9542<\log_{10}9<0.9543,$$

proved by the integer tests $\phi^{10000}>2^{6942}$ (via $\phi^n=(L_n+F_n\sqrt5)/2$) and $b^p<(b-1)^{10^4}<b^{p+1}$ (equality at a lattice endpoint is impossible: $\phi$ is irrational and $b,b-1$ are coprime). Transfer-matrix enclosures (Collatz–Wielandt on exact integer powers $A^{96}$, upper ends rounded outward): base 2 avoiding `010`: $[0.8062,0.8152]$; `000` or `111`: $[0.8718,0.8813]$; base 3 avoiding `11`: $[0.9125,0.9157]$, avoiding `01`: $[0.8729,0.8777]$; base 10 avoiding `47`: $[0.9947,0.9959]$; binary avoiding both `00` and `11`: entropy $0$ (the two alternating sequences, checked as exactly two admissible words of each length $\ge2$).

### 2.2 Barrier B1: no "soft" invariant excludes a missing digit

**Theorem 2.2 (B1).** Let $K$ be (i) $K_d$ with $b\ge3$, or (ii) the golden-mean set $K_{11}$ or $K_{00}$, with $s=\dim_HK$ ($s=\log_b(b-1)$, resp. $\log_2\phi$). Let $\nu$ be the Bernoulli measure uniform on the allowed digits, resp. the Parry measure. For $\nu$-almost every $x$:

1. $x$ is irrational and **transcendental**;
2. its irrationality exponent satisfies $\mu(x)\le 2/s$ (so $\mu(x)\le 3.17$ for $K_1\subset[0,1]$ in base 3, $\le 2.882$ for $K_{11}$ and $K_{00}$; outward-rounded values $2.524$ for $K_d$ in base 4 and $2.096$ in base 10);
3. every admissible word occurs with its $\nu$-frequency; in particular the factor complexity is **maximal**, $p_x(n)=N_n\asymp\rho^n$. In case (i) the allowed digits are equidistributed within the sub-alphabet. In case (ii) the Parry measure for avoidance of `11` gives the digit $1$ frequency $1/(1+\phi^2)$ and the digit $0$ frequency $\phi^2/(1+\phi^2)$, so the normalized imbalance is $(\#1-\#0)/N\to-1/\sqrt5$; for avoidance of `00` the frequencies are exchanged and the limit is $+1/\sqrt5$;
4. $x$ has no digit $d$ (case i), no word `11` (for $K_{11}$) resp. no word `00` (for $K_{00}$), at any position.

*Proof.* (1) $\nu$ is non-atomic and algebraic numbers are countable. (3) The ergodic theorem for the Bernoulli/Parry (mixing Markov) measure; every admissible cylinder has positive measure, so the countable intersection of the corresponding full-measure events has full measure. (4) By definition. (2) For a cylinder $I_w$ of level $n$, $\nu(I_w)\le C\rho^{-n}$ (Bernoulli: $(b-1)^{-n}$; Parry: $u_{w_1}v_{w_n}\rho^{-(n-1)}$ with positive eigenvectors). A ball of radius $r\in(b^{-n-1},b^{-n}]$ has length $2r\le2b^{-n}$ and meets at most $4$ closed level-$n$ cells (three half-open cylinders; four if both boundary points are counted and the centre sits on a cell edge), so $\nu(B(y,r))\le4C(br)^s$. For $\tau>2/s$ and $q\in[2^k,2^{k+1})$, the centres $p/q$ of balls $B(p/q,q^{-\tau})$ meeting $K\subset[0,1]$ lie in $[-1,2]$, so there are at most $3\cdot4^{k+1}$ pairs $(p,q)$, and $\sum_k3\cdot4^{k+1}\cdot4C(b2^{-k\tau})^s\ll\sum_k2^{k(2-\tau s)}<\infty$. Borel–Cantelli gives $\mu(x)\le\tau$ for a.e. $x$ (the approximations have $q\to\infty$ because $x$ is irrational); take a countable sequence $\tau\downarrow2/s$. $\square$

`Finite certificate` (S2): the ball-covering count $\le\lfloor\ell b^n\rfloor+2$ closed cells (and $4$ attained for $\ell=2b^{-n}$), the Frostman inequality $(b-1)^{-n}\le(br)^{p/Q}$ with a rational exponent $p/Q\le s$, $F_{n+2}\le2\phi^n$ for $n<60$ (for all $n$ by Binet's formula, $F_{n+2}\le(\phi^{n+2}+1)/\sqrt5\le2\phi^n$), the exact words-avoiding-`11` counts $\binom{n-k+1}{k}$ with $k$ ones, whose mean of $Z-O$ lies within $1$ of $n/\sqrt5$ for $n\le60$ (the finite shadow of the imbalance $-1/\sqrt5$), and the integer tests $2^{317}\ge3^{200}$ and $\phi^{1441}>2^{1000}$ that give $2/s\le3.17$ and $\le2.882$. Truncating $2/\log_43=2.5237\ldots$ to $2.523$ or $2/\log_{10}9=2.0959\ldots$ to $2.095$ would be false upper bounds (integer comparisons $3^{2523}<4^{2000}$ and $9^{419}<10^{400}$ show it); all displayed upper bounds are rounded outward.

**Corollary 2.2′ (what cannot exclude a missing digit).** None of: irrationality; transcendence; finite irrationality exponent (explicitly $\le2/s$); superlinear (indeed exponential, maximal) subword complexity; uniform digit distribution *within* the allowed alphabet (case i); can by itself exclude "the tail misses a digit/word". The same holds on the low-complexity side: base-$b$ expansions over $\{0,\dots,b-1\}\setminus\{d\}$ coded by a Sturmian word have $p(n)=n+1$ and are transcendental (Adamczewski–Bugeaud 2007, Theorem 1, which gives $\liminf p(n)/n=+\infty$ for algebraic irrationals; Ferenczi–Mauduit 1997 gave the earlier direct Sturmian result; `External input`), so a missing digit is also compatible with minimal complexity. `Paper proof` + `External input`.

**What unconditional digit-count results do exist.** For a real algebraic irrational $\alpha$ of degree $D$, the number of binary `1` digits among the first $N$ is $>cN^{1/D}$ (Bailey–Borwein–Crandall–Pomerance 2004, Theorem 7.1) — a growth bound with no positive lower density and no statement about a specified digit in a higher base — and $\liminf p_\alpha(n)/n=\infty$ (Adamczewski–Bugeaud 2007). Both are `External input`; neither excludes a missing digit $d\ne0$ in a base $\ge3$, so for $\sqrt2$ the missing-digit question (Mahler's problem) stays `Open`.

**Fourier scope.** Let $\varphi(t)=\frac1{b-1}\sum_{a\ne d}e^{2\pi iat}$, so $\hat\nu(\xi)=\prod_{n\ge1}\varphi(\xi b^{-n})$. Then $\hat\nu(b^k)=\prod_{n\ge k+1}\varphi(b^{k-n})=\hat\nu(1)$ for all $k\ge0$ (the factors with $n\le k$ have integer arguments and equal $\varphi(0)=1$). The first factor of $\hat\nu(1)$ is $\varphi(1/b)=-e^{2\pi id/b}/(b-1)\ne0$; later factors are nonzero because their summands lie in an open semicircle, and their deviations from $1$ are summable, so $\hat\nu(1)\ne0$ and the measure $\nu$ is not Rajchman. This is a statement about the *measure*. Decay of the Weyl sums $\frac1N\sum_{n\le N}e(hb^nx)$ of an individual $x$ at every nonzero integer frequency $h$ *would* imply equidistribution of $\{b^nx\}$ and exclude digit avoidance, but the measure calculation gives no such orbit estimates, and I know of no usable Fourier or Mahler-measure criterion for individual points.

### 2.3 The carry transducer

Fix $b$, an integer $m\ge1$ and a rational $r\in[0,1)$. Write $r=0.g_1g_2\cdots$ in base $b$ (eventually periodic), $\rho_j=\{b^jr\}$, $u_j=\{b^jx\}$, and the **carry**
$$c_j=\lfloor mu_j+\rho_j\rfloor,\qquad 0\le c_j\le m-1\ \text{ if }\rho_j=0,\quad 0\le c_j\le m\ \text{ if }\rho_j>0 .$$

**Lemma 2.3 (recurrence).** With $y=mx+r$ and digits $e_j$ of $\{y\}$:
$$m\,d_j+g_j+c_j=b\,c_{j-1}+e_j,\qquad 0\le e_j<b.$$
*Proof.* $mu_{j-1}+\rho_{j-1}=(md_j+g_j+mu_j+\rho_j)/b$, and $\lfloor(\text{integer}+t)/b\rfloor=\lfloor(\text{integer}+\lfloor t\rfloor)/b\rfloor$; with $w_j=\{mu_j+\rho_j\}=\{b^jy\}$ one gets $bw_{j-1}=e_j+w_j$. $\square$ The recurrence holds for the canonical expansions of $x$ and $\{y\}$. Telescoping $\sum_{j\le N}b^{-j}(\cdot)$ gives $m\sum_{j\le N}d_jb^{-j}+\sum_{j\le N} g_jb^{-j}+c_Nb^{-N}=c_0+\sum_{j\le N}e_jb^{-j}$.

**The tail graph.** Let $F_x,F_y$ be forbidden word sets of lengths $\le L_x,L_y$. The *tail graph* $G=G_{b,m,r,F_x,F_y}$ has vertices $(\rho,c,\xi,\eta)$ with: a phase $\rho$ in the forward orbit $\{\rho_j:j\ge0\}$ of $r$; a carry $c$ in the range allowed at $\rho$; and *any clean* memories $\xi,\eta$ (the last $L_x-1$ digits of $x$ and $L_y-1$ digits of $y$ contain no forbidden word). Its edges are $(\rho,c,\xi,\eta)\xrightarrow{\,d,e\,}(\rho',c',\xi',\eta')$ for all digits $d,e$ and carries $c'$ with $\rho'=\{b\rho\}$, $md+\lfloor b\rho\rfloor+c'=bc+e$, and no forbidden word completed by $d$ or $e$. The *start nodes are all vertices*: discarding $N_0+L$ digits of a point whose tails avoid from position $N_0$ leaves a vertex of this graph, whatever happened earlier, and only the phase at that time matters. Because $r$ is rational, the phases are eventually periodic, and only the *cyclic* components (including those at recurrent phases) can carry an infinite path; pre-periodic phases are harmless. Trimming removes vertices without an infinite forward path.

**Theorem 2.3 (joint tail avoidance).** Let $J=\{x:\ x\in K_{F_x}^{\rm tail},\ \{mx+r\}\in K_{F_y}^{\rm tail}\}$ (canonical tails). Then:

(a) for irrational $x\in J$ there is $N$ such that the pairs $(d_j,e_j)$, $j>N$, form an infinite path of the tail graph, with every carry and phase equal to $c_j=\lfloor mu_j+\rho_j\rfloor$ and $\rho_j$. Conversely, an infinite path $(d_j,e_j)$ with bounded carries starting at a vertex of phase $\rho_N$ gives, for every prefix $h\in\{0,\dots,b^N-1\}$ and $x=(h+u)/b^N$ with $u=\sum_{j}d_{N+j}b^{-j}$, the relation $\{b^N(mx+r)\}=\{mu+\rho_N\}=0.e_{N+1}e_{N+2}\cdots$ up to non-canonical representations. Non-canonical digit streams (ending in $(b-1)^\infty$) occur only at rational points, e.g. the formal all-`2` cycle of the ternary $m=2$ graph and the eventual all-`1` output cycles of the binary `00`/`00` graph; they never affect an irrational.

(b) $\dim_HJ\le\log\lambda/\log b$, where $\lambda$ is the maximal spectral radius over the cyclic strongly connected components ($\lambda=1$ if every such component is a single cycle, and $J\setminus\mathbb Q=\varnothing$ if the trimmed graph has no infinite path, in particular if it is empty). Equality holds as well: for a cyclic component of radius $\lambda>1$ fix an initial vertex; an $n$-digit $x$-cylinder maps under $x\mapsto mx+r$ to an interval of length $mb^{-n}$ on the affine branch, hence to at most $m+2$ possible output prefixes; with the initial vertex and both prefixes fixed, all intermediate carries and memories are determined. The projection of the Perron (Parry) edge measure of the component therefore has mass $O(\lambda^{-n})$ on each $x$-cylinder and gives $O(r^{\log_b\lambda})$ to balls, and no mass to endpoint exceptions; so $\dim_H\ge\log\lambda/\log b$ (`External input`: Parry's construction and Furstenberg's dimension formula). The countable union over entrance times and prefixes $h$ does not change the dimension.

(c) if every cyclic strongly connected component of the trimmed graph is a single cycle (**zero entropy**, which includes the case of no cyclic component), every irrational $x$ is excluded: $J\subset\mathbb Q$. `Paper proof`.

*Why all phases (a counterexample to the strict graph).* Take $b=4$, $m=1$, $r=\tfrac12$ and forbid the digits $2,3$ in both streams. Starting only at the phase $r$ forces avoidance at position $1$, where $y=x+\tfrac12$ has first digit $2$ or $3$: the *strict* graph (start at $\rho_0=r$ only) has no infinite path. But the tails after one digit are $x\in\{0,1\}^\infty$ with $y$-digits equal to the $x$-digits, so $J$ has dimension $\log_42=\tfrac12$. The tail graph has one loop of multiplicity $2$ (characteristic polynomial $z-2$). The script checks both facts, and checks directly that for $x$ with digits in $\{0,1\}$ the digits of $x+\tfrac12$ are $2+x_1,x_2,x_3,\dots$. A singleton component without a loop is kept in the trimmed graph when it feeds a cycle and is no obstruction.

*Script S4.* The recurrences and graph membership are verified exhaustively on 95,904 (string, position) pairs for $(b,m,r)\in\{(3,2,0),(3,5,0),(4,3,\tfrac12),(3,2,\tfrac12),(10,7,\tfrac13),(2,3,\tfrac25),(4,1,\tfrac12),(2,3,0)\}$, together with the fractional carry-sum law. For ten restricted instances (including the critical one above, the binary `11`/`11`, `00`/`00`, `11`/`00` graphs and several translations) every eventually periodic $x=0.w\,v^\infty$ with $|w|\le4$, $|v|\le5$ is computed *exactly* with $y=mx+r$, and every transition observed after both streams start to avoid is checked to be an edge of the tail graph (62,928 transitions), which tests the graph against true orbits including the transient before the tails start. The zero-entropy test (every cyclic component has as many edges as vertices) is exact integer graph arithmetic. Positive entropies are certified by exact characteristic polynomials (Faddeev–LeVerrier with exact integer division), a Collatz–Wielandt bracket of the Perron radius with exact integer $q$-th powers, an **exact Sturm count showing that the characteristic polynomial has a single real root in that bracket** (so the bisected root is the Perron root, not another root), and integer-power logarithm enclosures.

### 2.4 The census and its consequences

**Theorem 2.4 (exclusion census).** `Paper proof` of the transducer; the lists are exact `Finite certificate` (the script compares the computed lists with the fixed expected lists below). If $x\notin\mathbb Q$, then in each of the following cases $x$ and $mx$ (resp. $x+\tfrac12$) cannot both tail-avoid the digit/word:

1. **Base 3, digit 1, $m=2$.** Every irrational $x$ has the ternary digit $1$ infinitely often, or so does $2x$. *Hand proof:* if the tail of $x$ (positions $j>N$) has digits in $\{0,2\}$, write them $2\varepsilon_j$ with $\varepsilon_j\in\{0,1\}$. Then $2x=4\sum\varepsilon_j3^{-j}$ and $4=3+1$, so for every $j>N$ the digit of $2x$ at position $j$ is $\varepsilon_j+\varepsilon_{j+1}\in\{0,1,2\}$ with no carry. It avoids $1$ iff $\varepsilon_j=\varepsilon_{j+1}$ for all large $j$, i.e. $\varepsilon$ is eventually constant and $x\in\mathbb Z[1/3]$. The automaton returns exactly the cyclic components with label pairs $0/0$ and $2/2$ (the all-`2` cycle is a formal non-canonical tail, a terminating rational).
2. **Base 3, any digit $d\in\{0,1,2\}$.** Zero entropy for $m\in\{2,5,6,8,11,14,15,18,24,26\}$ ($d=1$), and additionally $m=17,23$ for $d\in\{0,2\}$; all $2\le m\le30$ checked. Every other $m\le30$ has positive entropy ($m=3$ is a mere shift and keeps the full dimension $\log_32$).
3. **Base 4, digits 1 and 2, $m\in\{2,8\}$** (all $2\le m\le30$ checked); for digits $0$ and $3$ *no* multiplier $m\le30$ gives zero entropy.
4. **Binary, $x$ avoids `11` and $3x$ avoids `11`** (equally `00` and `00`): zero entropy, only eventually periodic $x$. The cyclic components have label pairs (input/output, up to rotation) $0/0$ and $01/00$ for `11`/`11`, and $1/1$ and $01/11$ for `00`/`00`; every infinite path eventually stays in one of them. Hence for irrational $x$ at least one of $x,3x$ has infinitely many `11`, and at least one has infinitely many `00` (not necessarily the same one). **The mixed constraint** ($x$ avoids `11`, $3x$ avoids `00`) is a different graph with *positive* entropy (dimension $\le0.410$, S4), so it gives no exclusion.
5. **Translation, base 3, digit 1:** $x$ and $x+\tfrac12$ cannot both tail-avoid $1$ unless $x$ is eventually periodic (the phase stays $\tfrac12$ and the recurrent graph is the two-cycle in the carry with label pairs $0/2$, $2/0$, i.e. tails $(02)^\infty$ or $(20)^\infty$). For $r\in\{\tfrac14,\tfrac25,\tfrac1{10}\}$ the joint set has dimension exactly $\tfrac12\log_32\in(0.315,0.316]$ (dominant cyclic phase components with characteristic polynomial $z^2-2$ or $z^4-4$); for $r=\tfrac18$ it is $\tfrac14\log_32\in(0.157,0.158]$ ($z^4-2$); for $r=\tfrac13$ the eventual phase is zero and the dimension is the full $\log_32$ (expected: $\tfrac13=0.1_3$ changes only one digit). The upper bounds $0.315$ and $0.157$ of the earlier draft were false (the exact values exceed them).
6. **Base 10:** for every digit $d$ and every $2\le m\le8$ (70 cases) the joint set satisfies $0.89<\dim_H\le0.932$ (exact integer power comparisons), so the method gives *no* exclusion. The four cases $d\in\{0,9\}$, $m\in\{2,5\}$ have Perron radius $(9+\sqrt{65})/2>8.531128$ (characteristic polynomial $z^2-9z+4$, resp. $z^3\cdot$ that), hence dimension $>0.931$; the bound $0.931$ of the earlier draft was false.

**Corollary 2.4′ (conditional-free statements about named constants).** $\pi$, $e$, $\ln2$, $\sqrt2$ are irrational. Hence for each constant $\alpha$ (apply the census to $\{\alpha\}$: tails and fractional parts of $2\alpha$, $3\alpha$, $\alpha+\tfrac12$ are unchanged): at least one of $\alpha,2\alpha$ has the ternary digit $1$ infinitely often; at least one of $\alpha,3\alpha$ has `11` infinitely often in binary (and, possibly through the other one, `00`); at least one of $\alpha,\alpha+\tfrac12$ has the ternary digit $1$ infinitely often; at least one of $\alpha,2\alpha$ has the base-4 digit $1$ infinitely often (and the digit $2$). `Paper proof` + exact `Finite certificate`. These are statements about *pairs*; no single constant's question is decided. I make no priority claim and did not review the literature on rational multiples of Cantor-set points beyond recalling that it exists; relevant background is Mahler's paper on the digits of multiples of an irrational number (Bull. Austral. Math. Soc. 8 (1973)). The multiplicative Cantor-intersection results of Abram–Lagarias (arXiv:1308.3133) concern the 3-adic setting.

**Exact growth rates for positive cases** (S4, exact characteristic polynomials; enclosures use the integer-power resolution $1/1500$ and are rounded outward):

| $(b;\ \text{constraint};\ m)$ | char. polynomial of dominant SCC | $\rho$ | $\dim_H$ |
|---|---|---|---|
| $3;\ d=1;\ 4$ | $x^2-x-1$ | $\phi$ | $\log_3\phi\in(0.4373,0.4387)$ |
| $3;\ d=1;\ 7$ | $x^4-2x^3+x^2-1=(x^2-x-1)(x^2-x+1)$ | $\phi$ | same |
| $4;\ d=0;\ 2$ | $x^2-3x+1$ | $\phi^2$ | $\log_4\phi^2=\log_2\phi\in(0.6942,0.6943)$ (S1); this enclosure gives $(0.6940,0.6954)$ |
| $4;\ d=0;\ 3$ | $x^2-2x$ | $2$ | $\tfrac12\in(0.4993,0.5007)$ |
| $2;\ \texttt{11}/\texttt{11};\ 5$ | $x^4-x^3-1$ | $\approx1.38$ | $\in(0.4640,0.4654)$ |
| $2;\ \texttt{11}/\texttt{11};\ 7$ | $x^4-x^2-x=x(x^3-x-1)$ | plastic number | $\log_2\rho_{\rm pl}\in(0.4046,0.4060)$ |

(The enclosure widths are the integer-power resolution, not mathematical uncertainty.)

### 2.5 Barrier B2: additive structure

For a finite digit set $S\subset\mathbb Z$ with $m_1=\min S<m_2=\max S$ write $K(S)=\{\sum s_nb^{-n}:s_n\in S\}$.

**Lemma 2.5.** If every gap between consecutive elements of $S$ is at most $g=(m_2-m_1)/(b-1)$, then $K(S)=[m_1/(b-1),\,m_2/(b-1)]$.

*Proof.* Let $I=[m_1/(b-1),m_2/(b-1)]$, an interval of length $g$, and $t\in I$. The window $W_t=[bt-m_2/(b-1),\,bt-m_1/(b-1)]$ has length $g$; since $bt\in[bm_1/(b-1),bm_2/(b-1)]$, its left end is $\le m_2$ and its right end is $\ge m_1$, so $W_t$ meets $[m_1,m_2]$. A closed interval of length $g$ that meets $[m_1,m_2]$ contains an element $\sigma$ of $S$ (it contains $m_1$ or $m_2$, or lies inside $(m_1,m_2)$, in which case the next element of $S$ after the largest one at or below its left end lies in it, since gaps are $\le g$). Then $t'=bt-\sigma\in I$. Iterating gives $t=\sum_{i\le n}\sigma_ib^{-i}+t_nb^{-n}$ with $t_n\in I$ bounded, so $t\in K(S)$ ($K(S)$ is closed). The reverse inclusion is the diameter. $\square$

**Theorem 2.5 (B2).** Let $b\ge3$, $D=\{0,\dots,b-1\}\setminus\{d\}$, $M=\max(D-D)$ and $s=M/(b-1)$. Then
$$K_d-K_d=[-s,s],\qquad K_d+K_d=\Big[\tfrac{2\min D}{b-1},\tfrac{2\max D}{b-1}\Big],$$
with $s=1$ for interior $d$ and $s=(b-2)/(b-1)$ for $d\in\{0,b-1\}$; the sum set is $[0,2]$ for interior $d$, $[2/(b-1),2]$ for $d=0$ and $[0,2(b-2)/(b-1)]$ for $d=b-1$.

*Proof.* Apply Lemma 2.5 to $S=D-D$ and $S=D+D$, so $K_d\mp K_d=K(S)$. *Endpoint $d$:* $D$ is consecutive, so $D\pm D$ is consecutive, the gaps are $1$, and $1\le(m_2-m_1)/(b-1)=2(b-2)/(b-1)$ for $b\ge3$. *Interior $d$* ($1\le d\le b-2$): $m_2-m_1=2(b-1)$, so $g=2$. $D-D\supseteq D\cup(-D)$ with $0\in D$, and $D\cup(-D)$ misses only isolated integers, so its gaps are $\le2$. $D+D\supseteq D\cup\big((b-1)+D\big)$ covers $\{0,\dots,2b-2\}$ except the isolated points $d$ and $b-1+d$ (the neighbours $d\pm1$ and $b-1+d\pm1$ are present), so the gaps are $\le2$. $\square$ `Finite certificate` (S3): the gap condition for $3\le b\le12$ and every $d$ for both sets (the proof above covers all $b\ge3$), exact greedy telescoping for 854 targets; and the exact example $\tfrac12=\tfrac34-\tfrac14$ with $\tfrac34=0.(20)_3$ and $\tfrac14=0.(02)_3$ both in the ternary Cantor set (the earlier 40-digit approximation is not needed).

**Consequences.** Reflection $a\mapsto b-1-a$ carries $K_d$ to $K_{b-1-d}$ (not to itself unless $d=(b-1)/2$; S3 checks the digit sets). Inside the interval, the membership $\alpha\in K_d-K_d$ or $\alpha\in K_d+K_d$ is automatic, so such a membership test carries no information for targets in the interval; this does not address other additive criteria or targets outside the interval. This is why §2.4 is pair-specific: the joint set $K\cap(K+r)$ is nonempty for $|r|\le s$ (since $r\in K-K$) but may be countable, and the transducer decides when.

## 3. Part II. Exact symbolic and LP certificates

### 3.1 Flow identities

**Lemma 3.1 (Kirchhoff).** For a word $d_1\cdots d_N$ with pair counts $n(a,c)=\#\{i<N:(d_i,d_{i+1})=(a,c)\}$,
$$\sum_cn(a,c)-\sum_cn(c,a)=[d_1=a]-[d_N=a]\quad(\text{each }a).$$
Closing the path by the single edge $(d_N,d_1)$ makes the pair counts a circulation. Hence the pair counts divided by $N$ are within $\ell^1$ distance exactly $1/N$ of the circulation polytope, and, for $N>1$, the pair probabilities $n(a,c)/(N-1)$ are within *total variation* at most $1/N$ of the circulation polytope normalized by $N$. `Paper proof`; exhaustive `Finite certificate` on 11,469 words (all binary words to length 12, ternary to length 7), including the circulation, the $\ell^1$ equality and the total-variation bound.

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

**Sharpness and scope.** The criterion is an implication, not an equivalence: a number tail-avoiding `00` must have $\Delta_N\to\infty$, but $\Delta_N\to\infty$ does not force `00` to stop. Example: the concatenation of $1^{j+2}00$ for $j=1,2,\dots$ has $\Delta_N\ge J(J+1)/2$ once $N$ passes block $J$ and contains `00` once per block (checked in S5 for 60 blocks). It is also the exact bridge between the golden-mean sets (§2.2: typical $\Delta_N/N\to-1/\sqrt5$ on $K_{11}$ and $+1/\sqrt5$ on $K_{00}$) and digit counts. The imbalance data for the four constants are in §5 (finite measurements only).

### 3.3 Moment–Farkas certificates

Let $\pi^{(N)}_a=C_a(N)/N$ be the empirical digit distribution of $d_1\cdots d_N$, so $m_j^{(N)}=\frac1N\sum_{n\le N}d_n^j=\sum_a\pi^{(N)}_aa^j$ exactly. Let $M_j=\frac1b\sum_{a=0}^{b-1}a^j$ be the uniform moments.

**Theorem 3.3.** For $1\le k\le b-1$ define
$$v(b,d,k)=\min\Big\{\pi_d:\ \pi\in\Delta^{b-1},\ \sum_a\pi_aa^j=M_j\ (j\le k)\Big\}.$$
(a) **Certificate.** If $p(a)=y_0+y_1a+\cdots+y_ka^k$ satisfies $p(a)\le[a=d]$ for all $a\in\{0,\dots,b-1\}$, then every $\pi$ feasible above has $\pi_d\ge E_{\rm unif}[p]=\sum_jy_jM_j$. By LP duality $v(b,d,k)$ is the maximum of $E_{\rm unif}[p]$ over such $p$, attained at a rational polynomial.
(b) **Frequency.** If $\frac1N\sum_{n\le N}d_n^j\to M_j$ for $j\le k$, then $\liminf C_d(N)/N\ge v(b,d,k)$. With tolerances $\eta_j\ge\limsup|m^{(N)}_j-M_j|$: $\liminf C_d(N)/N\ge E_{\rm unif}[p]-\sum_j|y_j|\eta_j$.
(c) **Sharpness (for prefixes of moments).** Let $k^*(b,d)=\min\{k:v(b,d,k)>0\}$. For $1\le k<k^*$ there is a rational probability vector $\pi$ on $\{0,\dots,b-1\}\setminus\{d\}$ with the same first $k$ moments (a vertex of the feasible polytope). Hence (i) periodic digit sequences with the frequencies $\pi$, and (ii) typical points of the Bernoulli measure with weights $\pi$ (strong law), satisfy the hypotheses of (b) for $j\le k$ and have **no digit $d$ at all**. These typical points are typical for *that* Bernoulli measure, not for the uniform missing-digit measure of Theorem 2.2, and they generally do not satisfy its conclusions. If $\pi$ has support of size $\ge2$, the measure is non-atomic and its typical points are irrational and transcendental with positive Hausdorff dimension; if $\pi$ is a point mass the only realization is a constant sequence (for ternary $d=0$, $k=1$ the unique witness is the point mass at the digit $1$, giving the rational $0.111\ldots_3=\tfrac12$). Canonical realizations need a periodic representative not equal to $(b-1)^\infty$; all witnesses displayed below have one.

*Proof.* (a) $\sum_a\pi_a p(a)\le\pi_d$ and the left side equals $\sum_jy_jM_j$. (b) Every limit point of $\pi^{(N)}$ is feasible (compactness); the signed-error estimate gives the tolerance form. (c) A vertex of the polytope has support of size $\le k+1$ and rational weights (Vandermonde system), giving the vector; sample it. $\square$ `Paper proof`.

`Finite certificate` (S6). The LP is solved exactly by enumerating all vertex supports (every $(k+1)$-subset: Vandermonde systems are invertible) for the primal and all tight sets of the dual; **strong duality is asserted** (primal vertex value equals dual polynomial value) for every $(b,d,k)$, and the dual polynomial is re-verified against the indicator. For every $k<k^*$ the script also verifies the primal witness (nonnegative, sums to one, omits $d$, matches each uniform moment). Results:

| $b$ | $d$ | $k^*(b,d)$ | $v(b,d,k^*)$ | dual polynomial $p$ (coefficients of $1,a,a^2,\dots$) |
|---|---|---|---|---|
| 3 | 1 | 2 | 1/3 | $0,\ 2,\ -1$, i.e. $p(a)=2a-a^2=1-(a-1)^2$ |
| 3 | 0 | 2 | 1/3 | $1,\ -\tfrac32,\ \tfrac12$ |
| 3 | 2 | 2 | 1/3 | $0,\ -\tfrac12,\ \tfrac12$ |
| 4 | 0, 3 | 2 | 1/6 | e.g. $d=0$: $1,\ -\tfrac43,\ \tfrac13$ |
| 4 | 1, 2 | 3 | 1/4 | e.g. $d=1$: $0,\ 3,\ -\tfrac52,\ \tfrac12$ |
| 10 | 0, 9 | 4 | 1/150 | e.g. $d=0$: $1,-\tfrac{133}{90},\tfrac{149}{270},-\tfrac7{90},\tfrac1{270}$ |
| 10 | 1, 8 | 6 | 3/280 | printed by S6 |
| 10 | 2, 7 | 8 | 1/14 | printed by S6 |
| 10 | 3, 6 | 8 | 1/30 | printed by S6 |
| 10 | 4, 5 | 9 | 1/10 | printed by S6 (the prefix of order 9) |

All 17 optimal dual polynomials are printed by S6; the rows quoted here are compared with the computed ones exactly. In base 10 the *middle* digits 4 and 5 need the whole *prefix* of order 9, i.e. the whole uniform law, but $k^*$ is the minimal length of a prefix $1,\dots,k$, not a minimal subfamily: for the digit 5, the moments $2,\dots,9$ alone already force a positive lower frequency. Let $L_a$ be the degree-9 cardinal polynomial on $\{0,\dots,9\}$; $p=L_5-\tfrac9{10}L_3$ has zero linear coefficient (the linear coefficients of $L_5,L_3$ are $126/5,28$), satisfies $p(a)\le[a=5]$ at every digit, and has $E_{\rm unif}p=\tfrac1{100}$, so $\pi_5\ge\tfrac1{100}$. The certificate and the prefix threshold for the digit 4 are separate and unchanged. Base 3: the mean alone gives only $0$ (mass $\tfrac12,\tfrac12$ on $\{0,2\}$ for $d=1$), the mean and the second moment force $\pi_1\ge\tfrac13$. The robust form is *attained* on a perturbed measure: $\pi=(0.49,0.02,0.49)$ has $\eta_1=0$, $\eta_2=47/150$ and $\pi_1=\tfrac1{50}=\tfrac13-\eta_2$ exactly, because $p$ touches the indicator at all three digits.

*Primal witnesses at $k=k^*-1$* (weights at the listed digits, zero elsewhere; reflection $a\mapsto b-1-a$ supplies the other half of each base since it preserves matching the first $k$ moments; S6 reproduces all of them exactly):

- Base 3: $d=0$, $k=1$: unit mass at $1$; $d=1$, $k=1$: equal masses at $0,2$.
- Base 4: $d=0$, $k=1$: equal masses at $1,2$; $d=1$, $k=2$: weights $(\tfrac13,\tfrac12,\tfrac16)$ at $0,2,3$.
- Decimal $d=0$, order 3, digits $(1,2,5,8)$, weights $(2/7,1/9,5/18,41/126)$.
- Decimal $d=1$, order 5, digits $(0,2,3,5,7,9)$, weights $(131/1050,39/175,1/10,9/50,87/350,13/105)$.
- Decimal $d=2$, order 7, digits $(0,1,3,4,5,6,8,9)$, weights $(19,27,48,6,6,48,27,19)/200$.
- Decimal $d=3$, order 7, digits $(0,1,2,4,5,7,8,9)$, weights $(29,21,48,42,42,48,21,29)/280$.
- Decimal $d=4$, order 8, digits $(0,1,2,3,5,6,7,8,9)$, weights $(125,135,90,210,252,42,162,117,127)/1260$.

**Scope.** The hypotheses of (b) are exactly "$k$ digit-power sums have uniform leading order". They are implied by simple normality and by nothing weaker known for any classical constant. `Conditional` for $\pi,e,\ln2,\sqrt2$. The carry law below shows that mean constraints on $x$ and $mx$ jointly are constraints on the carry mean.

**Lemma 3.4 (carry-sum law).** If $mU$ is computed by schoolbook multiplication with carries $c_j$, then $s_b(mU)=m\,s_b(U)-(b-1)\sum_jc_j$. Hence if $x$ and $mx$ have limiting mean digit $(b-1)/2$, the limiting mean carry is $(m-1)/2$. For the fractional transducer with $r=0$, summing the recurrence of Lemma 2.3 gives $\sum_{j\le N}e_j=m\sum_{j\le N}d_j-(b-1)\sum_{j=1}^{N}c_j+b(c_N-c_0)$ with a bounded boundary term. `Paper proof` (each carry removes $b$ from one position and adds $1$ to the next); exhaustive on 7,200 products $(b,m,U)$ and on every terminating input of the transducer tests.

### 3.5 Power radix: aligned versus overlapping occurrences

Let $B=b^k$. A base-$B$ digit is a block of $k$ consecutive base-$b$ digits.

**Theorem 3.5.** (a) *Offset decomposition.* For a $b$-word $w$ of length $L$ and offset $j\in\{0,\dots,k-1\}$, occurrences at positions $\equiv j\pmod k$ correspond bijectively to windows of $s_j=\lceil(j+L)/k\rceil$ consecutive $B$-digits lying in a set $S_j(w)$ (the windows whose base-$b$ expansion carries $w$ at offset $j$); $s_j$ can exceed two once $L>k+1$ (for $k=2$, $j=1$, $L=4$ it is three). And $C_w=\sum_jC_w^{(j)}$ exactly. Taking frequencies over complete aligned $B$-prefixes (an $O(1)$ end effect),
$$\liminf f^{(b)}_w\ge\frac1k\sum_{j=0}^{k-1}\liminf f^{(B)}(S_j(w)),\qquad \limsup f^{(b)}_w\le\frac1k\sum_j\limsup f^{(B)}(S_j(w)).$$
Parts (b)–(e) hold with frequencies read as limits when they exist, and as the corresponding lower/upper frequencies otherwise.
(b) *Aligned lifting.* If $k\mid L$, $w$ is a $B$-word $W$ of length $L/k$ and $f^{(b)}_w\ge\frac1kf^{(B)}_W$.
(c) *Missing digits lift exactly.* The $b$-digit $d$ occurs infinitely often iff the $B$-digit lies infinitely often in the set $S^d$ of $B$-digits containing a $b$-digit $d$; $|B\setminus S^d|=(b-1)^k$, so $K_d^{(b)}=K_{S^d}^{(B)}$ with the same dimension.
(d) *A comparison of dimensions only:* $\log(B-1)/\log B>\log(b-1)/\log b$ for $k\ge2$, since $b^k-1>(b-1)^k$. A sequence avoiding a single $B$-digit need not avoid any $b$-digit; avoiding the $b$-digit $d$ is the same as avoiding every $B$-digit in $S^d$.
(e) *No converse:* periodic $0470\,0470\cdots$ in base 10 has overlapping count of the word `47` equal to the number of periods, and base-100 aligned count $0$.

`Paper proof`; exhaustive `Finite certificate` on 55,713 strings, i.e. 167,139 (string, word-length) pairs ($b=2,k\in\{2,3\}$; $b=3,k=2$; all words to length 3, all offsets, every word counted both directly and through the decoding of the $B$-windows), and on 353,090 further pairs with long words ($L>k+1$, windows of three or more $B$-digits).

## 4. Part III. Partial coverage and carry control in $x=A+R$

Throughout $x=A+R$ with $A=\sum a_nb^{-n}$, $R=\sum r_nb^{-n}$, $x$ taken mod 1. Let $P=\{n:r_n\ne0\}$ be the support of $R$, $P_N=P\cap[1,N]$ and
$$\Delta=\{n:\ x_n\ne a_n\},\qquad \Delta_N=\Delta\cap[1,N].$$

**Lemma 4.1 (carry localization).** Let $c_n\in\{0,1\}$ be the carry *into* digit $n$ from the right ($c_n=1$ iff $\sum_{k>n}(a_k+r_k)b^{n-k}\ge1$). Then $x_n=(a_n+r_n+c_n)\bmod b$ and $c_{n-1}=[a_n+r_n+c_n\ge b]$. In particular if $r_n=0$: a carry survives through digit $n$ iff $a_n=b-1$ and $c_n=1$. Hence $\Delta=\{n:(r_n+c_n)\not\equiv0\bmod b\}$. `Paper proof` (the integer $a_n+r_n+c_n+\{\text{tail}\}/b$ argument of Lemma 2.3); verified digit by digit on 1,200 random $(A,R)$ pairs in bases 2, 3, 10.

**Theorem 4.2 ($\Delta$-stability).** For every word $w$ of length $L$ and every $N$,
$$\big|\#\{\text{occ. of }w\text{ in }x_1\cdots x_N\}-\#\{\text{occ. of }w\text{ in }a_1\cdots a_N\}\big|\le L\,|\Delta_N|.$$
Hence $\limsup f_x(w)\ge\limsup f_A(w)-L\bar\delta$ and $\liminf f_x(w)\ge\liminf f_A(w)-L\bar\delta$ with $\bar\delta=\limsup|\Delta_N|/N$. `Paper proof` (an occurrence of $w$ in $A$ disjoint from $\Delta$ is an occurrence in $x$); checked on 1,200 random instances.

**Lemma 4.3 (absorber).** Let $p\le q$ with $q\ge p+L$, $r_n=0$ for $p\le n<q$, and $a_q+r_q\le b-2$. Then $x_n=a_n$ for all $p\le n<q$; in particular an occurrence of $w$ ($|w|=L$) at $[p,p+L)$ in $A$ is an occurrence in $x$ *whatever $R$ does to the right of $q$*. *Proof.* The carry out of digit $q$ is $\lfloor(a_q+r_q+c_q)/b\rfloor=0$ since $a_q+r_q+c_q\le b-1$; below $q$ the digits $a_n\le b-1$ with $r_n=0$ and no incoming carry produce none. $\square$ `Paper proof`; checked on 12,000 planted occurrences ($b\in\{2,3,10\}$, several words). **Sharpness of the absorber:** $47999+00001=48000$ destroys the occurrence of `47`.

**Theorem 4.4 (disjoint-window transfer).** Suppose $R$ vanishes on windows $W_i$ (disjoint, increasing), and in each $W_i$ with $i\in I$ the sequence $A$ has an occurrence of $w$ at $p_i$ followed (inside $W_i$, at a position $q_i\ge p_i+L$) by a digit $\le b-2$. Then $x$ has an occurrence of $w$ at every $p_i$, $i\in I$. Thus: (i) if $I$ is infinite, $w$ occurs infinitely often in $x$; (ii) if the set $\{p_i\}$ has lower density $\delta$, then $\liminf f_x(w)\ge\delta$. `Paper proof` (Lemma 4.3 with $q=q_i$). The final-edge loss of $O(L)$ per prefix does not change the density.

Normality of $A$ alone does not place an absorber before the seams that an adversarial $R$ selects; Theorem 4.5 quantifies how little such an $R$ can do when its support is sparse.

**Theorem 4.5 (sparse perturbation of a normal number).** Let $\Lambda_m(N)$ be the number of positions $\le N$ lying in maximal runs of $b-1$ of length $\ge m$ in the *infinite* $A$ (a run may extend beyond $N$; a run clipped by $N$ contributes its part $\le N$). Then for every $m\ge1$ and every $N$
$$|\Delta_N|\le(m+1)\,|P_N|+\Lambda_m(N)+m,\qquad \Lambda_m(N)\le m\cdot\#\{\text{occ. of }(b-1)^m\text{ in }a_1\cdots a_N\}+(m-1).$$
Consequently, if $A$ is normal in base $b$ and $P$ has density zero, then $\limsup|\Delta_N|/N\le mb^{-m}$ for every $m$, so $\Delta$ has density zero and $x=A+R$ is normal in base $b$ (all word frequencies $b^{-L}$).

*Proof of the first bound.* Let $n\le N$ with $n\notin P$. By Lemma 4.1, $n\in\Delta$ iff $c_n=1$, and then $c_{n-1}=1$ iff $a_n=b-1$. Let $B=[i,j]$ be a maximal block of consecutive positions of $\Delta\setminus P$. For $i<n\le j$ we have $c_{n-1}=1$, hence $a_n=b-1$: the positions $i+1,\dots,j$ lie in a run of $b-1$'s of $A$. The carry $c_j=1$ comes from position $j+1$; if $j+1\notin P$, then $c_{j+1}=1$ and $a_{j+1}=b-1$, so $j+1\in\Delta\setminus P$, contradicting maximality. Hence $j+1\in P$ or $j=N$. Distinct blocks have distinct right neighbours, so at most $|P_N|$ blocks have $j+1\in P_N$, and at most one block ends at $N$ (a carry chain entering from beyond the prefix). A block with $|B|-1<m$ contributes $|B|\le m$ positions. A block with $|B|-1\ge m$ contributes its leftmost position and $|B|-1$ positions inside a run of length $\ge m$; those are counted by $\Lambda_m(N)$, disjointly for different blocks. Hence the blocks with $j+1\in P_N$ contribute at most $m|P_N|+\Lambda_m(N)$ positions, and the last block contributes at most $m$ positions beyond those charged to $\Lambda_m(N)$. Adding $|\Delta_N\cap P|\le|P_N|$ gives $|\Delta_N|\le(m+1)|P_N|+\Lambda_m(N)+m$.

*Proof of the second bound.* A maximal run of length $\ell\ge m$ lying inside $[1,N]$ contributes $\ell$ to $\Lambda_m(N)$ and contains $\ell-m+1\ge1$ occurrences of $(b-1)^m$ in $a_1\cdots a_N$, and $\ell\le m(\ell-m+1)$ because $(m-1)(\ell-m)\ge0$. A run clipped by $N$ (at most one) contributes $t$ positions: if $t\ge m$ it contains $t-m+1$ occurrences and $t\le m(t-m+1)$; if $t<m$ it contributes $t\le m-1$ positions and no occurrence. This unaccounted clipped contribution is the additive $m-1$; it is needed: for $A$ beginning $0,(b-1)^m,0$ and $N=2$ one has $\Lambda_m(2)=1$ and no completed word in the prefix. *Limit.* By normality, $\#\{\text{occ.}\}/N\to b^{-m}$, hence $\limsup\Lambda_m(N)/N\le mb^{-m}$, and $|P_N|/N\to0$; let $m\to\infty$ and apply Theorem 4.2 for every $L$. $\square$ `Paper proof`. `Finite certificate` (S8): both inequalities hold on *every* pair $(a,r)$ with $b=2$, $n\le7$ and $b=3$, $n\le4$, every prefix $N$ and every $m\le4$ (696,952 instances) on the whole string, so carries from beyond $N$ and clipped runs are exercised; on 360 adversarial instances with planted runs and units at run ends, every prefix $N$ and $m\le6$; the clipped-run counterexample shows that the old form of the second inequality fails; and the same run estimate for zero runs of binary strings holds on 200 random strings, every prefix.

**Theorem 4.6 (sharp perturbation thresholds).** Let $A$ be normal. All thresholds are stated for $\Delta$, the set of *changed positions*.

(a) *Single digit, $b\ge3$.* To obtain $x$ with no occurrence of the digit $d$, every occurrence of $d$ in $A$ must change, so $\liminf|\Delta_N|/N\ge1/b$. This is attained: for $d<b-1$ replace each $d$ by $d+1$ (no carries; $R=\sum_{a_n=d}b^{-n}$ has support density exactly $1/b$); for $d=b-1$ replace $b-1$ by $b-2$, a subtraction without borrows, i.e. a signed perturbation taken modulo $1$ (adding the same unit pattern instead produces carries). The bound $f_x(d)\ge1/b-\bar\delta$ of Theorem 4.2 ($L=1$) is therefore sharp. For $b=2$: eliminating the digit $1$ gives $x=0$ (change density $1/2$, degenerate), and the digit $0$ cannot be eliminated from a canonical expansion of $x\in[0,1)$, so there is no extremizer.
(b) *Binary `00`.* To obtain $x$ avoiding `00`, $\liminf|\Delta_N|/N\ge1/6$, and $1/6$ is attained by flipping every second zero in each zero run (no carries, $R=\sum_{\text{flipped}}2^{-n}$). The same holds for `11` by reflection (subtract at the selected ones, a signed perturbation modulo $1$). The generic bound of Theorem 4.2 gives only $1/8$ for $L=2$, $b=2$; the true threshold is larger because a run of $\ell$ zeros needs $\lfloor\ell/2\rfloor$ changes.

*Proof of (b).* *Cost of a finite run.* A zero-run of length $\ell$ in $A$ contains $\ell-1$ adjacent pairs $(n,n+1)$ with $a_n=a_{n+1}=0$; since $x$ has no `00`, each pair contains a changed digit (if both were unchanged they would both be $0$); a changed digit lies in $\le2$ pairs, so $\ge\lceil(\ell-1)/2\rceil=\lfloor\ell/2\rfloor$ changes are needed inside the run, and flipping the second, fourth, … zero achieves it without creating `00`. *Passing to the infinite normal stream.* Fix a cutoff $m$. The complete maximal zero runs of length exactly $k<m$ inside $[1,N]$ are the occurrences of $1\,0^k1$, which have frequency $2^{-(k+2)}$ by normality; they are disjoint, so $\liminf|\Delta_N|/N\ge\sum_{2\le k<m}\lfloor k/2\rfloor2^{-(k+2)}$. For the realization, the positions in runs of length $\ge m$ (including the initial and terminal runs) are at most $\Lambda_m^{(0)}(N)$, whose $\limsup/N$ is at most $m2^{-m}$ by the second bound of Theorem 4.5 applied to zero runs, and flipping every second zero changes at most that many of them. Hence $\limsup|\Delta_N|/N\le\sum_{2\le k<m}\lfloor k/2\rfloor2^{-(k+2)}+m2^{-m}$. Letting $m\to\infty$ gives the common limit $\sum_{k\ge2}\lfloor k/2\rfloor2^{-(k+2)}=\tfrac38\sum_{j\ge1}j4^{-j}=\tfrac16$. $\square$

`Finite certificate`: min Hamming distance to `00`-free words equals $\sum\lfloor\ell/2\rfloor$ over all binary words of length $\le12$ (exhaustive), and flipping every second zero attains it and is `00`-free; the partial sums $\sum_{j\le J}3j2^{-2j-3}=\tfrac16-\tfrac23\,4^{-(J+1)}\,(J+1-J/4)$ hold exactly for $J\le40$. For $d=b-1$ in base 10, subtraction of the indicator removes the digit with no borrow.

### Counterexamples (barriers B3–B5)

**Counterexample 4.7 (B3: normal $A$, positive-density $R$).** Let $b\ge3$, $d<b-1$, $A$ normal and $R=\sum_{a_n=d}b^{-n}$. Then $x=A+R$ has *no* digit $d$ and no carries occurred, $|\Delta_N|\sim N/b$. Scope: this is the extremal case of Theorem 4.6(a) for support density $1/b$. $R<b^{-J}$ as soon as the first $J$ digits of $A$ avoid $d$ (a fixed prefix does not affect normality), so the magnitude of $R$ is as small as we like; if $a_1=d$ one has $R\ge1/b$. `Paper proof` + `Finite certificate` (3,000-digit example in S8).

**Counterexample 4.7′ (support density is the wrong measure).** The bound $f_x(d)\ge1/b-(\text{support density of }R)$ is false, and so is any universal lower bound on the support density of $R$ by $1/b$. Take a Lebesgue-typical (normal) decimal $A$, read it in aligned pairs and aim at the digit $3$. On every aligned pair `33` put the remainder pair `07`, so the sum pair is `40`; on every other occurrence of `3` put a `1` at that position and zeros elsewhere. Each sum pair has value below $100$, so the stream of sum pairs is canonical and no carry crosses a pair, and all threes disappear. Since aligned `33` has frequency $1/100$ among pairs, the support of $R$ has density $\tfrac1{10}-\tfrac1{200}=\tfrac{19}{200}<\tfrac1{10}$ while the change density is $\tfrac1{10}$. `Paper proof` + `Finite certificate` (S8: 2,000 pairs, 379 threes, 16 aligned `33`; $x$ has no 3, $|\Delta|=379$, $|\operatorname{supp}R|=363$). Hence B3 must be stated for changed positions, and for $b\ge3$.

**Counterexample 4.8 (B4: non-normal $A$ with positive lower frequency; sparse $R$; carry cascades).** In base 10 let $A=0\ \prod_{i\ge1}(9^i\,0\,1^i)$ and add $1$ to the last $9$ of each run, so $R$ has exactly one nonzero digit per block. The prefix through block $i$ has length $(i+1)^2$ and $i(i+1)/2$ nines, so the block-end frequency is $i/(2(i+1))$; frequencies rise through each run of nines and then fall to the block end. After position $20$ the infimum is $\tfrac25$, attained at position $25$. Then $A$ has lower frequency of the digit $9$ at least $\tfrac25$ at every prefix longer than 20, $R$ has $\sim\sqrt N$ nonzero digits among the first $N$, and $x=A+R$ has **no digit 9 at all** ($x\in K_9$, a missing-digit Cantor set): each carry wipes an entire run of nines and increments the preceding $0$ or $1$, and no other changes are required. Hence $|\Delta_N|/N\to\tfrac12$ although $|P\cap[1,N]|/N\to0$. This shows that in Theorem 4.5 the hypothesis "$A$ normal" cannot be weakened to "positive lower frequency of $w$", and that support density of $R$ does not control $\Delta$ without run control on $A$. `Paper proof` + `Finite certificate` (60 blocks: 60 nonzero digits of $R$ among 3,721 positions, $x$ has no 9; the minimum $2/5$ at position 25 and the block-end formulas are checked exactly).

**Counterexample 4.9 (B5: $A$ and $R$ both normal).** Fix any $y\in(0,1)$ (e.g. $y\in K_d$, or $y$ rational) and let $R=\{y-A\}$. The map $A\mapsto\{y-A\}$ preserves Lebesgue measure, so for Lebesgue-almost every $A$ both $A$ and $R$ are absolutely normal (intersect the two full-measure sets), and $A+R\equiv y\pmod1$ has whatever digit structure $y$ has. In particular normality, uniform coverage and positive word frequencies of *both summands* do not constrain the tail of the sum. `Paper proof`.

**Consequence for partial-coverage transfer.** The transfer statements proved here control the carry-reach of $R$ into $A$ either (i) through the density of $P$ and the run structure of $A$ (Theorem 4.5), or (ii) through explicit absorbers (Lemma 4.3, Theorem 4.4). Without any carry control such statements fail: bare positivity of word frequencies of $A$ is insufficient (Counterexample 4.8), as is bare size of $R$ (Counterexample 4.7: the change density, not the magnitude, is what matters; $R$ can be made as small as we like) or smoothness of $R$. No necessity theorem is claimed that every transfer theorem must use one of these two forms.

## 5. Classical constants: finite measurements only

Script S9 computes $\sqrt2$, $e$, $\ln2$, $\pi$ to 6,000 binary, 3,000 ternary, 3,000 quaternary and 1,500 decimal places with rigorous guard-digit control (the integer part $\lfloor x\,b^M\rfloor$ is asserted identical at both ends of the error interval), checks each decimal string against the 50 known leading digits, and checks base-4 digits against pairs of binary digits (the first 2,000 aligned pairs). Identity-level checks pass (Lemma 3.2 on every constant). **These numbers are measurements; they are evidence neither for nor against any statement of this note (Barrier 1.2).**

| constant | zeros / ones (6,000 bits) | $n_{00}$ / $n_{11}$ | $\Delta_N>0$, $<0$, $=0$ at $N$ = | first `00` / `11` |
|---|---|---|---|---|
| $\sqrt2$ | 3014 / 2986 | 1534 / 1506 | 1933, 3955, 112 | 8 / 2 |
| $e$ | 2951 / 3049 | 1463 / 1560 | 5934, 41, 25 | 12 / 3 |
| $\ln2$ | 3019 / 2981 | 1483 / 1444 | 2917, 3054, 29 | 5 / 3 |
| $\pi$ | 3017 / 2983 | 1517 / 1484 | 4, 5990, 6 | 1 / 11 |

Longest digit-free stretch in the computed prefix (digit in brackets): $\sqrt2$: base 3 $17\,(1)$, base 4 $27\,(2)$, base 10 $61\,(3)$; $e$: $23\,(0)$, $27\,(1)$, $67\,(5)$; $\ln2$: $16\,(0)$, $26\,(1)$, $73\,(1)$; $\pi$: $21\,(0)$, $28\,(3)$, $77\,(4)$. Every constant, and also its double $2\alpha$ (a separate computation with the same guard-digit control), shows the ternary digit 1 within its first 60 ternary digits.

## 6. Status table for the weakest classical questions

| Question | What this note gives | Status |
|---|---|---|
| Every decimal digit infinitely often for $\pi,e,\ln2,\sqrt2$ | Moment–Farkas: needs a prefix of $k^*\le9$ uniform digit-power sums (middle digits need the whole prefix of order 9); transducer: nothing in base 10 ($m\le8$) | `Open` |
| Ternary digit 1 for $\pi,e,\ln2,\sqrt2$ | at least one of $\alpha,2\alpha$ has it infinitely often (Cor. 2.4′); single-constant question | `Open` |
| Binary `00` and `11` | Theorem 3.2 (imbalance sign changes, Conditional); at least one of $\alpha,3\alpha$ has `11` infinitely often (Cor. 2.4′) | `Open` |
| Positive lower frequency of any digit | Theorem 3.3 (needs $k^*$ moment constraints, Conditional) | `Open` |
| Transfer to $x=A+R$ | Theorems 4.2–4.6, sharp thresholds $1/b$ and $1/6$ in changed positions | `Paper proof` (general statements) |
| Missing digit excluded by irrationality / transcendence / exponent / complexity | **Refuted as a method**: Theorem 2.2 | `Paper proof` |

## 7. Barrier index

- **B1** (Thm 2.2, Cor 2.2′): no soft invariant excludes a missing digit or word.
- **B2** (Thm 2.5): $K_d-K_d$ and $K_d+K_d$ are intervals; membership tests in these sums carry no information inside the interval.
- **B3** (Counterex. 4.7, 4.7′): a positive change density destroys any digit ($b\ge3$) at the exact threshold $1/b$ of changed positions; support density is not the right measure.
- **B4** (Counterex. 4.8): sparse $R$ plus carry cascades kill a digit when $A$ is only positively covered.
- **B5** (Counterex. 4.9): $A,R$ normal does not constrain $A+R$.
- **B6** (Barrier 1.2): finite prefixes and finite statistics are irrelevant to tail avoidance.
- **B7** (Thm 3.3(c)): $k<k^*$ prefix moment constraints are compatible with a missing digit; $k^*$ is exact for prefixes (not for arbitrary subfamilies).
- **B8** (§2.4): in base 10, and for digits 0, 3 in base 4, no tested multiplier produces zero entropy.

## 8. Lean formalization recommendations

No Lean was written here. Suggested modules (check `NormalityChecker/CarryClosure.lean` for overlap before adding):

1. `CarryLocalization.lean`: Lemma 4.1 on finite digit lists, then the infinite-sequence version through $c_n=\lfloor\cdot\rfloor$; Theorem 4.2 as a counting lemma ($|\mathrm{occ}_x-\mathrm{occ}_A|\le L|\Delta|$, finite version by induction on prefixes); Lemma 4.3 (absorber).
2. `RunCarryBound.lean`: the *prefix* estimates $|\Delta_N|\le(m+1)|P_N|+\Lambda_m(N)+m$ and $\Lambda_m(N)\le m\,\mathrm{occ}_N((b-1)^m)+(m-1)$, with $\Lambda_m(N)$ counting positions $\le N$ in maximal runs of the infinite $A$ (purely finite combinatorics, good for `omega`/`decide` on bounded cases and a general induction); then Theorem 4.5 for normal $A$ using the project's normality predicate.
3. `BinaryImbalance.lean`: Lemma 3.2 (induction on words), Theorem 3.2(a)–(d); the proof that "no 00 and no 11 eventually" forces eventual periodicity.
4. `FlowIdentity.lean`: Lemma 3.1 and its use as a circulation-polytope bound (counts/N in $\ell^1$, pair probabilities in total variation).
5. `MomentFarkas.lean`: Theorem 3.3(a) is a one-line sum inequality; the certificate table for $b\in\{3,4,10\}$ is `norm_num` over `Finset.range b` with the rational polynomials above. Theorem 3.3(b) from limit points via compactness of the simplex.
6. `CarryTransducer.lean`: Lemma 2.3 (the recurrence, with the carry bound $m-1$ at phase $0$), the base-3 $m=2$ case by the hand proof (needs only $\varepsilon_j+\varepsilon_{j+1}\ne1\Rightarrow\varepsilon_j=\varepsilon_{j+1}$), and a generic checker `zero_entropy (G : Graph)` decidable by SCC edge counting. Define the *tail graph* over all phases of the forward orbit of $r$ and keep the strict-prefix reachability from $\rho_0=r$ as a separate (weaker) object, since the two differ (the $b=4$, $m=1$, $r=\tfrac12$ example); instantiate on the census graphs with `decide`.
7. `PowerRadixOffsets.lean`: Theorem 3.5(a),(c) (exact counting identity $C_w=\sum_jC_w^{(j)}$ with windows of $\lceil(j+L)/k\rceil$ $B$-digits, and the $(b-1)^k$ count).

Priorities for a single Lean sprint: (2), (3) and the base-3 case of (6): they are short, general, and block the most repeated informal arguments.

## 9. Reproducibility

```
python  scripts/phase46_a_alternative_sonnet.py
python -O scripts/phase46_a_alternative_sonnet.py
PYTHONUTF8=1 python scripts/portal.py check --strict
```

The script has zero runtime floats and no true division. Section S0 walks its own AST and rejects float/complex literals, `float()`, `/`, the `**` operator and the `pow` builtin (every power goes through `ipow`, which accepts nonnegative `int` exponents only, so a computed negative exponent cannot create a float), assert statements, forbidden imports, `eval`/`exec`-type calls, `format`, `round`, float conversion types in `%`-formats and f-string format specs (the literal specification text is parsed rather than matched by substring), and any second `open()`. S0 also runs the audit on small probe programs to confirm that each rule actually fires. The audit is script-local and is an *edit tripwire*, not a defence against deliberate evasion; it does not cover `fractions.py` internals, which only int/`Fraction` operands reach in this run. All checks go through `require()`, which raises `CheckFailure` (not `assert`), so `python` and `python -O` run the same checks; S0 also checks that `require(False, …)` actually raises. Every displayed decimal upper bound is rounded outward (`dec_hi`) and every lower bound down (`dec_lo`). Heavy parts: S7 (55,713 strings plus the long-word tests) and S9 (digit generation); total runtime about 60–75 s per run. Both interpreter modes exit 0 and print byte-identical output apart from the single line reporting the interpreter mode (about $4.7\cdot10^6$ individual `require()` calls).

**References and external inputs** (cited, to be rechecked against the primary sources before any promotion): [Parry 1964](https://doi.org/10.1090/S0002-9947-1964-0161372-1); [Furstenberg, Proposition III.1](https://math.ucsd.edu/~asalehig/F_Disjointness.pdf#page=36); [Adamczewski–Bugeaud, Theorem 1](https://annals.math.princeton.edu/2007/165-2/p04); [Ferenczi–Mauduit](https://doi.org/10.1006/jnth.1997.2175); [Bailey–Borwein–Crandall–Pomerance, Theorem 7.1](https://www.numdam.org/item/JTNB_2004__16_3_487_0.pdf#page=15); [Mahler](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/90925FC7965783036BF2428FE1039065/S000497270004243Xa.pdf/arithmetical-properties-of-the-digits-of-the-multiples-of-an-irrational-number.pdf); [Abram–Lagarias](https://arxiv.org/abs/1308.3133).

**Ledger of the R4 findings.** Critical: tail reachability (§2.3, Theorem 2.3, S4 tail graph and critical example); prefix run bound (Theorem 4.5, S8 exhaustive prefix tests); support-density threshold (Theorem 4.6(a), Counterexamples 4.7 and 4.7′, S8). Moderate: canonical expansions and Barrier 1.2 (§1); reducible subshifts (§2.1, S1); golden-mean frequencies and the word excluded for $K_{00}$ (§2.2, S1); Fourier scope (§2.2); difference and sum sets (§2.5, S3); phase components and numerical upper bounds (§2.4, S4, `dec_hi`); the measure and canonical realization in Theorem 3.3(c); arbitrary subfamilies of moments (§3.3, S6); long words in Theorem 3.5 (S7); the limit in Theorem 4.6(b) (S8); scope of the open questions (§0); strength of the checks in S0, S2, S6 and outward rounding of the displayed bounds. Minor: ball covering by closed cells and the count of pairs (§2.2, S2); the Fibonacci comparison and its all-$n$ proof (§2.2); total variation in Lemma 3.1 (S5); the magnitude of $R$ in 4.7; redundant counting in S7 and the pair counts quoted; the $2/5$ prefix minimum of 4.8 (S8); strict versus inclusive integer-log brackets (S1); coverage of $2\alpha$ in S9; the Lean recommendations of §8; and the references to priority.

This note changes no registry entry, benchmark, theorem index, Lean file, figure or README line. Cross-provider AI review is not independent human peer review; every `Paper proof` above awaits human refereeing, and every `External input` is cited from memory of the literature and should be rechecked against the primary sources before any promotion to a registered result.
