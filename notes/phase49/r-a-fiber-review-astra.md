# Phase 49 review of continuum fibres of the binary pair frequency

**Verdict — Revise.** All four conclusions of Theorem A survive. At one-frequency $10/17$, the three choices give the stated uniform gap and dimension bound. For the irrational theorem the certificate returns both children to a certified set every four blocks. Two claims about the exceptional windows fail, and a claim about adaptive chains needs a narrower hypothesis.

This is a cross-provider AI review by Astra of Opus's work. It is not independent human peer review. The reviewed sources are the [paper](w2-a-infinite-pair-fiber-opus.md) and its [verifier](../../scripts/phase49_a_infinite_pair_fiber_opus.py).

## Findings

**Critical.** None found.

**Major 1 — An exceptional window contains an interval already covered by the certificate (§§7.3–7.4).** Write $g=y-1/2$ and $D=8284708446142464$. One emitted window in the $g$ coordinate is

$$
 (724341227647264/D,\;724341228611731/D).
$$

On the open subinterval with the same right endpoint and left endpoint $724341228290242/D$, the stem $(2,2,6)$ gives $u_1=48g-4$ inside the certified $E_3$ piece with endpoints $16974428889185/86299046313984$ and $911077052297/4623163195392$. The subinterval has length $1/25769803776$. Every irrational point there already admits the full branching construction. The search doubles its step when it finds no witness at the current endpoint. It can skip an interior interval where a witness works. Its positive inclusions suffice for Theorem 7.1. Describe $W$ as an outer cover of remaining cases and remove the assertion that the open cases are “exactly the irrational points of $W$”. To deduce full coverage from the proposed local escape lemma would also require showing that every remaining entry can reach the particular neighbourhood supplied by its existential $\varepsilon_0$.

**Major 2 — The claimed dead zone and funnel restrictions exceed the evidence (§7.3).** The inequality $bx-1>0$ restricts the search. A legal block can start at $x=9/20\in[5/12,1/2]$. Take $c=3$, $(b,q_1,q_2,j)=(2,2,2,2)$ and $u'=1/5$. Substitution gives $1/2+[1-(3-1/5)/2]/8=9/20$. This carry occurs at block 2 with $m_1=2$, and the default blocks of §5 realize the prescribed tail indefinitely. Restrict the dead-zone statement to positive-$w$ steps.

Even within that restricted family the list of three possible funnel outputs is incomplete. At $x=1/5-\varepsilon$ use $b=6,p=4$, so $d=1/5+24\varepsilon$. Take $c=30$, $d=2999/14900$. The four choices $j=149,148,147,146$ give $c-jd$ equal to $1/100,787/3725,6147/14900,4573/7450$, all strictly between 0 and $5/8$. Strict inequalities persist for nearby irrational inputs. More generally take $d=(c-1/100)/(5c-1)$ for arbitrarily large attainable $c$. Then $\varepsilon\downarrow0$, and the fourth output tends to $61/100$. Proposition 2.1 supplies arbitrarily large carries on each chain as $r$ varies. Thus no single sufficiently small neighbourhood restores the three-output assertion uniformly in the carry. The positive return cycle never needs this exclusion.

**Major 3 — Equality of later multipliers needs a hypothesis on the adaptive rule (§2, paragraph after Proposition 2.2).** A deterministic rule can inspect the first swapped factor at block $r_0$ and set $b_{r_0+1}$ to 2 or 3 accordingly. Both chains still have identical carry data at $r_0+1$. They already differ in a second block. The asserted agreement of the chains “off the swap” up to the first carry change fails for a rule allowed to read all earlier blocks. Agreement follows for a common choice schedule and a rule whose state remains equal until a carry input differs. The valuation and divergence conclusions have a simpler proof even for arbitrary continuations after the factorization choice. At the first differing denominator $L$, the coefficient of $2^L$ in the difference of the two divisor sums is odd, and all subsequent denominators on either branch exceed $L$. Thus $v_2(\theta-\theta')=L-2$ regardless of subsequent choices. None of the Cantor proofs needs later multipliers to agree.

**Minor findings**

- Update the evidence labels in the lead and §9. The floor-prefix theorem and all-prefix one-frequency bridge are **Kernel-verified**. The cyclic pair-count edit, actual overlapping 11-frequency limit under both prefix conventions, and separation of the two individual $10/17$ witnesses are also **Kernel-verified**. The pertinent declarations include *lambertReal_floor_prefix*, *tendsto_lambertReal_digitFreq*, *cyclicPairCount_step*, *tendsto_lambertReal_pairFreq*, *tendsto_lambertReal_pairPrefixFreq* and *chain_pair_separation*. The new continuum constructions and carry-change theorem remain paper arguments. The irrational conclusion also uses a **Finite certificate**. This review inspected the declarations and existing Hail kernel-check receipts. [Actual digits](../../NormalityChecker/LambertActualDigits.lean) · [Pair separation](../../NormalityChecker/LambertPairSeparation.lean) · [Actual-digit receipt](r-b-lean-review-opus.md) · [Pair receipt](r-b-pair-review-opus.md)
- Use exact fractions or outward rounding for inequalities. In §5 the stated $c\ge2$ calculation gives upper endpoints $1781/41472=0.042944637\ldots$ and $341/6912=0.049334490\ldots$. Both were rounded down. In §6 the displayed upper estimate is $24239/979200=0.024753880718\ldots$. A stronger estimate below recovers the printed bound. In §7 the script prints “total length < 0.000000074418” by truncating the total downward. The theorem's $7.442\cdot10^{-8}$ bound is correct. The script checks a weaker $10^{-6}$ bound and prints the count. Add exact predicates for the advertised length, count and five neighbourhoods.
- In Lemma 1.2 the present $q_1$ cancels from the one-frequency block map at fixed $b,p,j,c,U_{r+1}$. Persistent equality of limiting one-frequencies uses the constructed residual paths. In §2 the illustrative $4,4$ versus $2,8$ comparison is a change of factorization beyond the transposition in the proposition's statement. The first-differing-denominator proof applies.
- In §7.1 the cap $m_3\le80$ applies to explicitly enumerated finite candidates. A small-entry tag prescribes $m_3=\lfloor2/(1-a_3g)\rfloor$, which can be unbounded as $g$ approaches $1/a_3$ within the finite entry sweep. The construction permits these integers.

## Carry law, edits and first difference

The hypotheses are $a_1=2$, integer $m_i\ge2$, and $a_{i+1}=m_i a_i$. Odd multipliers are allowed. All denominators are then even. Expanding the finite geometric quotients gives $w_k=k+\sum_{0<h<a_k}\nu(h)2^h$, with $\nu(h)$ the number of chain denominators dividing $h$. Terms with $h\ge a_k$ vanish modulo $2^{a_k}$. Since $t_k\le k<a_k$, this precision determines $t_k=v_2(k+1+\Omega)$. Only $h=2$ contributes modulo 16.

Consequently the chain-specific $\theta=1+\Omega/4$ satisfies $\theta\equiv2\pmod4$. Substituting $k=4r+3$ gives $c_r=1+v_2(r+\theta)$. Writing $v=v_2(r+\theta)$, the neighbour bit is bit $v+1$ of $r+\theta$, determined by $\theta\bmod 2^{v+2}$. The last required denominator is at most $v+3=c_r+2$. With $m_1=2$, the extra divisor of 4 gives $\theta\equiv10\pmod{16}$ and $c_2=3$.

For two chains first differing at $L$ as above, put $e=L-2$. Adding an odd multiple of $2^e$ preserves both bits of interest if $v\le e-2$, flips the neighbour alone if $v=e-1$, and gives different valuations if $v\ge e$. Thus the carry divergence class is $-\theta\bmod2^e$, and the pair divergence class is $-\theta\bmod2^{e-1}$. The first change is at the least positive representative. The general bound $4r^{**}+2\ge e$ follows from $c_r\le4r+2$, giving $r^{**}\ge2^{4r_0}-1$ since $L\ge4a_{4r_0}$.

For the even block $2n$ the stronger delay in the review brief also follows directly. Put $i=8n+1,\ H=a_i$. The smaller differing denominator $L$ is at least $2H$. Since $\nu(H)=i,\ \nu(H+1)=0$, reduction of $\theta$ modulo $2^H$ gives $1+(w_i-i)/4+2^{H-2}$, using $i\equiv1\pmod4$. This positive representative is less than $2^{H-1}$ by $w_i<2^{H-1}$. Even the pair-divergence congruence fixes $r\bmod2^H$, because $L-3\ge H$. Its first positive solution therefore exceeds $2^{H-1}$, hence $2^{H-2}$. The two branches share $c_{2n},\beta_{2n},c_{2n+1},\beta_{2n+1}$. Equality of $a_{8n+3}$ alone would not establish this.

Reading $w_k\equiv k+4\bmod16$ and using the pair edit, the triples $(t_k,b_k,\Delta_k)$ at $k=8n,8n+1,8n+2,8n+3$ are respectively

$$
 (0,0,0),\quad(1,1,+1),\quad(0,1,+1),\quad(c+1,\beta,\beta-c).
$$

Here $b_k$ is the unchanged neighbour immediately left of the flipped zero. At $8n+1$ the low three bits before increment are 101. Increment gives 110, gaining one pair. The weight denominator is $a_{8n+2}=2q_1a_{8n}$. Decreasing $q_1$ from 8 to 4, or 4 to 2, increases this contribution by $1/(16a_{8n})$ or $1/(8a_{8n})$, respectively.

An independent Python run used seed 490049, 256 chains, and multipliers drawn from $(2,2,2,3,4,5,7)$. I compared the word recurrence modulo $2^{72}$ with $\theta$ computed using the geometric-series inverses $2^a/(1-2^a)$ in modular arithmetic. All 65,536 carry/bit pairs at $1\le r\le256$ agreed. I checked 1,519 pair edits by constructing whole words up to 100,000 bits and counting adjacent ones directly. A separate swap $64\leftrightarrow96$ with common successor 192 gave $e=62$ and agreed with both divergence-class predictions at 144 indices sampled on and around the congruence classes. These are finite checks of the algebra.

## The rational Cantor constructions

**At $10/17$.** The residual $9/17$ solves the recursion for every $c$, since $(c-9/17)/(17c-9)=1/17$. The stem gives $a_3=8,a_4=40$. Bounded residual solutions realize the frequency because each backward step contracts by $1/(bpj)\le1/16$, while the true tail grows at most linearly. The same contraction justifies bounding $V$ with an invariant interval excluding zero by starting at any point in it and sending the truncation level to infinity.

With $I=[7/255,9/32]$, odd maps send $I$ into $I$. At even blocks the minimum and maximum of $(\beta-c+V')/(17c-9)$ over the relaxed domain $c\ge2,\ V'\in I,\ \beta\in\{0,1\}$ occur at $c=2$. The lower and upper derivatives have signs $9-17(7/255)>0$ and $9-17(41/32)<0$. Thus **the entire future**, after division by 32, contributes an amount in $[-503/204000,-23/25600]$ to $V_{2n}-1/(2q_1)-1/32$. All three resulting intervals are contained in $I$. The worst gap is

$$
 \frac{1}{16}-\frac{503}{204000}+\frac{23}{25600}=\frac{397769}{6528000}.
$$

The common prefix divides this by $a_{8n}$. Each branch has its own $V'$ and all its own later carries in this estimate. Agreement before index $n$ gives diameter at most $|I|/a_{8n}$. With $3^n$ cylinders and growth at least $256\cdot800=204800$ per pair of blocks, the compact image is a null Cantor set of dimension at most $\log 3/\log 204800<0.0899$. The strict decimal inequality also follows from $3^{10000}<204800^{899}$. The ambient real line gives the matching upper bound on cardinality. The printed extrema use altered odd-block choices, but through block 30 the carries agree, the odd $V$ maps coincide and the tail enclosure is uniform. This suffices for the displayed enclosure of $K$.

**Universal rational residuals.** Solving the fixed-point equation gives $j=(cB-A)/(B(P+1)-bPA)$. Integrality for consecutive carries forces the denominator to divide both $A$ and $B$, and positivity fixes its sign. Conversely $PbA+1=(P+1)B$ gives $j=cB-A\ge2$ for all $c\ge1$. Put $\kappa=1/(B-A)$. Then $c/j\le\kappa$ and $1/j\le\kappa$. The equality $1/4+1/12+(1+M)/24=M$ at $M=9/23$ bounds every downstream tail. At first difference the two local $j,\delta$ agree. For transposed distinct factors the direct gain is $(q'-q)/(bP)$, and the entire opposing term has size at most $2M/(bPj)$. Even two general distinct first factors give a numerator of at least one, using $1/q=(P/q)/P$. The uniform lower bound is $14/(23bP)$.

At $P=6,b=2,A/B=4/7$, even carries give $j\ge10$, hence a gap at least $53/690$ in $V$. A separate enumeration over $4\le P\le80,\ 2\le b\le17,\ 3\le B\le100$ found 319 admissible tuples. I checked every adjacent pair of ordered first factors and the fixed point at $c=1,2,3,17,4097$. The minimum $B$ was 7. In general $B\ge3$, hence $2B-A\ge5$, giving two-block growth at least $24\cdot60$. Substitution in the odd, D2.3 and even-family formulas gives the stated frequencies for the designated stem.

**Switching at residual $1/5$.** The default block fixes $1/5$ for every carry. At $r\equiv1\bmod4$, $c=1,\delta=0$ and the $j=2$ option takes the residual to $3/5$. The next block with $b=2,j=5c-1$ returns it to $1/5$. All four types preserve $|V|\le1/2$. Using the relaxed next carry $c\ge2$ in both cases gives exact stay and excursion intervals $[1777,1781]/41472$ and $[337,341]/6912$, with gap $241/41472>0.0058$. This repeats at each $r\equiv1\bmod4$.

The centres $47/80,83/140,191/320,3/5$ follow from $5/8-9/(40m_3)$ at $m_3=6,7,8,9$. For the fifth centre I checked $1/5+[1-(1-1/5)/4]/20=6/25$ and $5/8-(2-6/25)/56=831/1400$. With stem $(2,2,7)$, the prefix $(5,2,2,4)$ at block 1 takes $6/25$ to $1/5$. Default blocks 2, 3 and 4 preserve it. All binary choices start at block 5, with the common prefix scaling every future gap by the same positive factor.

## Irrational targets and the finite certificate

I used the emitted rational witness intervals as input and independently reconstructed their unions and affine images. For each fixed witness I tested $b,j\ge2$, the domain endpoint inequalities and inclusion of both image endpoints in a single merged target piece. I checked the required factorization property from integer divisors. For each small or tiny witness the test used its whole interval and the target's initial piece. Rational touching endpoints do not affect any trajectory under review. Every forward map $u\mapsto c-j+jp(bu-1)$ has nonzero integer slope and preserves irrationality.

The five sweeps returned 344, 162, 451, 654 and 861 witnesses for $E',Y_{\rm br},S',Y_3,E_3$, respectively. The initial pieces of $E'$ and $S'$ end at $905/4608$ and $25022345/127401984$, both greater than $1/6$. Below the tiny cutoff choose $b=\lceil1/u\rceil$. For $w=bu-1$ the largest even $p<1/w$ gives $0<d=1-pw<2w$ and two distinct ordered factors when required. Otherwise the certified $d$-range or an explicit $j$ gives the next step. At a repair step $j=\lfloor c/d\rfloor\ge18$, and $0<c-jd<d<1/6$ for every actual $c\ge3$. The $Y_{\rm comp}$ initial piece follows by overlapping the tiny intervals for $b\ge13$.

The 190 positive entry intervals and the 176 windows tile $(1/24,1/8)$ in $g$ up to rational endpoints. I checked that every listed $a_3/2$ has a proper factorization, that every $E_3$ entry has $a_3=8$, and that each stem takes the whole interval to the required target or the analytic small-entry domain. Below $g=1/24$ the intervals $(5/(6a),1/a)$ for multiples of four $a\ge24$ overlap down to zero. The exceptional intervals in frequency coordinates are the emitted $g$-windows translated by $1/2$. Their exact total length is

$$
 2557/34359738368=0.00000007441849447786808013916015625.
$$

Each of the 176 translated windows lies strictly inside one of the five specified asymmetric neighbourhoods. I checked the rational endpoints against the claimed offsets $8/10^5$ and $3/10^5$ directly.

After entry the cycle is $E'\to Y_{\rm comp}\to(0,1/6)\subset S'\to Y_{\rm br}\to E'$. The special $E_3$ entry uses carries 1 and 3 and joins at $S'$ in block 3. At **every** block $4n$ the carry is 2 and the certified product admits two ordered factorizations. Both children start the next cycle in $E'$. Induction applies separately along each child with its own future repair carries. Deterministic witness selection from the current state, including a fixed tie rule in $Y_{\rm comp}$, makes agreement before the first differing choice precise. Thus the tree branches infinitely often on every path above each eligible target.

For $|V'|\le M=8/15$, the odd, repair and branching upper bounds on $|V|$ are respectively $1/8+(1+M)/16$, $1/4+1/8+(3/17+M/18)/8$, and $1/4+1/12+(2+M)/24$. Each is at most $M$. They apply from block 3 onward even on the special entry. At first difference, the loss from both later tails is at most $2M/(bpj)$. The gain is at least $1/(bp)$, leaving $7/(15bp)>0$ before division by the common $a_{4r}$. Shared prefixes have uniformly shrinking diameters. The finite certificate verifies the transitions, and the induction proves infinite branching. The three quadratic-irrational examples exercise the implementation.

## Delayed switching and replay

At any odd $R$, $c_R=1$. The switch identity gives $9/17$ for incoming residual and $1/17$ for outgoing residual. The subsequent $b=18,p=16,j=17c-1$ blocks fix $1/17$. In that regime $[0,1/50]$ is invariant. The $\delta_R=-1$ case leaves $7/288-(1/36-1/256)=1/2304>0$ before the two even tails. Bounding those tails as in §6 gives the exact lower estimate $164243/547430400>0.00030002$. For the upper estimate use $V^{17}_{R+1}\le5/288$ since $R+1$ is even, $\delta\le-1$, and its next tail is at most $1/50$. This gives $7/288+(5/288)/36-(7/255)/256<0.02475388$, recovering the printed bound. The common comparison chain grows by at least $204800$ between successive odd switch sites. The ratio of upper to lower estimates is below 83. Hence every switch has positive shift, the next odd switch has strictly smaller shift, and the shifts tend to zero. The index set is countable.

I ran the exact source bytes under **python -B** and **python -B -O** on Windows (Python 3.13.13) and under both modes on Hail (Python 3.14.4). Hail executed an anonymous in-memory file containing those bytes. Each process exited 0, wrote empty stderr and ended with **ALL 38461 CHECKS PASSED**.

- Source SHA-256 was **eb098a6a1f5c3be89536948ac5606a836649243a53bf63534e0252d76fa716ad**.
- The two native Windows outputs were byte-identical, 7,192 bytes, SHA-256 **775587cba50da8f6b7c008ff34747fde8eb43659acb18211e28a5f17d313a189**.
- The two native Hail outputs were byte-identical, 7,106 bytes, SHA-256 **0247f82e864423cda7535117378af2c438477c7ab7be2ef10fe9b0992efa008e**. Replacing Windows CRLF with LF yielded the exact Hail bytes.

The source has zero assertion statements, float literals or calls to float. An additional in-memory instrumentation of all 86 true-division expression sites recorded 125,455 executed divisions, all returning Fraction. Direct word counts, the independent modular replay, and the affine-inclusion checks provide separate tests of the quantities used to build the choices. I found no circular dependence in the proof of Theorem A. The negative claims about the skipped regions require the corrections above.
