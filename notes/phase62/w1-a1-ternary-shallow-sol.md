# Phase 62 W1-A1 · Ternary shallow excursions

**Open.** Recurrence of ternary `1` in each of $\varphi$, $\sqrt5$, $\sqrt2$ and $\sqrt8$ remains open. **Paper proof.** Two near-doubling tests with a shared endpoint determine a bounded-gap avoiding tail up to a triadic translation of the specified root. The tests use a root-specific constant number of trits beyond their endpoint and apply at digit `2`, including when the Phase 61 positive exits are absent. They give a finite bound on the number of possible transcripts and also a rigidity result with variable lookahead when the gaps are unbounded.

**Kernel-verified (prior).** Full ternary alphabet recurrence for $\varphi$ is equivalent to `1` recurrence in both $\varphi$ and $\sqrt5$. The corresponding pair for $\sqrt2$ is $\sqrt2,\sqrt8$. As a **Paper proof**, GF-535 gives $2C_1(N;\varphi)+C_1(N-1;\sqrt5)\ge\log_2 N-O(1)$, where $C_1$ counts ternary ones in the indicated prefix. A lower count for a specified middle trit remains open. [Phase 56 equivalences](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L247) · [Phase 61 weighted count](../phase61/w1-w-wildcard-neon.md)

## 1. Primitive labels and finite-prefix counts

**Paper proof.** Write $f(X)=X^2+bX+c$, $D=b^2-4c$, and $\lambda=\sqrt D=2x+b$ for the larger root $x$. Use absolute cuts $Q_i=3^i$, $P_i=\lfloor Q_i x\rfloor$, $u_i=Q_i x-P_i$. The row for $\sqrt8$ uses the polynomial $X^2-8$.

| Root | $b$ | $c$ | $D$ | Upper bound $L$ for $\lambda$ | Prime support of $6D$ |
| --- | ---: | ---: | ---: | ---: | --- |
| $\varphi$ | −1 | −1 | 5 | $9/4$ | 2, 3, 5 |
| $\sqrt5$ | 0 | −5 | 20 | $9/2$ | 2, 3, 5 |
| $\sqrt2$ | 0 | −2 | 8 | $3$ | 2, 3 |
| $\sqrt8$ | 0 | −8 | 32 | $6$ | 2, 3 |

At an arbitrary cut $M$, set $Q=Q_M$ and $P=P_M$. The primitive monic polynomial of $u_M$ is

$$g_M(T)=T^2+(2P+bQ)T+(P^2+bPQ+cQ^2)=Q^2f((T+P)/Q).$$

It is irreducible because its discriminant $DQ^2$ is nonsquare. A visit at cut $i\ge M$ to the right third supplies the trit `2` at position $e=i+1$. With $h=3^{e-M}$ and $v=P_e-hP$, both $v$ and $p=P_e$ are $2\bmod3$. Thus $\gcd(v,h)=\gcd(p,3^e)=1$. Its signed label is $-F_e$, where

$$F_i=-Q_i^2f(P_i/Q_i)=u_i(\lambda Q_i-u_i)>0,\qquad
G_i=Q_i^2f((P_i+1)/Q_i)=(1-u_i)(\lambda Q_i+1-u_i)>0.$$

In particular $h^2g_M(v/h)=-F_e$, $2v+(2P+bQ)h=2p+b3^e$, and

$$(2p+b3^e)^2-D3^{2e}=-4F_e.$$

The completed square retains the absolute exponent $e=M+(e-M)$ and the primitive pair. At such visits $F_e\equiv2\bmod3$. In the following table $p=P_e$.

| Root | $v_2(F_e)$ | $v_5(F_e)$ |
| --- | --- | --- |
| $\varphi$ | 0 | 1 if $5\mid 2p-3^e$, otherwise 0 |
| $\sqrt5$ | 2 if $p$ is odd, otherwise 0 | 1 if $5\mid p$, otherwise 0 |
| $\sqrt2$ | 1 if $p$ is even, otherwise 0 | 0 |
| $\sqrt8$ | 0 if $p$ is odd, 2 if $p\equiv2\bmod4$, 3 if $4\mid p$ | 0 |

For $\varphi$, reduction of $f$ modulo 2 gives $p^2+p+1$, and the completed square gives the 5-valuation. For the other three polynomials use $F_e=-c3^{2e}-p^2$, reducing modulo 8 or 16 for the 2-valuation. For $\sqrt2,\sqrt8$, neither 2 nor 3 is a square modulo 5. More generally, an odd prime $\ell\nmid 3D$ dividing $F_e$ requires $D$ to be a square modulo $\ell$ by the completed square. Thus the smaller prime set for the Pell pair gives explicit exclusions even in the right-hand norm. The set of possible prime divisors of the right-hand side is still allowed to vary.

**Paper proof.** A middle-free finite prefix after $M$ ending at position $N$ has an initial zero run and pieces $20^k$, one per visit, including $k=0$. Label the last piece terminal even if it ends in `2`. A piece whose `2` is at position $e$ has $0<u_e<3^{-k}$, with the sharper $2/3^{k+1}<u_e<3^{-k}$ when the next `2` is seen in the prefix. Irrationality excludes all endpoints. For $g_q(s)=\lambda s-s^2/q$, these intervals give

$$0<F_e/Q_e<g_{Q_e}(3^{-k}),\qquad
g_{Q_e}(2/3^{k+1})<F_e/Q_e\quad\text{on a completed piece}.$$

The function $g_q$ is increasing on $[0,1]$. Across the $k$ zeros, $F_{e+k}=3^{2k}F_e$, so $3^kF_e<\lambda3^e$. The same estimates hold at the initial cut $M$ for its initial zero run. In particular each piece has $k\le e+1$. If there are $s$ right visits, the first position $e_1$ is at most $2M+2$, consecutive visits satisfy $e_{j+1}\le 2e_j+2$, and $N\le 2e_s+1$ when $s>0$. Hence $N+3\le 2^{s+1}(M+2)$, including $s=0$.

There is also a bound on positive-length pieces. Across a run of $k$ twos from cut $i$, $G_{i+k}=3^{2k}G_i$ by scaling $1-u_i$. Since $1\le G_i$ and $G_{i+k}<\lambda3^{i+k}+1$, this gives $k\le i+1$. Each of the $R$ maximal runs of either digit, including a truncated run, therefore takes $i+1$ to at most $2(i+1)$. If $J$ counts `20` transitions inside the prefix, $R\le2J+2$, and

$$N+1\le 2^R(M+1)\le2^{2J+2}(M+1).$$

These bounds cover prefixes with few right visits or few positive-length pieces. They leave arbitrarily many short pieces available. They also leave open the case of few **Phase 61 positive exits**, which are special cuts and are distinct from positive-length pieces. The finite-prefix accounting uses the decomposition in Gilson v3 §6, with the signed and primitive labels above. [Gilson v3, §§5–6](https://arxiv.org/html/2601.11799v3#S5)

**External input.** For every fixed $U\ge1$, there are only finitely many absolute positions $e$ of primitive labels $1\le F_e\le U$. To obtain this from the classical $S$-unit theorem, put $z=2p+b3^e+\lambda3^e$, $z'=2p+b3^e-\lambda3^e$. The quotients $z'/z$ and $2\lambda3^e/z$ are $S$-units summing to 1, with $S$ over the rational primes dividing $6D\prod_{1\le j\le U}j$, together with the archimedean places. At a prime over 3, the normalized valuation of the second quotient is $e$. Indeed 3 is unramified in both quadratic fields, $2\lambda$ is a unit there and $z\equiv2p\ne0$ in the residue field. This recovers the exponent from the quotient and prevents the rational scaling loss identified by Gilson. For example, $k\ge e-C$ puts $F_e<\lambda3^C$ for fixed $C\ge0$. This finiteness statement handles that deep range, while short pieces can have $F_e$ of order $3^e$. Gilson v3 withdraws the earlier general exit and separation estimates. [Gilson v3, revision notice](https://arxiv.org/html/2601.11799v3#S1) · [Classical finiteness theorem, Evertse](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/bf01393743.pdf#page=1)

## 2. Two tests at a shared endpoint

**Paper proof.** At cuts $m<n\le2m$, put $A=3^{2m-n}$, $B=3^{n-m}$, $w=P_n-BP_m$, and $r=P_m^2\bmod A$ as a least residue. Then $Q_m=AB$, $Q_n=AB^2$, $B u_m=w+u_n$, and

$$F_n=B^2F_m-B(2P_m+bQ_m)w-w^2,$$
$$F_m/A-\lambda w=\lambda u_n-u_m^2/A
 =F_n/Q_n+u_n^2/Q_n-u_m^2/A.$$

Since $F_m\equiv-r\bmod A$, a phase enclosure $u_i\in[l_i,h_i]$ at each cut gives the arc

$$\lambda w+r/A\pmod1\ \in\ [-\lambda h_n+l_m^2/A,\,-\lambda l_n+h_m^2/A]\pmod1.$$

This labels pairs of shallow pieces at their post-`2` cuts, including a terminal truncated piece, by the preceding norm intervals. Cuts at other offsets within a piece use the corresponding fractional phase. For $\varphi$ with both phase-61 positive labels $F_i/Q_i\in(1/6,5/24)$, one has $u_m<1/10$ for $m\ge4$ by monotonicity of $g_{Q_m}$. Also $u_n/B\le u_m$. Consequently the signed expression $F_m/A-\lambda w$ lies in $(1/6-1/(100A),5/24)$. This recovers $(19/24,5/6+1/(100A))$ for the fractional part and $F_m=\lfloor\lambda w\rfloor+1$ for $n=2m$. These positive labels require two initial zeros since $u_i<1/10$. [Phase 61 positive labels and original two-cut test](../phase61/w2-ex-phiquad-bdh-astra.md#2-a-restriction-on-the-word-between-positive-exits)

For the new tests, let $y$ be a candidate real and use its floors $P_i(y)$ and phases $u_i(y)$ in $w,r$ and all ensuing expressions. For $K\ge1$ use $a_i=3^{-K}\lfloor3^K u_i(y)\rfloor$. At a pair $(m,n)$ require

$$\left\|\lambda(w+a_n)+\frac{r-a_m^2}{A}\right\|<L3^{-K}, \tag{T}$$

where $\|\cdot\|$ is distance to the nearest integer and $L$ is in the table. The test uses only floors through $n+K$. To see its arithmetic content, let $R_{m,n}$ be the expression inside the distance with $u_i(y)$ in place of $a_i$, and put $e_y=y-x$. Direct expansion yields

$$R_{m,n}\equiv Q_n(b e_y-e_y^2)+2e_y B P_m(y)\pmod1. \tag{1}$$

Indeed $R_{m,n}\equiv \lambda B u_m+(P_m(y)^2-u_m^2)/A\pmod1$. Expanding gives $Q_n(\lambda y-y^2)+B(2y-\lambda)P_m(y)$. Substitution of $y=x+e_y$ uses $\lambda x-x^2=-c$ and $2x-\lambda=-b$. For $y=x$, (1) vanishes modulo 1. The difference between the rounded and exact expressions is between $-\lambda3^{-K}$ and $2\cdot3^{-K}/A$, which proves (T) for $x$.

Use the two pairs $(m,2m),(m+1,2m)$ for $m\ge2$. At $m=1$ the second pair has equal cuts and the same definitions and expansion apply with $B=1,w=0$. The denominator factors $A$ are 1 and 9. If the trit at position $m+1$ of $y$ is `2`, the difference of (1) for these pairs is congruent to $4\cdot3^{m-1}e_y$. When subtracting the rounded expressions, the error from $u_{2m}(y)$ cancels, and the difference of the two earlier-square errors has absolute value less than $2\cdot3^{-K}$. Passing both tests thus gives

$$\left\|4\cdot3^{m-1}e_y\right\|<\eta,\qquad \eta=(2L+2)3^{-K}. \tag{2}$$

This checkpoint uses a single `2` and applies even when there are no positive Phase 61 exits. It selects a coordinate through $\lambda$, which comes from the named root's discriminant, and $w,r$, which use the floors of that candidate. The paired digit identity counts switches without specifying their locations.

**Conditional (prior).** The Phase 61 odd-wide cycle reads rotations of `0022`. Cofinal genuine visits to its refined forcing region, of phase length exceeding $583816/10^6$, suffice for full recurrence of $\varphi$. Cofinality remains open. The shared-endpoint tests below also apply off that region. [Phase 61 forcing region](../phase61/w2-ex-phiquad-bdh-astra.md#1-what-the-189-missed-exits-contain)

## 3. Rigidity, finite counting and controls

**Paper proof.** Suppose an infinite candidate tail has infinitely many twos and gaps at most $H$ between consecutive twos, where $H\ge1$. Let $m_0<m_1<\cdots$ be the cuts immediately before those twos, starting in the tail with $m_0\ge1$. Choose $K$ so that $(2L+2)(3^H+1)<3^K$ and $32L<3^K$. If both tests pass at every $m_j$, then $y-x\in\mathbb Z[1/3]$. Conversely any triadic translate of $x$ passes at all sufficiently late checkpoints by (1) and the same rounding estimate.

For the forward implication let $s_j$ be the signed nearest-integer remainder in (2). If $g=m_{j+1}-m_j$, then $3^g s_j-s_{j+1}$ is integral with absolute value less than $(3^H+1)\eta<1$. Thus $s_{j+1}=3^g s_j$. Boundedness at all later checkpoints forces $s_0=0$, giving $e_y=a/(4\cdot3^{m_0-1})$ for an integer $a$. At a sufficiently late checkpoint, (1) for $(m,2m)$ has denominator dividing 16 because $3^m$ clears the powers of 3. Passing (T) forces its distance to an integer to be less than $2L3^{-K}<1/16$, hence zero. If $v_2(a)<2$ then $-Q_{2m} e_y^2$ has strictly more powers of 2 in its reduced denominator than either $Q_{2m} b e_y$ or $2e_y 3^m P_m(y)$, so the sum is nonintegral. Therefore $4\mid a$. In particular the translate has the same trits as $x$ after cut $m_0-1$.

For unbounded gaps, use $K_j=\max(5,3+\max(g_{j-1},g_j))$ at checkpoint $m_j$, with $g_{-1}=0$. The new thresholds satisfy $3^{g_j}\eta_j+\eta_{j+1}<1$ since $2L+2\le14$, $g_j\ge1$, and $K_j,K_{j+1}\ge g_j+3$. Also $2L3^{-K_j}<1/16$. The same proof gives triadic rigidity. This version reads farther for longer zero runs. Both versions work for any number of positive Phase 61 exits, including finitely many or none. In particular, every off-coset model with an infinite bounded-gap itinerary fails arbitrarily late tests. The only model in the coset that can extend a fixed genuine prefix through $m_0+1$ and pass from $m_0$ onward is $x$ itself.

**Paper proof (finite count).** If both tests pass at successive checkpoints from $m_0$ through $m_j$ with gaps at most $H$, then for an integer $a$

$$\left|y-x-\frac{a}{4\cdot3^{m_0-1}}\right|<\frac{\eta}{4\cdot 3^{m_j-1}}. \tag{3}$$

This follows by the same no-wrap multiplication over a finite string. If the prefix is fixed through $m_0+1$, the admissible values of $4\cdot3^{m_0-1}(y-x)$ lie in an interval of length $4/9$. The intervals within $\eta$ of distinct integers are separated by at least $1-2\eta>1/2$. Therefore only one integer $a$ can occur. If the prefix through $m_0+1$ is genuine, it is $a=0$ by the distance to $x$. In any fixed prefix cylinder through $m_0+1$, consider $N$-trit words with only outer trits after that prefix. Let $J=\lfloor(N-K)/2\rfloor$. Require zero runs of length at most $H-1$ through trit $J+1$, including the terminal truncated run there, and both tests passing through checkpoint $J$. For $J\ge m_0+H-1$, the last checkpoint satisfies $m_j\ge J-H+1$. With $j_*=J-H+1$, (3) puts all survivors in a single interval of length at most $(3\eta/2)3^{-j_*}<3^{-j_*}$. It intersects at most two depth-$j_*$ prefix cells. Thus at most $2\cdot2^{N-j_*}$ such transcripts survive for the fixed starting prefix. A bound on the number of pieces on the genuine orbit remains open.

**Finite certificate.** For each row below the genuine prefix through position $M+1$ ends in `2`, the next genuine digit is `1`, and the experiment grafts a concatenation of `02` and `22` at position $M+2$. Use infinitely many `02` blocks so the graft is its greedy expansion. Every graft is middle-free, has bounded zero gaps and no `00` after the graft, and in the $\varphi$ phase model it has no positive Phase 61 exit from cut $M$ onward. The complete family fails a rounded test by the indicated horizon. All grafts share the genuine prefix through $M+1$. Hence if the tests at the `2` checkpoints through $M+4$ passed, (3) with $a=0$ and a checkpoint at $M+4$ would put the graft within $\eta/(4\cdot3^{M+3})$ of $x$. The exact genuine distance from either boundary of its next middle third exceeds this radius. The checker independently enumerates every distinct graft prefix through the horizon and certifies a rejection.

| Root | $M$ | $K$ | Last trit read | Rejected graft prefixes |
| --- | ---: | ---: | ---: | ---: |
| $\varphi$ | 1 | 4 | 14 | 64/64 |
| $\sqrt5$ | 8 | 5 | 29 | 1,024/1,024 |
| $\sqrt2$ | 7 | 5 | 27 | 1,024/1,024 |
| $\sqrt8$ | 10 | 5 | 33 | 2,048/2,048 |

The difference between the two shallow cases is observable. In Phase 61's `02002`/`00202` block model many labeled positive exits are available. Section 3 rejects every off-coset tail of that model, including any exception to the previous probability-one rejection, when the tests on all `2` visits are imposed. In the zero-positive graft model the positive-only rotation test is vacuous. Here the same new tests reject the entire graft family. These are restrictions on the placement of short pieces, with all bounds proved independently of the finite census.

## 4. Wave II adversarial handoff

**Open.** Try to build a shallow avoiding tail that survives every theorem above. Start from an arbitrary genuine cut $M$, keep complete and terminal pieces distinct, and impose both tests at every `2` checkpoint. Use the variable lookahead if the gaps grow. If extending a genuine prefix through the first checkpoint trit, (3) forces the surviving branch to agree with the named root to increasing precision. The first missing implication is that this **locked branch cannot stay in the outer thirds indefinitely**. Equivalently, one must show that every fixed genuine starting cut has a finite outer-only prefix bound. The finite transcript count still permits one infinite compatible branch for that cut. In the few-positive-exit case the lock survives but provides no lower count of positive exits or direct middle trit. A proof of recurrence must constrain the actual surviving branch, for instance by finding an incompatibility among its primitive signed norms and placements. Fixed prime support of $6D$ only controls the bounded-norm range described above. The comparison with $\sqrt2,\sqrt8$ sharpens that arithmetic but leaves the same implication open for both roots.

## Exact replay

**Finite certificate.** The checker uses integers, rational coefficients and exact comparisons in a real quadratic field. It checks the four polynomials and all cuts through 512, the middle-free pieces from starting cuts before 512, two-cut transports, the Phase 61 exact-doubling witnesses, shared-endpoint identities, triadic and quarter-triadic translations, rational no-wrap controls and the exhaustive graft prefixes. An AST audit excludes implicit division, inexact numeric literals and constructors, dynamic evaluation and optimization-sensitive assertions. Finite scan counts concern the stated horizons. [Standalone checker](../../scripts/phase62_w1_a1_ternary_shallow_sol.py)

```sh
python -I -B scripts/phase62_w1_a1_ternary_shallow_sol.py
python -I -B -O scripts/phase62_w1_a1_ternary_shallow_sol.py
```

Windows CPython 3.13.13 ran each command twice. All four processes exited 0 with empty stderr and byte-identical stdout. The note, checker and stdout each contain zero CR bytes.

- Note SHA-256 `bb65567c0f8901adb1f76a688553c37149886ab74396f36124e57117981f3b09`
- Checker SHA-256 `926e30c508fa0d7b4bcf233d389ec67f3bc97583faae3556d7f1d6a113e4fb57` (16,399 bytes)
- Stdout SHA-256 `715891ce4ec246e690a112f6544387e16f5d69af42c758508b4bce063b460d84` (692 bytes)
- Stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (0 bytes)

The note's canonical digest replaces the 64 hex digits on the `Note SHA-256` line with zeros before hashing. This permits the digest to be stored inside the note. The checker and stdout digests are over their raw bytes. Cross-model review is not independent human peer review.
