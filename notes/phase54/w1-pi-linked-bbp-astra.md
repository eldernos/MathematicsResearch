# Linked hexadecimal rows of π and the digit expansions of π and 9π

1. **Quantified goal.** At unbounded hexadecimal shifts of π, force a prescribed quaternary digit or a digit outside each two-letter alphabet. For an admissible completion of a partial BBP numerator, determine whether the square enclosure can rule out avoidance on consecutive rows uniformly in the shift.
2. **Strongest prior result.** With free odd cofactor \(q\), a single signed BBP numerator gives a translated \(q\)-grid. Every length-\(L\) hex word occurs among its completions if \(q\ge16^L\). A sufficiently fine rational square origin preserves each candidate. A different argument separates bounded-height origins by approximating π rationally. [Phase 53 BBP and moment enclosures, §§2–3](../phase53/w1-pi-radix-bbp-astra.md) · [BA-244](../../docs/atlas/barriers.toml#L3927)
3. **First missing implication.** The true numerator is the completion with shift zero. An exclusion of every *nonzero* avoiding completion still leaves the true word to determine. The arithmetic input needed is a location or escape estimate at that designated numerator for unbounded rows.
4. **Proposed new input.** Prescribe a common denominator for the square origin at the scale of the tested shift. Completing the square then restricts a nonzero candidate's own phase to neighborhoods of explicit rational numbers. Count the digits at these numbers. Separately, compute the exact carry relation between \(x\) and \(9x\), and the binary transition rates it allows.
5. **Closest counterexample.** At \(q=7\) a resonance for a nonzero shift is \(1/21\), whose base-4 expansion is \(0.\overline{003}_4\). It can stay in two digits forever in the projected test. With an unrestricted square denominator every completion again survives the square test. Both controls are quantified below.
6. **Smallest worthwhile success.** For \(q=11\), four linked hex rows force a third quaternary digit for every nonzero candidate passing the stated square test. For \(q=23\), fourteen rows force all four. For every irrational \(x\), one of \(x,9x\) has three recurrent quaternary digits, and 9 is the least positive integer multiplier with this property. The binary adjacent-bit contrasts of the same two coordinates have an exact joint polygon.

The mathematical arguments carry the label **Paper proof**. Specific finite classifications and numerical witnesses carry **Finite certificate**. The classical series and irrationality measure are **External input**. The hypotheses that could select π itself are **Conditional**, and its third recurrent quaternary digit and binary simple and order-2 normality are **Open**. No new result here carries the label **Kernel-verified** or **Lean-supported paper proof**. All digit expansions are greedy fractional expansions, including the terminating convention. A shift \(n\) starts at digit \(n+1\).

## 1. What linked native rows know

Write \(K=16^n\), \(a_i=4/(8i+1)-2/(8i+4)-1/(8i+5)-1/(8i+6)\), and \(E_n=\operatorname{lcm}_{i\le n}\operatorname{den}(a_i)\). The head \(P_n/E_n=\sum_{i\le n}16^{n-i}a_i\), plus its true tail, equals \(K\pi\). Each \(E_n\) is odd by the combined expression for \(a_i\) in the verifier. A letter \(h=4a+b\) encodes exactly the digits at positions \(2n+1,2n+2\). Thus \(d\) recurs iff unbounded rows hit \(A_d=\{4d+j,4j+d:0\le j<4\}\). A third digit recurs iff unbounded rows escape \(B_S=\{4a+b:a,b\in S\}\) for **each** quaternary pair \(S\). The order of the quantifiers matters. [Bailey, formula (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Phase 53 mask equivalence](../phase53/w1-pi-radix-bbp-astra.md#1-a-sharp-target-test-for-a-signed-row)

**Paper proof.** Suppose a compatible list of true partial head congruences at shifts \(n+g_i\), including \(g_0=0\), leaves odd cofactor \(q_i\) at the respective rows. At the first row let \(\theta\) be the change in phase. All signed increments and true tails are preserved. The exact simultaneous group of changes is
\[
 \{\theta:\ 16^{g_i}q_i\theta=0\pmod1\ \text{for every }i\}
 = \tfrac1{\gcd_i q_i}\mathbb Z/\mathbb Z.
\]
Indeed \(q_0\theta=0\), so the order of \(\theta\) is odd and divides \(16^{g_i}q_i\) precisely when it divides \(q_i\). Conversely each change is realized by \(y=\pi+\theta/K\) using a representative of \(\theta\). At one row the congruence is on \(P_n\bmod E_n/q_0\). Merely propagating the original congruence preserves its entire grid.

The same argument applies to an independently computed head for the *same linear value*. For example the Adamchik–Wagon (1997) base-4 alternating series \(\pi=\sum_{j\ge0}(-4)^{-j}(2/(4j+1)+1/(2j+1)+1/(4j+3))\) supplies a signed base-4 head through \(2n\), aligned with the base-16 head through \(n\). Its combined denominators are odd. The two cumulative lattices both contain the prime factor 11 for every \(n\ge2\), and 23 for every \(n\ge5\), by the finite first appearances and divisibility of successive lcms. Leaving 11 free in both preserves all 11 completions. Leaving only 11 free in one row and only 23 in the other fixes the phase. This gain requires the two different anchored congruences. A fixed rational translate \(x+k/m\) obeys the same linear-series identities with head correction \(16^n k/m\bmod1\). [Adamchik–Wagon (1997), *Amer. Math. Monthly* 104, 852–855; Bailey compendium](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Phase 53 translate control](../phase53/w2-ex-pi-radix-opus.md)

## 2. A square test that sees the digits of a nonzero completion

**Paper proof.** Fix an odd \(q>1\), \(H=16^h\) with \(0\le h\le n\), \(R=K/H\), and \(D=KHq\). For \(1\le j<q\) put
\[
 y=\pi+\frac{j}{Hq},\qquad w=\{Ky\}.
\]
The two endpoints \(H=K\) and \(H=1\) give the canonical positive-lift completions of BA-244 and the fixed translates \(\pi+j/q\), respectively. At intermediate \(H\) the row shift is \(Rj/q\bmod1\). The exact new hypothesis is that \(y^2-c/D\) and \(\pi^2\) belong to the same open interval \((L_s,U_s)\) for some integer \(c\). Denominators dividing \(D\) are allowed. Write \(W_s=U_s-L_s\), and \(\|z\|\) for distance to an integer. Subtracting the two values gives
\[
 D(y^2-\pi^2)=2jKy-Rj^2/q,\qquad
 \|2jw-Rj^2/q\|<D W_s.                                      \tag{1}
\]
The sign of the quadratic term is negative when the tested phase belongs to \(y\). It is positive when that phase belongs to π. This is an identity before making either interval estimate. In particular both the linear and square rows refer to one real. Equivalently, label \(j\) passes the restricted square test (1) if and only if π's own phase \(\{K\pi\}\) lies within \(DW_s/(2j)\) of the explicit rational centers shifted by \(-rj/q\); the uniform digit theorems below therefore constrain nonzero shifted copies \(\pi + j/(Hq)\) whenever π's phase meets that Diophantine condition, and do not constrain the designated shift-zero digits of π itself.

For the Phase 53 square enclosure take \(m_i=18/((i+1)^2\binom{2i+2}{i+1})\), \(t_s=T_s(7)\), and integrate \(Q_s(z)=(t_s-T_s(8z-1))/(1-z)\) against the measure with moments \(m_i\). Writing the integral as \(M_s\) gives \((L_s,U_s)=(M_s/(t_s+1),M_s/(t_s-1))\), of width \(O((7+4\sqrt3)^{-s})\). Thus for every index one can choose \(s\) to satisfy each explicit width below. For example, \(M_s<(t_s+1)\pi^2\) and \(\pi^2<10\) give the sufficient test \(20D/(t_s-1)\le\delta\). No digit data enter this choice. [Moment identity, strict inequalities and recurrence](../phase53/w1-pi-radix-bbp-astra.md#2-a-square-enclosure-from-the-same-number-of-terms)

### Exact threshold for a linked word

Let \(G=4^t\). For an allowed alphabet \(S\) let \(V_t(S)\) be the union of closed cells \([a/G,(a+1)/G]\) whose padded quaternary word uses only \(S\), taken on the circle. Write \(r=R\bmod q\). The centers for (1) are
\[
 z_\ell=\left\{\frac{q\ell+rj^2}{2jq}\right\},\qquad 0\le\ell<2j.
\]
The exact distance threshold is
\[
 \delta_{r,j,S,t}=2j\min_\ell\operatorname{dist}_{\mathbb R/\mathbb Z}(z_\ell,V_t(S)).
                                                               \tag{2}
\]
For \(DW_s\le\delta_{r,j,S,t}\) this label cannot have a length-\(t\) avoiding prefix. Conversely for any positive tolerance larger than (2) there is a point in a greedy avoiding cell satisfying the strict inequality in (1) at that tolerance. This follows because (2) is the infimum of the residual over those cells, and their interiors are dense in the closed cells. For arbitrary real anchors this sharpness can even be lifted to a square strip of the specified width with freely chosen endpoints. Choose \(Ky\bmod1=w\), put \(x=y-j/(Hq)\), and choose \(c\) by nearest integer to \(D(y^2-x^2)\). A common open interval of width \(W\) exists exactly when the difference after subtracting \(c/D\) has absolute value less than \(W\). The sharpness is for this projected information. The actual moment endpoints at π carry more information.

**Finite certificate used in the paper proof.** Minimize (2) over \(1\le j<q\), every \(S\) of the stated size, and the indicated phases. The lengths below are minimal for a positive uniform tolerance. The last column gives the **largest** tolerance at the reported *hexadecimal* length.

| Odd cofactor | Phases \(r\) | Distinct digits forced | Least quaternary length | Least linked hex rows | Exact tolerance |
|---|---|---|---|---|---|
| 11 | All powers of 16 modulo 11 | 3 | 8 | 4 | \(10/(11\cdot4^8)\) |
| 23 | \(1\) | 3 | 10 | 5 | \(512/(23\cdot4^{10})\) |
| 23 | All powers of 16 modulo 23 | 3 | 11 | 6 | \(1132/(23\cdot4^{12})\) |
| 23 | All powers of 16 modulo 23 | 4 | 28 | 14 | \(262/(23\cdot4^{28})\) |

Here is a reproducible finite proof. Enumerate the \(q(q-1)\) centers with their labels for each phase, retaining multiplicities. There are 5 phases at 11 and 11 at 23. Greedy long division either introduces the requested number of distinct digits or repeats a remainder, after which it can introduce none. At these primes a center has reduced denominator divisible by \(q\) because its numerator is \(rj^2\not\equiv0\bmod q\). Thus it never sits at a cell boundary. The largest first-success time is exactly the first depth with positive uniform margin. For the distance at that depth, rank the good words lexicographically. The predecessor's right endpoint and the successor's left endpoint give the distance, with a wrap at either end. More explicitly, if \(z=A/(2jq)\) in \([0,1)\) and these endpoints are \(l/G,u/G\), the numerator over \(qG\) in (2) is \(\min(GA-2jql,\,2jqu-GA)\). The verifier also compares the rank method to direct enumeration on every cell through depth four. For example the minimum for \(q=23,t=28\) occurs with \(r=1,j=19,\ell=14,S=\{0,2,3\}\). The first 27 digits of that center omit 1.

Among odd \(q>1\), **11 is the first cofactor permitting a uniform third digit in this test (uniform over all phases including \(r=1\), where every smaller odd \(q\) already fails), and 23 the first permitting all four**. For every smaller odd \(q\) the verifier finds, already at \(r=1\), a center whose entire expansion uses too few digits. Such a center belongs to the closure of avoiding prefixes of every length, even if it is a radix endpoint. For \(q=7,j=3,\ell=5\) the center is \(1/21\). At \(q=11,j=1,\ell=0\), \(1/22\) never uses all four digits. These minimality statements concern (1), with arbitrary offsets at each index.

**Surviving portion of the grid.** Under the uniform width bound, among the \(q\) phase labels at most one can both pass the restricted square test and remain in a specified avoiding alphabet for the full window. Its label is \(j=0\). For this label (1) is the identity \(0=0\). Thus the fraction of simultaneous avoiding survivors is at most \(1/q\); the count of *nonzero* avoiding survivors is zero. If the true word avoids, the true label survives automatically. At unrestricted square origins, for each \(y\) one can choose an integer denominator \(d>1/W_s\) and \(c\) with \(y^2-c/d\in(L_s,U_s)\). Then every original completion survives at that depth. Arbitrary representatives \(j+qk\) in the physical origin also require redoing (1) with that integer. The classification above uses the stated representatives. This identifies the precise extra denominator and lift information relative to BA-244.

### Sharp width for three square survivors, before reading any digits

**Paper proof.** Consider a common shift \(K,H\), and keep the same interval and denominator \(D\) for all labels. There exists a positive uniform width below which at most two of the \(q\) labels can pass the square test **if and only if \(q\) is prime**, among odd \(q>1\). The conclusion counts *all* square survivors, including the true label 0. The converse and sharpness allow the anchor and the placement of the interval to vary. They describe the information furnished by the width and the lattice.

More precisely, write \(t_0=2K\pi\) and \(r=R\bmod q\). The offsets from the true square after scaling by \(D\) are \(F_j=jt_0+rj^2/q\bmod1\). Feasibility requires suitable lifts of these offsets, including 0, in a single interval of width \(\epsilon=DW_s\). For \(0<a<b<q\) put \(g=\gcd(a,b)\). The infimum width at which labels \(0,a,b\) can coexist as \(t_0\) and the interval placement vary is
\[
 \tau_{a,b}=\frac{g}{b}\left\|\frac{rab(b-a)}{gq}\right\|.        \tag{5}
\]
To see necessity, apply the primitive integer weights \(((b-a)/g,-b/g,a/g)\) to the three lifts. They annihilate constants and slope. Their positive sum is \(b/g\), so the resulting norm is strictly smaller than \(b\epsilon/g\), and its residue equals the one in (5). For sufficiency choose \(t_0=(k-rb^2/q)/b\), making labels 0 and \(b\) coincide. Then \(F_a=ak/b-ra(b-a)/q\) modulo 1. Varying \(0\le k<b\) gives a grid of spacing \(g/b\); its nearest distance to zero is exactly (5). Any greater width admits an open interval containing the three lifts, and a free real anchor realizes the slope. Since label 0 always passes the true test, the minimum of (5) over \(a,b\) is the exact width boundary for a possible third survivor.

For prime \(q\) the integer \(rab(b-a)/g\) is nonzero modulo \(q\); (5) is at least \(1/(q(q-1))\). Two labels can coexist even at arbitrarily small positive width by solving \(F_1=0\). For a composite with two distinct prime factors, partition its prime-power factors into coprime \(a,b>1\) with \(ab=q\), ordered increasingly. Then (5) vanishes. For \(q=p^e,\ e\ge2\), take \(a=p^{\lceil e/2\rceil}\), \(b=2a<q\); now \(ab(b-a)/g=2a^2\) is divisible by \(q\). These examples even allow exact coincident offsets. The sharp boundary is \(1/110\) at 11 over all phases, and \(1/506\) at 23 over all phases, increasing to \(1/483\) for its local phase \(r=1\). The verifier checks the sufficiency construction for (5) by enumerating the slopes making \(F_b=0\) for every triple and phase at all odd \(3\le q\le23\) (necessity is proved on paper above).

In particular the four uniform digit tests above admit at most **one nonzero square survivor in total**. Any such survivor must display the stated number of digits in the linked window. The denominator gate is essential to both conclusions.

### Actual first-row survivors

**Finite certificate.** These are examples at the true moment endpoints. The numerator \(c\) refers to a single square origin for the *entire* word. Each first letter lies in \(B_S\), and (2), computed for that individual label and mask at \(t=8\), rules out four consecutive letters in \(B_S\).

- \(n=14,\ H=16^{14},\ q=11,\ j=8,\ s=33,\ S=\{0,2\}\). The local completion has square-origin numerator \(3622009729038561427\) over \(D=11\cdot16^{28}\). Its exact tolerance is \(6823/45056\), with \(DW_s\) smaller. Its word is **8D41**. The initial 8 encodes \(20_4\) and the next D encodes \(31_4\).
- \(n=9,\ H=1,\ q=11,\ j=8,\ s=13,\ S=\{2,3\}\). The fixed translate \(\pi+8/11\) has square-origin numerator \(3854040062458\) over \(D=11\cdot16^9\). Its tolerance is \(6823/22528\), with \(DW_s\) smaller. Its word is **E5D3**. The initial E encodes \(32_4\) and the next 5 encodes \(11_4\).

The proof of exclusion uses the width and the rational centers. Reading the next digit supplies an independent check. All claims here concern nonzero completions and the indicated finite words. The uniform result can be used without first reading those digits.

## 3. Which integer multiple forces a third digit?

**Paper proof with a finite classification.** In base 4, every irrational \(x\) has the property that **one of \(x,9x\) has at least three recurrent digits**. The least positive integer multiplier with this universal property is 9. In bases \(5,6,8,9,10,12\), the respective least multipliers are \(11,11,11,11,17,17\).

Fix radix \(b\), multiplier \(c\), \(u_i=\{b^ix\}\), \(v_i=\{cu_i\}\), and carry \(h_i=\lfloor cu_i\rfloor\). For digits \(d_i=\lfloor bu_i\rfloor,\ e_i=\lfloor bv_i\rfloor\), the relation \(cu_i=h_i+v_i\) gives
\[
 h_{i+1}=bh_i+e_i-cd_i,\qquad 0\le h_i<c.                   \tag{3}
\]
For each pair of two-letter alphabets \(S,T\), enumerate all such edges labelled by \((d,e)\in S\times T\). An internal edge of a strongly connected component is exactly an edge from which its source is reachable again. If each vertex has at most one internal outgoing edge (counting labels), every infinite path eventually runs round a simple cycle. Its input digits are eventually periodic, hence its input is rational. Eventual avoidance of a third digit in both coordinates would give just such a path after the two tails start.

Conversely, two internal labelled outgoing edges at one vertex give two distinct first-return loops. Arbitrary infinite concatenations have uncountably many paths. Telescoping (3) shows that their digit streams represent \(u,v\in[0,1]\) with \(cu=h_0+v\). A given \(u\) allows at most two digit expansions for each of \(u\) and \(v\) at fixed \(h_0\), and the labels determine the path. Some \(u\) is therefore irrational, in which case both expansions are unique and agree with the actual digits. This proves the converse and justifies the minimality test.

For \(b=4,c=9\) the classification ranges over all 36 ordered alphabet pairs and 9 carries per pair. There are no branching recurrent components. For an explicit sharpness construction at each \(1\le c\le8\), place identical isolated nonzero quaternary digits at positions \(k!\), \(k\ge4\). Use digit 2 at \(c=6\), digit 3 at \(c=7\), and digit 1 otherwise. The nonzero output blocks are the quaternary representations of \(1,2,3,4,5,12,21,8\), respectively. Each uses a single nonzero digit, and the blocks are disjoint. Both coordinates have at most two recurrent digits. The factorial gaps give an irrational input. For the other radices the verifier checks every smaller multiplier for branching and every ordered alphabet pair at the first successful multiplier. The numbers of pairs at success are \(100,225,784,1296,2025,4356\). This is a test on the whole carry graph, independent of the number of π digits one can compute.

### Quantitative specialization to π

**Paper proof using External input.** For \(x=\pi\), let \(H_3(N;x)\) denote the third-largest of the four base-4 digit counts in the first \(N\) places. With \(\eta=711/100\) and natural logarithms,
\[
 \max\big(H_3(N;\pi),H_3(N;9\pi)\big)
 \ \ge\ \frac{\log N}{8\log\eta}-O_\pi(1).                  \tag{4}
\]
The external theorem gives \(|\pi-p/q|\ge c_\pi q^{-\eta}\) for all reduced rationals after adjusting \(c_\pi>0\) for finitely many small denominators. [Zeilberger and Zudilin, arXiv:1912.06345v2, pp. 1–2 and Part II](https://arxiv.org/pdf/1912.06345)

For fixed \(S,T\) a simultaneous avoiding path visits at most **two** cyclic components. The verifier checks this by mutual reachability and absence of any chain of three distinct cyclic components. In lexicographic order \(01,02,03,12,13,23\), the only height-two pairs are \((01,03),(12,03),(23,03)\). The pair \((03,12)\) is acyclic, and the other 32 have height one. There are at most eight intercomponent edges. Within a cycle, a stretch of \(\ell\) input digits after a true prefix of length \(p\) agrees with a periodic continuation of period at most nine. That rational continuation has denominator at most \(4^p(4^9-1)\); agreement gives error at most \(4^{-(p+\ell)}\). Thus \(p+\ell\le\eta p+C_\pi\). For a good block from shift \(a\) through the shift before \(b\), the two stretches and eight individual edges give \(b\le\eta^2 a+C'_\pi\) uniformly over \(S,T\). The bound includes transient stretches of length zero, and a terminal prefix of a periodic stretch.

Successive indices of escapes from the simultaneous constraint consequently grow by at most the factor \(\eta^2\) plus a fixed additive constant. Iteration gives at least \(\log N/(2\log\eta)-O_\pi(1)\) escape positions in the first \(N\) digits, with a uniform constant over the 36 choices. Choose the two most frequent letters of each stream at that \(N\). A union of escape positions has size at most the sum of the two outside counts, in turn at most \(2H_3(N;\pi)+2H_3(N;9\pi)\). This yields (4). The coordinate maximizing (4) can depend on \(N\). An absolute positive lower frequency is impossible for arbitrary irrationals, as shown by sparse inputs and their fixed integer multiples.

**Translate control.** The carry proof applies equally to \((\pi+k/m,9\pi+9k/m)\). It gives an actual two-coordinate result at \((\pi,9\pi)\) by substituting \(x=\pi\). To infer a third digit for π alone one could, for instance, show \(9\pi\) eventually uses at most two quaternary digits. Neither that assertion nor an alternative asymmetric estimate selecting π is known here. Multiplication by 9 drops two digits in base 3; the base-4 conclusion uses (3) in base 4.

## 4. Exact joint binary adjacent-bit contrasts

Let \(X_N\) count unequal neighboring binary bits of \(x\) at starts \(1,\dots,N\), and \(Y_N\) the same for \(9x\). The count reads \(N+1\) bits. Write \(u_N=X_N/N,\ v_N=Y_N/N\); the corresponding signed block averages are \(A_2(N;x)=1-2u_N,\ A_2(N;9x)=1-2v_N\).

**Paper proof with finite edge certificates.** Every subsequential limit of \((u_N,v_N)\) belongs to the following polygon, and every point of the polygon is realized as an actual limit by some real:
\[
 (0,0),\quad (1,0),\quad (3/4,3/4),\quad
 (5/9,1),\quad (4/9,8/9),\quad (1/5,3/5)
\]
in cyclic order. Its five nontrivial upper inequalities, valid at finite \(N\) with the indicated additive constants in the unnormalized counts, are
\[
\begin{aligned}
 3X_N+Y_N&\le3N+3, &9X_N+7Y_N&\le12N+15,\\
 9(Y_N-X_N)&\le4N+15, &11Y_N-13X_N&\le4N+21,\\
 Y_N-3X_N&\le3.
\end{aligned}
\]
The sixth facet is \(Y_N\ge0\). For the digit contrast \(A_1(N;x)=N^{-1}\sum_{i=1}^N(-1)^{d_i(x)}\), the same construction gives \(|A_1(N;x)-A_1(N;9x)|\le1+3/N\) (sharp on both sides in the limit).

For the pair test partition the phase into 36 equal half-open bins. From bin \(h\), doubling has exactly the two successors \(2h+e\bmod36,\ e=0,1\). The two transition indicators are \({\bf1}_{\{1,2\}}(\lfloor h/9\rfloor)\) and \({\bf1}_{\{1,2\}}(h\bmod4)\). For each claimed inequality subtract its per-step constant from its integer edge weight. The verifier constructs integer potentials by 36 passes of relaxation from zero and then independently checks every inequality \(w(h)\le P(h')-P(h)\). The five potential spans are \(3,15,15,21,3\); summation proves the finite bounds. For \(A_1\) use 18 bins and the first-bit signs. These are ordinary overlapping starts under doubling. Sampling only the even starts would measure a different statistic.

For attainment, the periodic inputs \(0,1/3,3/17,1/27,19/511,1/33\), in that order, give the six vertices by direct greedy digit counts. The lower bound and five upper lines intersect in exactly their convex hull. To realize a convex combination, use its six orbit cycles in the 36-state graph. Any bin can reach any other in six steps since \(2^6\ge36\). In round \(r\), repeat each cycle of length \(p_i\) exactly \(\lfloor r\lambda_i/p_i\rfloor\) times and join consecutive pieces by bounded paths. One may pass through a fixed detour spelling both edge bits each round, so the resulting edge-bit sequence is never eventually all ones. For example go through bin 0, take its zero loop and its edge to 1. For a path \(h_{n+1}=(2h_n+e_n)\bmod36\), the point \(x=(h_0+0.e_0e_1\ldots{}_2)/36\) has the claimed bins at every iterate: the tail edge bits give the fractional part inside the bin. The extra steps and rounding cost \(O(1)\) per round, and an unfinished round costs \(O(r)\) in a total of order \(r^2\). Thus both limits exist and equal the prescribed combination.

In particular,
\[
 -2\le A_2(N;x)-A_2(N;9x)\le \frac89+\frac{10}{3N}.
\]
The two limiting constants are sharp. If the adjacent-bit contrast of \(x\) tends to zero, the possible limiting companion contrasts fill \([-8/9,1]\). If the companion contrast tends to zero, the possible limiting contrasts of \(x\) fill \([-2/3,2/3]\). These follow from the two slices of the polygon; they are directional. Binary order-2 normality requires both \(A_1\to0\) and \(A_2\to0\). Indeed \(C_{01}+C_{10}=N(1-A_2)/2\), \(|C_{01}-C_{10}|\le1\), and the row sums \(C_{0*},C_{1*}\) are the first-bit counts. These identities recover all four pair frequencies with endpoint error at most \(1/N\).

**Conditional and Open.** The Phase 53 result gives \(2|A_2(N;x)|+\sum_{k=1}^4|A_2(N;x+k/5)|\le2+8/N\). At \(x=\pi\) this would imply \(A_2(N;\pi)\to0\) if the liminf of the sum of the four absolute companion contrasts were at least 2. The corresponding first-bit hypothesis is liminf at least 3 in the inequality with coefficient 3 and right side \(3+6/N\). Establishing both would give binary order-2 normality of π. The polygon includes \((1/2,1/2)\) and \((0,0)\), and the translate law permits different distinguished coordinates after reindexing. Neither law supplies the two asymmetric inputs. [Phase 53 signed coboundaries, Theorem 3](../phase53/w1-w-wildcard-neon.md)

### The actual square as a second digit stream

At hex shift \(n\) put \(P=\lfloor K\pi\rfloor,\ z=\{K\pi\}\). The square phase at shift \(2n\) is \(\{2Pz+z^2\}\); at shift \(n\) it is \(\{(P^2+2Pz+z^2)/K\}\). The coefficient \(P\) and the carry from the fractional tail both matter. The 36-state polygon was proved for the integer multiple \(9\pi\). Formula (1) concerns a *difference of squares* at a prescribed rational origin.

**Paper proof of a square control.** Every open neighborhood of π contains an irrational \(x=r+\sum_{k\ge k_0}4^{-k!}\), with a nonnegative terminating quaternary \(r\), for which \(x\) and \(x^2\) both have binary 1-frequency zero and \(A_2\to1\). Choose \(r\) in the neighborhood and start the sum late. Through quaternary place \(N\) there are \(O(\log(N+2))\) retained perturbation terms. Their truncated square, including \(r\), has \(O_r(\log^2(N+2))\) positive radix monomials with bounded coefficients after clearing the fixed denominator of \(r\). The digit sum of their sum is at most the sum of their digit sums by carrying. Dropping low digits cannot increase this bound. Omitting perturbations after \(N\) changes \(4^Nx^2\) by \(O_r(1)\), a nonnegative correction (since the exponents \(k!+m!\) with \(k\le m\) have bounded multiplicity, bounding the tail by a geometric series), so the same digit-sum bound holds for its integer part. The linear input has the analogous bound. Converting each quaternary digit to two binary bits shows zero 1-frequency, and each isolated 1 accounts for at most two transitions. At any finite list of strict BBP and square enclosures the neighborhood can be chosen inside every inverse image around the actual anchor. This control illustrates why a finite-precision check of the identity \((x,x^2)\) cannot force a limiting signed bias away from \(+1\). It leaves the true infinite pair \((\pi,\pi^2)\) open.

## 5. Replay and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase54_w1_pi_astra.py) ran on Windows with CPython 3.13.13 against source base `7e0812e972c416fdc47b9e98d7b6292c8d66d113`. It uses exact integers and fractions and audits its own syntax for true division, assertions, float/complex constants and constructors. Both runs exited 0 with identical 1,007-byte ASCII stdout, LF terminated, and zero-byte stderr.

~~~sh
python -I -B scripts/phase54_w1_pi_astra.py
python -I -B -O scripts/phase54_w1_pi_astra.py
~~~

- Raw verifier SHA-256 before and after both runs `cacc511178e5cc6f1f463ec6b112b93e132203e7deca872f33834ba90887751f`.
- Complete stdout SHA-256 in each mode `3dc82237a83743d45b478cf758c3d48195dc6446dba6b4bc3b923ff1bbd6179b`.
- Empty stderr SHA-256 in each mode `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

At shifts 0 through 40 the signed BBP prefix, the Adamchik–Wagon alternating series, and the 140-moment square all certified the same 14-hex words. The verifier used 300 unaccelerated positive square terms as a second enclosure check. In 3,771 tests of the 140-moment interval, only the zero shifts passed. The two coarser-depth examples in §2 independently verify actual *nonzero* feasibility with exact strict inequalities for the same real. These finite digit measurements supply no limiting frequencies. The local engine catalogue reported no configured data root; none of the results depends on an engine card.

**Review provenance.** Self-review covered denominators and lift conventions in (1), half-open endpoints in (2), labelled parallel edges and periodic boundary codes in (3), the two factors of two in (4), and alignment and signs in the binary polygon. The finite classifications are reproducible and have no Lean certificate here. Self-review and cross-model review are not independent human peer review. No individual π benchmark is promoted.
