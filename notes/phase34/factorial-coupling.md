# Strictly internal factorial pairs across two radices

**Paper proof.** Fix an integer radix $b\ge2$ and an integer $r\ge2$. In each radix $\beta$ use its original factorial schedule for $e$. Write $I_\beta(N)$ for the number of unequal adjacent rational digits through place $N$ whose two positions lie in the same original stage block. Then

~~~math
 I_b(N)+I_{b^r}(\lfloor N/r\rfloor)\ \ge\ \log_2 N-O_{b,r}(1).
~~~

In particular, at least one of $b$ and $b^r$ has a fixed unequal word of length two occurring infinitely often strictly within its original blocks. The proof uses the same factorial truncation in the two radices at different endpoints. The estimate leaves open which radix supplies the pairs and whether the source in a prescribed radix can be eventually zero.

## The two original schedules

Put $S_m=U_m/m!=\sum_{j=0}^m1/j!$, $U_{m+1}=(m+1)U_m+1$, and $T_m=e-S_m$. The strict upper bound is $u_m=(m+2)/((m+1)^2m!)$. In radix $\beta$, stage $m$ supplies positions $K_{m-1}^{(\beta)}+1,\ldots,K_m^{(\beta)}$, where $K_m^{(\beta)}=\lfloor-\log_\beta u_m\rfloor-1$. In the proof write $K_m=K_m^{(b)}$, $G_m=K_m-K_{m-1}$ and $J_m=rK_m^{(b^r)}$. For all sufficiently late stages,

~~~math
 G_m=\log_b(m+1)+O_b(1),\qquad
 b^{-3}<b^{K_m}T_m<1/b.
~~~

The lower endpoint bound follows from $b^{-2}<b^{K_m}u_m$ and $T_m/u_m\to1$. All blocks and digit comparisons below are late enough for these estimates and for the block lengths to exceed the fixed constants in the argument. [GF-90 frontier and carry proof](../phase30/pi-factorial-algebraic.md#3-factorial-insertions-and-correction-suffixes-for-e)

Set $t_m=K_m+1$. Taking the floor first in radix $b$ gives the exact relation

~~~math
 \rho_m=K_m-J_m=r-1+(t_m\bmod r).
~~~

A radix-$b^r$ digit corresponds to $r$ base-$b$ digits aligned from the radix point. Stage $m$ in radix $b^r$ therefore reads the digits of $S_m$ on $(J_{m-1},J_m]$ in base-$b$ coordinates. This interval includes $K_{m-1}$ and contains a whole aligned group of $r$ digits to the right of $K_{m-1}$ inside stage $m$ in radix $b$. Both facts follow from $r-1\le\rho_m\le2r-2$ and $G_m\to\infty$.

Mark stage $m$ if either original block is nonconstant. Consider two consecutive unmarked stages $m-1,m$, whose radix-$b$ digits are respectively constant $i_{m-1}$ and $i_m$. Since at least one whole radix-$b^r$ digit of stage $m$ consists of $r$ copies of $i_m$, every radix-$b^r$ digit in that block must have this reading. In particular the digit of $S_m$ at $K_{m-1}$ in radix $b$ is $i_m$.

The insertion at $K_{m-1}$ changes the prefix floor by $a\in\{0,1\}$ since $0<b^{K_{m-1}}(S_m-S_{m-1})<1/b$. If $a=0$, then $i_m=i_{m-1}$. If $a=1$, the new fractional part is less than $1/b$, so the first digit of stage $m$ in radix $b$ is zero. Its last digit before the stage was the digit $i_{m-1}$ incremented by one modulo $b$. It now equals $i_m=0$, so $i_{m-1}=b-1$. Thus the only change permitted between consecutive unmarked stages is $(b-1)\to0$.

Three consecutive unmarked stages cannot all have zero radix-$b$ blocks. To see this, suppose stages $m-1,m,m+1$ do. Each of their true blocks begins with at least three zeros, since the sole possible effect of adding one to its all-zero block integer is a final 1. The three following zeros force the true prefix carries at $K_{m-1}$ and $K_m$, by $b^{-3}<b^{K_j}T_j$. In particular the true digit at $K_m$ is 1. The phase of $e$ at $K_{m-1}$ is therefore at least $b^{K_{m-1}-K_m}$, exceeding $b^{K_{m-1}}T_m$. The prefix floor of $S_m$ at $K_{m-1}$ equals that of $e$ there. Consequently the insertion from $S_{m-1}$ to $S_m$ changes that prefix by one. This contradicts the rule for consecutive unmarked stages with $i_{m-1}=i_m=0$. [GF-104 block increments](../phase31/classical-innovation-frontiers.md#factorial-suffixes-and-the-rational-digits-of-e)

## Counting marked stages

An interval of unmarked stages has a single constant positive radix-$b$ symbol, when present, followed by at most two zero blocks. An interval consisting entirely of zero blocks has length at most two. For a positive symbol $i<b-1$, a full successor with the same symbol begins with $i$ in the true reading. Its preceding endpoint carry is zero. For $i=b-1$ the successor's true block is either entirely maximal or entirely zero. Its first three digits force the preceding endpoint carry to be zero or one respectively. In this case the adjacent true blocks have the same constant symbol. In both cases, discarding at most the final positive block leaves a constant true run.

Euler's explicit continued fraction gives an estimate slightly sharper than the irrationality exponent alone. Write $P_j/Q_j$ for the convergents of $e=[2;1,2,1,1,4,1,1,6,\ldots]$. Its partial quotients satisfy $a_{j+1}=O(j+1)$, while $Q_j$ grows at least as fast as the Fibonacci lower bound. The standard lower bound for convergent errors is $1/((a_{j+1}+2)Q_j^2)$. By Legendre's criterion, a reduced nonconvergent $p/q$ has error at least $1/(2q^2)$. Together these give $|e-p/q|\ge c/(q^2\log(2q))$ for an absolute $c>0$. If the true digits on $(a,t]$ are constant, extending that digit forever yields a rational of denominator at most $(b-1)b^a$ and error at most $b^{-t}$. Hence

~~~math
 t\le 2a+\log_b(a+1)+O_b(1).
~~~

[Euler's original memoir](https://scholarlycommons.pacific.edu/euler-works/71/) · [Cohn's integral proof and recurrence](https://arxiv.org/abs/math/0601660) · [Adamczewski's application to digit complexity](https://arxiv.org/abs/1205.0961)

There are infinitely many marked stages. An infinite unmarked tail would have a fixed positive symbol on the radix-$b$ blocks from some point on, since no zero tail of unmarked stages is possible. The preceding true-block comparison would give an eventually constant true expansion, contradicting irrationality. Let $u<v$ be the endpoints $K_m$ of successive marked stages. The intervening unmarked stages, with at most three blocks discarded at the end, give a constant true run starting at $u+1$. Including the marked block ending at $v$, the discarded length is $O_b(\log(v+2))$. If no constant run survives, the entire gap has this length. The run estimate gives $v\le2u+O_b(\log(v+2))$ and thus $v\le2u+O_b(\log(u+2))$. If $u_j$ denotes the $j$-th marked endpoint from a fixed late start, first bound $u_j$ geometrically using this inequality, so $\log(u_j+2)=O_{b,r}(j+1)$. Iterating again yields $u_j=O_{b,r}(2^j)$, since $\sum_{j\ge1}j/2^j$ converges.

Every marked stage with $K_m\le N$ contributes at least one pair to the displayed sum, because $J_m\le K_m$ and the witness lies inside a single original block in the contributing radix. Counting the marked endpoints through $N$ proves the bound. Finitely many mixed words are available in the two fixed radices. At least one occurs infinitely often, with no claim about its lower frequency. This argument also gives the following separate consequence. In the chain of radices $b,b^2,b^4,\ldots$, at most one source can have only finitely many strictly internal mixed pairs.

## What an eventual zero tail would force

**Conditional.** In the GF-121 scenario for radix $b$, the true expansion has exactly one digit 1 in each sufficiently late base-$b$ block, at $K_m$, and zeros elsewhere. The interval $(J_{m-1},J_m]$ contains exactly one such position, $K_{m-1}$. Its right-end phase is at least $b^{J_m-K_m}$, exceeding $b^{J_m}T_m$. Thus $S_m$ gives the true radix-$b^r$ block exactly. This block consists of zeros and a single nonzero digit in the first or second position, and it has at least one strictly internal mixed pair. In particular both $b$ and $b^r$ cannot satisfy the eventual-zero identity.

For $r=2$, the first digit of the radix-$b^2$ block is $b$ if $t_{m-1}$ is even and 1 if $t_{m-1}$ is odd. Each is followed by zero. Both parities have stage density $1/2$. Indeed $-\log_b u_m=\log_b((m+1)!)+O_b(1/m)$, and $\log_{b^2}((m+1)!)$ is uniformly distributed modulo 1. The floor parity selects one of the two half-intervals after dividing $-\log_b u_m$ by 2. Diaconis's second-derivative proof of the factorial leading-digit law applies at this scale. Consequently each of the ordered words $(1,0)$ and $(b,0)$ occurs strictly internally once in asymptotically half the radix-$b^2$ stages under this hypothesis. The count of either word through place $N$ is then asymptotic to $N/(2\log_{b^2}N)$ on that schedule. [GF-121 zero-tail equivalence](../phase33/factorial.md#the-string-on-the-original-schedule) · [Diaconis, Theorem 2](https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/197/benford/Diaconis_DistrLeadingDigitsAndUnifDistrMod1.pdf)

## Continued-fraction restrictions and an endpoint residue test

**Paper proof.** The GF-121 common lift $\delta=i/H$ preserves factorial denominators and can still realize unmarked packets in both radices. In its grid construction prescribe a single positive base-$b$ digit throughout the packet from $J_{s-1}+1$ through $K_t+1$. This adds at most $2r-2$ places at the left to the original cylinder requirement. All fine endpoint carries are zero because the next true digit is positive. At each earlier coarse endpoint the corresponding prefix floors also agree, by integer division. The fine and coarse blocks are therefore constant simultaneously throughout the packet.

The binary product path in GF-104 also permits the common lift with $H=3^h$. At product stage $k=3\cdot2^{n-1}>h$, the reduced denominator of $(1+1/k)^k$ is $k^k$. Translating by $i/H$ adds $ik^k/H$ to its numerator. Every prime dividing $k$ divides this addition, so the denominator and the top prime layers survive. The residual relative to the translated limit is exactly the original product residual. [GF-104 product approximants](../phase31/classical-innovation-frontiers.md#a-product-path-for-e-with-incompatible-denominator-support)

Continued-fraction denominator data at sufficient precision impose a different restriction. Suppose the same translation $\delta$ must apply also to two consecutive convergents. Keeping both reduced denominators $Q_j,Q_{j+1}$ then requires $Q_j\delta,Q_{j+1}\delta\in\mathbb Z$. Their determinant is $P_jQ_{j+1}-P_{j+1}Q_j=(-1)^{j+1}$, so these denominators are coprime. Only integer translations survive. Even allowing the auxiliary rational paths $V_\ell$ to be reselected independently, impose their original denominators $Q_\ell$ and the usual errors $|V_\ell-(e+\delta)|<1/(Q_\ell Q_{\ell+1})$ for $\ell=j,j+1$. Then

~~~math
 \left|V_\ell-\frac{P_\ell}{Q_\ell}-\delta\right|
 <\frac{2}{Q_\ell Q_{\ell+1}}.
~~~

The quantity inside the absolute value is an integer multiple of $1/(H Q_\ell)$. For $Q_{j+1}\ge2H$ it must be zero at both indices. Hence there is no nonzero common lift with $0\le i<H$ under these constraints. This rules out the local factorial lift construction when it is required to satisfy the indicated actual continued-fraction denominators and errors. It supplies no lower bound on the position occupied by the unshifted trajectory within a radix interval. [GF-121 common lift](../phase33/factorial.md#a-common-prime-power-lift-for-many-consecutive-stages) · [Cohn's convergent recurrences](https://arxiv.org/abs/math/0601660)

Here is a test using the unshifted paths. At $B=b^{K_m}$ put $R_m=\lfloor Be\rfloor$ and $v_m=b^{-G_{m+1}}$. If the next two base-$b$ factorial blocks are zero, the carry at $K_{m+1}$ is forced and the true stage $m+1$ is exactly a final 1 preceded by zeros. It follows that $\{Be\}\in[v_m,2v_m)$. Under an eventual zero tail, the stronger estimate $\{Be\}=v_m(1+O_b(1/m))$ follows by summing over subsequent endpoints. Here $v_m\asymp_b1/m$ by the stage estimate. Choose adjacent Euler convergents with $Q_jQ_{j+1}\ge4B/v_m$. The signed errors of these convergents at scale $B$ are bounded in modulus by $v_m/4$. If the two blocks are zero, the scaled continued-fraction endpoints have common integer part $R_m$, for sufficiently late $m$, and each has phase in $[3v_m/4,9v_m/4)$. In particular

~~~math
 \frac{(BP_j\bmod Q_j)}{Q_j}\ \in\ [3v_m/4,9v_m/4).
~~~

Infinitely many failures of this test at the indicated scales would exclude the GF-121 identity in that radix. A sharper version checks whether the whole continued-fraction bracket intersects the interval $[R_m+v_m,R_m+2v_m)$ without supplying $R_m$ externally, since the only relevant integers are the endpoint floors of the bracket. At consecutive convergents the signed residue numerators $D_{m,j}=BP_j-Q_jR_m$ satisfy $Q_{j+1}D_{m,j}-Q_jD_{m,j+1}=(-1)^{j+1}B$. Under the zero-tail hypothesis, the exact prefix recurrence is $R_{m+1}=b^{G_{m+1}}R_m+1$, so these numerators also satisfy $D_{m+1,j}=b^{G_{m+1}}D_{m,j}-Q_j$. Along the other axis they satisfy Euler's recurrence $D_{m,j+1}=a_{j+1}D_{m,j}+D_{m,j-1}$. The small-residue tests are therefore coupled across both stage and convergent indices.

The factorial and continued-fraction states also give the mixed determinant $F_{m,j}=m!P_j-U_mQ_j$. Directly,

~~~math
 Q_{j+1}F_{m,j}-Q_jF_{m,j+1}=(-1)^{j+1}m!,
 \qquad F_{m,j}\equiv -Q_jU_m\pmod {m!},
 \qquad \frac{F_{m,j}}{m!Q_j}=T_m-\left(e-\frac{P_j}{Q_j}\right).
~~~

For example when $p\mid m$, the factorial reset gives $F_{m,j}\equiv -Q_j\bmod p$. These congruences constrain an actual joint path. The real phase condition still requires control of a least residue. In particular, the hypothetical truncation error $e-R_m/B\asymp_b1/(mB)$ is much larger than $B^{-2}$ and cannot force a continued-fraction convergent. The required accuracy for the bracket is of order $1/(mB)$. The first such adjacent bracket has denominators of size $\sqrt{mB}$ up to polynomial factors in $m$, since $a_j=O(j)$ and Fibonacci growth gives $j=O(\log B)$. Its required interval of numerator residues has length of order $Q_j/m$, containing an unbounded number of possible integers. The determinant spacing and the error bounds alone do not separate that interval from the actual residues.

## Growing widths and the prefix limit

**Conditional.** Suppose the rational source in a fixed radix has $Q_L(w;N)\le\exp(-\kappa L+o(L))$ at $L=\lfloor c\log\log N\rfloor$, along all sufficiently large prefixes, for $\kappa>0$. Here $Q_L$ is the with-replacement collision probability for the uniform law on all complete overlapping starts. GF-122 transfers a lower exponent $\min(\kappa,2/c)$ to the true window law at these widths. Among ordered pairs of internal starts, pairs using the same stage contribute at most $\sum_m G_m^2/(N-L+1)^2=O_b(\log N/N)$. Hence collision control at this scale depends on pairs between distinct stages. Omitting windows that cross stage boundaries is also possible in the arithmetic estimate, adding $O_b(L/\log N)$ in the collision norm by the triangle inequality. The new pair count supplies no estimate with $\kappa>0$. [GF-122 collision bound and factorial loss](../phase33/collision-tail.md#application-to-factorial-block-windows)

For any string and any fixed $k$, the entropy at growing width controls the ordinary fixed-$k$ prefix entropy. Let $Y$ be a uniform complete $L$-window and $Y_j$ its $k$-window at offset $j$. Tile $Y$ with complete $k$-windows for each of the $k$ offsets of the first tile. Each tiling leaves fewer than $2k$ digits outside the tiles. Subadditivity and averaging yield

~~~math
 H_L(N)\le \frac1k\sum_{j=0}^{L-k}H(Y_j)+2k\log b.
~~~

The full $k$-word empirical law on the same prefix is a mixture whose component $Y_j$ has weight $\lambda=(N-L+1)/(N-k+1)$, with the omitted starts as the other component. Concavity gives $H(Y_j)\le H_k(N)/\lambda$. Since $L=o(N)$, we obtain $H_L(N)/L\le H_k(N)/k+o(1)$ for fixed $k$. Shannon entropy is at least $-\log Q_L$, so the hypothesized source collision estimate gives $\liminf_N H_k(w;N)/k\ge\kappa$ for each $k$. Every source empirical limit has entropy rate at least $\kappa$. The lower finite-state dimension is therefore at least $\kappa/\log b$, and GF-110 transfers this full dimension bound to $e$. Along a single unbounded subsequence of prefixes, the same argument only guarantees a cluster measure with that lower entropy rate, hence a lower bound on strong finite-state dimension. [GF-110 and block entropy characterizations](../phase32/factorial-information.md#aligned-and-overlapping-entropy-extrema)

## Exact replay

**Finite certificate.** On Hail, `python3 -B scripts/phase34_factorial_coupling.py` checked the two clocks on stages 64–511 in five pairs of radices, comparing expanded coarse digits against the fine rational reading wherever the same $S_m$ supplies both. There were 1,666 stage comparisons with a full coarse digit lying inside the fine block. In the pair $(2,4)$ the 448 stages contributed 1,572 fine and 1,033 coarse strict internal mixed pairs and 447 marked stages. The continued-fraction brackets excluded the endpoint zero-band condition in 447, 448, 446 and 445 of the 448 tested stages in radices 2, 3, 6 and 10, respectively. The script checks the mixed determinant and compares the bracket with an independently enclosed factorial prefix. Translated finite controls reproduce the permitted maximal-to-zero transition and the predicted location of the sole nonzero coarse digit in a fine zero packet. [Exact arithmetic script](../../scripts/phase34_factorial_coupling.py)

## Next arithmetic steps

The prescribed-radix problem can use the least residue $(b^{K_m}P_j\bmod Q_j)$ with $j$ chosen at the scale $Q_jQ_{j+1}\ge4b^{K_{m+1}}$. One useful estimate would exclude concentration in the moving interval $[3v_m/4,9v_m/4)$ for infinitely many $m$ at these indices. The mixed determinant ties that test to the actual $U_m$ residues, but taking its congruences without controlling the least representative loses the phase. A separate route to a dimension bound would estimate collisions between windows from distinct stages, with $L$ growing logarithmically in $\log N$ and boundary exceptions paid in the collision norm. Both arithmetic estimates remain open here. Cross-model review is not independent human peer review.
