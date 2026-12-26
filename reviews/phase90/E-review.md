# Phase 90 E · Independent referee report

**REVISE.** For the increasing decimal primes, fix integers $d\ge1$, $(d,10)=1$, $h\ge0$ with $10^{h+1}>9d$, and a fixed window length $r\ge1$. The signed reduction works. At sufficiently late cuts the specified relaxed data permit a common passing rational on the last $r$ grids. The proof of failure on the *last* grid misses a modulus change. Theorem A is false at its allowed initial cut, and the asserted exclusion of all bounded-window arguments exceeds the result.

I audited commit `f531778a6386c66fc1c64ba7cb40f43aa1fa4c8f` (tree `43d03ddbec402e040897f5f3658e2c61ffafa98d`) in a clean checkout. References below are to the pinned [note](../../notes/phase90/Natural/README.md), [checker](../../notes/phase90/Natural/check.py) and [fixture](../../notes/phase90/Natural/expected.txt). I used [dispatch E](../../docs/phase90-dispatch.md#e--reciprocal-primes-one-bounded-attempt-on-the-final-residues) and [GF-643](../../notes/phase89/Natural/README.md) as the contract. This is an independent agent audit. Cross-model review is not independent human peer review.

## Blockers

### B1. Theorem A fails at the anchor and overstates its converse (112–121, 169–170)

Take $d=1,h=0,i_0=6,M=5,K=1$. Here $S_6=8$, $\widehat m_6=5$, $D_6=3003$ and $I_6=160831031000$. Then

$$
y_6(x)=3003-160831031=-160828028,\qquad z_6(x)=10y_6(x).
$$

Thus $v_2(z_6(x))=3$, whereas the claimed value is $1$. Congruence modulo $10^0$ forces no unit. Also, $k_{i_0}\ge h+1$ is absent. With the same $d,i_0$, take $M=0,K=0,h=2$. Then $z_6(x)=-160831031/10$ is nonintegral. Finally the recursion **into** $i_0$ may have $p_{i_0}\mid d$. For $d=13,i_0=6,M=0,K=0$, the asserted right side for $y_6$ is $13y_6$, since $L_6=L_5$ and the new summand uses $L_5/13$. Even the predecessor may precede the domain of definition.

Require integer $M\ge0$, $\widehat m_{i_0}>M$, $k_{i_0}\ge h+1$, and start the transitions at $i>i_0$. Then $\widehat N_i$ is a unit at 2 and 5 by Proposition 1, and at each prime in $M_i$ by the initialized denominator. This proves the listed congruences and valuations for the **unreduced** pullbacks. Their zero carries are algebraic differences of coordinates for one $x$. They need not satisfy the floor selection for the true least residues.

On the true sequence, zero carries for **all** $i>i_0$ are equivalent to $U\in\mathcal G_{i_0}$ under the stated late-grid conventions. Infinitely many nonzero carries are equivalent to $U\notin\bigcup_{j\ge i_0}\mathcal G_j$. A rational with an additional decimal place can join a later grid. The fixed-anchor negation in the consequence and table loses this quantifier. Also $K_i/10^{S_{i-1}}=(d/10^h)x_i$ always converges. Only eventual constancy is at issue.

### B2. Theorem C(6) does not follow from the upper complement (155–163)

For $m=m_{i-r+1}$ the proof rejects $E'=e+10^R w'$ on the coarse grid, with modulus $M_i10^R$. The final test uses $E'\bmod(M_i10^{\ell_i})$. Reduction can return a point to the open window.

An exact witness uses the note's $i=26,r=2,d=1,h=0$, $G=583573$, $m=44$, $R=5$, $\ell_i=3$, $e=0$. Take $\alpha=76036$ in the stated shift, equivalently $t=5836$ in the checker's lift numbering. Direct rational summation gives

$$
\begin{aligned}
L_i=M_i&=23286236435849736090006331688050736307,\\
E'&=23290230059009667929373131500911488600000,\\
E'\bmod(1000M_i)&=3993623159931839366799812860752293000 .
\end{aligned}
$$

Here $\gcd(E',G)=1$ and $L_i<E'<10^5 M_i$, yet the last remainder is strictly between $L_i/10$ and $L_i$. This refutes the selection argument, not the existence of a failing shift.

A local repair is to choose the failing lift in **$L_i<E'<2L_i$**. In units of the progression step $10^R B$ this interval has length $L_i/(10^R B)=10\Lambda/9$. It fits before both moduli at late cuts, since $10^R\ge10^{\ell_i}>9d$. The same counting proof now gives a unit lift without wraparound. For the hatted variant use the last exponent $2k_i-1$, take $i$ sufficiently late that $10^{2k_i-1}>2d$, and require $r+3$ consecutive lifts for $r+2$ omitted primes. Alternatively weaken (6) to failure of the simultaneous chain. The checker independently tests the final miss for its eight selected failing shifts.

## Major findings

### M1. The obstruction concerns a specified relaxation (3, 108, 121, 147–172, 191–193)

The quantifiers are $\forall d,h,r\ \exists i_*\ \forall i\ge i_*\ \exists\delta_{\rm pass},\delta_{\rm fail}$. The shifts may change with the cut. They preserve the listed heads, residues outside $G$, and specified decimal residues. They need not come from the initialized prefix or agree on overlapping windows. The first slot need not retain maximal clearing in the ordinary construction. For instance at the same crossing the passing lift $t=0,\alpha=81872$ changes $N_{25}$ by $800\bmod1000$ while preserving it modulo $100$. Even in the hatted construction one cannot claim arbitrary higher decimal residues.

Limit the conclusion to tests valid for **every completion of these retained data**. Neither A nor C precludes using another invariant of the true prefix, the unique fully initialized CRT representative, or consistency across moving windows. The claim that every local method fails and only a particular global estimate could work is unproved. The $y_i<D_{i-2}$ comparison at $d=1$ crossings is conditional on a hatted hit. At 101 the true $y_i$ already exceeds $D_{i-2}$. Likewise $v_2(z_i)=v_5(z_i)=k_i-1-h$ is an eventual necessary condition under a permanent chain, not an identity for arbitrary true least representatives.

### M2. Missing ranges and height in the recursions (60–104)

Proposition 2(4) needs $i\ge6$ so that the first cleared index is at least 4. At $i=5,d=1,h=0$ its printed hypotheses hold but $10\nmid I_3$. Keep $i\ge5$ for the hatted recursion and the two-slot simplification using the previous cleared numerator. Under the latter hypotheses the first term of $N_i$ disappears modulo $10^{k_i+k_{i-1}+h}$. At a crossing this exponent is $2k_i-1+h$, so vanishing requires **$h=0$**. The admissible $d=1,h=1,i=26$ gives $e_{26,2}=300000$ modulo $10^6$. The minimal-height convention in the checker cannot test this case.

### M3. The certificate overstates executed coverage (176–189 and checker 1–19)

Both modes reproduce the finite counts. They do not exercise all branches named in the note. A separate in-memory line trace found zero visits to 233 (true adjacent cleared hits) and 236–238 ($p_i\mid d$). For example $d=103,h=2$ would exercise the latter at 103. The adjacent hits for $14121$ occur below the clearing threshold. The script checks their presence but never compares those two points with each other. The two-step assertion is for $z$ only, and the pullback loop never computes $z(x)$ or tests its valuations. Narrow the coverage claims or add explicit controls, including B1 and B2.

## Checks of the remaining proof

| Obligation | Assessment |
| --- | --- |
| Signed endpoints and compatibility (7–27) | **Passed.** The strict first head deficit survives telescoping. Substituting both closed tail endpoints gives strict nesting. Multiplying the grid point by $L_i10^{S_i}$ gives $M_i10^{\ell_i}K$, hence the negative residue and $L_i<10E<10L_i$ even for negative $m_i$. Equality at the top fails. The lower endpoint is nonintegral. The finer adjacent spacing exceeds the previous width. |
| Initialization and clearing (31–46) | **Passed with minor correction below.** The lone denominator term is a unit at each off-base prime. Clearing 2 and 5 gives $I_1,\ldots,I_5=5,160,1606,112450,123716000$. The valuation pairs agree. Bertrand's bound gives $\Delta_i\in\{0,1\}$, so the old term vanishes modulo $10^{2k_i}$ from 6 onward. Successive position exponents decrease by $2k_j-k_{j+1}\ge0$, with a strict drop from 3 to 4, which also clears both base primes. |
| Exact denominator (48–56) | **Passed with qualification.** Eventual compatibility gives $U=x_i$ on the permanent tail, where $d_0=d/\gcd(d,K_i)$. Mere stabilization of $\gcd(D_i,d)$ does not identify an isolated hit with $U$. One power of each off-base prime is removed in the class test, as in [Phase 87 §5](../../notes/phase87/Natural/Arcs.md) and [Phase 88 §1](../../notes/phase88/Natural/Avoidance.md). Thus the fiber is $q\,\mathrm{rad}(q)s$ for squarefree $s$ coprime to $10q$. Termination tests only $d_0=1$. |
| One and two steps (60–104) | **Passed on corrected ranges.** In $M_iK_i=N_i/10^{\ell_i}+z_i$ the old term scales by $p_i10^{k_{i-1}}$, even at crossings. Subtraction gives the negative head and positive $M_iC_i$, with $C_i=-\lfloor\widetilde z_i/M_i\rfloor$. When $p_i\mid d$ the multiplier loses $p_i$ and the head uses $L_{i-1}/p_i$. Iteration gives both printed head exponents and $M_i(10^{k_{i-1}}C_{i-1}+C_i)$. The hatted exponent is $2k_{i-1}-k_i$. The grid inclusions and divisibility test follow by rescaling the unique hit. |
| Final residues (125–143) | **Passed as a one-cut deletion control.** The progression step in $E$ is $10^R M_i/G_s$. Its open width gives the printed $\Lambda$. Each omitted prime forbids one class of the lift index since the step is a unit there. With $e\ne0$ the unit test must use $E$. Two deletions give both outcomes eventually for one ordinary slot, at most one passing lift for two slots, and a bounded hatted width which need not be below one. Three restore both outcomes eventually for the latter two tests. A zero count rejects even with the final residues deleted. It uses the older residues and tighter grid, without a new infinite estimate on the last pair. |
| Preceding omissions (149–163) | **Passed for the common hit and stated congruences.** $G\mid D_{i-r}$ and $(G,10d)=1$ give the claimed integral shift and a bijection on lifts via $-\alpha d$. At omitted primes the old numerator propagates by units both ways. All later terms vanish there. Thus the denominator condition extends to all $j\ge i-r$. Differences preserve the heads. Nesting and grid inclusion transport one coarse hit to all $r$ slots. For fixed $r$ the displayed growth bounds suffice, including crossings. For hatted grids enlarge the prime range by one and use $\widehat m_j-\widehat m_{j-1}=2k_{j-1}-k_j\ge0$. Failure needs B2. |

## Minor findings

- At 17 the tail recursion starts at $i=1$. At 60 define $\delta_i=1/(d10^{m_i})$. At 46 the individual old-term valuation equality starts at 7, since the already computed pair at 6 is $(7,5)$.
- At 76 the sharper bound is sufficient. Necessity for every $d>10^h$ does not follow. For $d=11,h=1,k_i=3$ even the coarse sum $0.99+0.0011$ is below 1. The control at $k_i=1$ lies outside Proposition 2's range.
- At 141–143 remove “generically zero” absent a distribution statement. Use the prime number theorem explicitly for the crossing asymptotic and the eventual $d\le11$ bound. The $d=1$ strict crossing bound already follows from the lengths. At 193 the interval shrinks relative to $M_i$, not in absolute $y$ units.

## Finite certificate and implementation audit

I ran these commands locally from the package directory on Windows AMD64, CPython 3.13.13, capturing both streams in memory. No external action or separate run files were used.

~~~sh
python -I -B check.py
python -I -B -O check.py
~~~

Both completed with exit 0, empty stderr and identical 779-byte CRLF stdout (about 0.17 and 0.16 seconds). Replacing only CRLF with LF gave the exact 770-byte fixture in both cases. The native bytes differ from the LF pin. SHA-256 values follow.

| Object | SHA-256 |
| --- | --- |
| Checker before and after | `fb4af54bbbe81603ffccb6808b438763cc5eb0cb5d3991ababc8bea1f4b4dffe` |
| Native stdout, both | `424fd12b525be267acaeafc06d639e546bb6af2da6729a3cdbf7473a732165e0` |
| Fixture before and after, normalized outputs | `11b040e001d6b60ce93f2e60b55014efe688982636580167fd1fe8ca94818894` |

| Checker lines | Implementation and actual coverage |
| --- | --- |
| 22–93 | Zero AST assertions. Explicit exceptions survive optimization. Sieve and trial division agree through 349. Valuations, radical, least height, signed inequalities and strict floor-plus-one lattice search use exact arithmetic. |
| 94–154 | All 70 rational sums agree with initialized carries and denominators. Both nesting inequalities run 69 times, skipping the initial comparison to $A_0$. Early valuations and subsequent leading residues are checked. |
| 156–256 | 700 signed/lattice comparisons, 511 cleared and hatted checks, 196 CRT reconstructions (cap $i\le35$), 502 ordinary-prime one-step pairs and 493 two-step $z$ checks. See M3. Hatted checks for $d=1$ begin at 4. |
| 259–303 | Finite fiber examples and three anchored rationals check reduced denominators. One fixed $K=1234567891$, $M=10$, three $d$ values and indices 20–31 give 36 pullback comparisons and 33 $y$ transitions, all after strict clearing. |
| 306–359 | Complete two-prime loops at 101 give $9/9591$ and $0/9600$ pass/fail counts, each totaling $96\cdot100$. The hatted three-prime interval gives eight passes and the stated witnesses. The floor upper bound works because $10\nmid D$. |
| 361–507 | Strict integer bounds, progression clipping, the shifted unit test, inverse sign and preceding-prime ranges are correct for the fixtures. All passing indices are counted, but only the first passing and one failing shift per case are expanded. The closed formula at 386–389 also needs $p_i\nmid d$ if reused. The separate 193 loops count passing lifts only. |
| 510–586 | Endpoint, insufficient height and carry-corruption controls execute. The unit example distinguishes the two predicates at one prime, without claiming a retained-class witness. Some text is literal, including the intra-class nonzero flag. I checked it independently. The success labels do not certify universal statements. |

For an independent enumeration I summed the rational heads directly. For a shift $\alpha/(G10^m)$ enumerate integers $b$ strictly in $Gd10^m A_i$, set $\alpha=-b d^{-1}\bmod G$, and require $G$ to divide the reduced denominator of the shifted partial sum. This follows from $b=GK-d\alpha$. I checked the resulting rational $(b+d\alpha)/(Gd10^m)$ at every slot of every passing C example. This avoids the checker's $w$ reconstruction. The passing counts at 101 were $9,0,8$ for B. At 193 the adjacent counts changed from five zeros to $(6,2,4,6,7)$ in the printed order. The C counts were $6$, $(5,2,4,4,6)$, $6$ and $36$. Direct grid checks also confirmed the 70-slot $d=1$ misses, the 331 hit and 337 miss for 77, and one identical rational at 97 and 101 followed by a miss at 103 for 14121.

## Exact stopping point

**Open.** For $d=1$ already, one needs arbitrarily late failures of the actual initialized test. For irrationality the required assertion is

$$
\forall d\ge1,\ (d,10)=1,\quad \forall n\ \exists i\ge n:
\quad E_i=(-N_i)\bmod(M_i10^{k_i+h})\notin(L_i/10,L_i),
$$

with any one admissible fixed height for each $d$. I found no such exclusion for 1 or for an infinite family of fixed denominators. The finite failures, conditional restrictions and cut-dependent shifts do not supply it. The package uses increasing primes throughout the initialized test. No permutation or free phase settles it. The commit leaves [BC-48](../../docs/benchmarks/classical-constants.toml#L1216), the Copeland–Erdős concatenation, unchanged. Recheck B1, B2, the nonminimal-height crossing and the unvisited branches before accepting the scoped paper result.
