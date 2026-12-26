# Recovering the original stream from continuing Collatz parities

**Paper proof.** Fix integers $P\ge0,c,m$ with $m$ odd. For every binary stream $A$ the **forced-header encoder** produces a stream $B$ agreeing with $A$ before $P$. For any $n>i$ let $X_n=\sum_{t<n}2^tB_t$ and $E_i=T^i(c+mX_n)\bmod 2$, where $T(y)$ is $y/2$ for even integers and $(3y+1)/2$ otherwise. This is one continuing parity record. A deterministic decoder recovers the first $N$ bits of **the original $A$** from at most $N+o(N)$ parity bits and $(P,c,m)$ alone. The encoder uses at most logarithmic lookahead. Both directions take polynomial prefix time relative to reading their inputs.

For every fixed $\ell\ge1$ and binary words $u,v$ of length $\ell$, simultaneously for $D=A,B$,

~~~math
d_H(A_{<N},B_{<N})=o(N),\qquad f_N(E;v)\longrightarrow 2^{-\ell},
\qquad f_N(D,E;u,v)-2^{-\ell}f_N(D;u)\longrightarrow 0 .
~~~

Here frequencies count all overlapping windows wholly in the prefix, divided by $N-\ell+1$. Indexing starts at zero. No limiting frequencies of $A$ are required. For fixed $P$ the little-oh bounds and displayed convergence are uniform in the source and the initial affine state, with **computable moduli** by finite universal tile search below. These moduli can be enormous. The decoding identity and all finite cut formulas are independent of the probability theorem. The asymptotic proof uses exactly the state-uniform probability input specified below from [Phase 91 B1](../../../../docs/phase91-dispatch.md#b1-verify-the-actual-probability-lemma).

The simpler **reservation encoder** has the same editing and frequency conclusions and a prescribed later recovery time. Both lossless rules extend the ordinary C2 short-block editor. That editor alone loses information. See the [executable rules](lossless_codec.py), [finite checks](verify.py) and [transcript](expected.txt).

## One state across every cut

Write $J_i=\sum_{t<i}E_t$. Starting at $(C_0,M_0)=(c,m)$ we have for every integer tail $z$

~~~math
T^i(c+m(X_i+2^iz))=C_i+M_i z,\qquad M_i=m3^{J_i}.
~~~

Indeed substitute $z=b+2w$, with $b=B_i$. The parity $e=(C_i+M_i b)\bmod 2$ is independent of $w$. Applying $T$ gives

~~~math
2C_{i+1}=3^e(C_i+M_i b)+e,\qquad M_{i+1}=3^eM_i.
~~~

This proves the induction and consistency for all $n>i$. The slope stays odd. To force or invert any parity $e$, take $b=e\mathbin{\mathrm{xor}}(C_i\bmod 2)$ and apply the very same update. Thus $B_{<n}\leftrightarrow E_{<n}$ is bijective. In particular copying a protected prefix also preserves the parities produced by that prefix. Trial calculations on $d$ bits need only the incoming residues modulo $2^d$ because each step loses at most one binary digit of precision. After choosing a word we advance the full integers, including through every reservation and header.

## The original C2 editor and its collision

Copy $P$ bits. At each subsequent start $t$ take $d=L(t)=\lfloor\log_2(t+2)\rfloor$. Test candidate ordinary words $W$ with parity partners $V$ from the incoming state. For level $2\le j\le d$ require at most $\lfloor d/j\rfloor$ differences from the source block and, for all widths $1\le a\le j$ and words $u,v$ of width $a$,

~~~math
 |f_d(V;v)-2^{-a}|\le 1/j,\qquad
 |f_d(W,V;u,v)-2^{-a} f_d(W;u)|\le 1/j.
~~~

Take the first word in chronological tuple order at the highest successful level, copying with level zero if none succeeds. The first bit is lexicographically most significant even though its weight in $X_n$ is one. Only whole blocks are tested. For **reverse editing** the supplied row is parity, the candidates $W$ are edited parities and $V$ their ordinary inverse words from the true cut. Copying now means preserving supplied parities. All tests use this swapped order and the cut advances on the corresponding ordinary word. The reverse-direction probability statement gives the analogous conclusions. Neither editing direction supplies the original bits discarded by the other.

At $(P,c,m)=(0,0,1)$ the first block lengths are $1,1,2,2,3$. On both 000000000 and 000000001 the first six bits copy. A two-bit block always fails at width two because its sole parity window has deviation $3/4$. The state is still $(0,1)$. At length three level three fails at width three with deviation $7/8$. At level two the first candidate 000 fails at width two. The next candidate 001 is within one edit of both tails and gives parity 001. At width one its marginal error is $1/6$ and every joint error is at most $1/3$. At width two the observed windows are 00 and 01, once each on both rows, so the worst marginal and joint errors are $1/4$ and $3/8$. Thus both outputs are **$B=E=000000001$** with next cut **$(2,3)$**. An identical remaining source gives identical future blocks forever. The distinction between a changed and an unchanged ninth bit has vanished before the affine bijection is applied.

## Feasibility and a computable threshold for ordinary C2

The only analytic input for forward editing is the following special case of the B1 probability lemma. For independent binary letters with each symbol probability at least a fixed $\alpha>0$, the probability of failure of either displayed word test at any fixed width and tolerance tends to zero as length grows, uniformly over those laws and incoming integer states with odd slope. For reverse editing use the same input with independent parity letters. Independence implies the lower bound given all other letters. The cut is fixed **before** drawing trial letters. No assertion about a state chosen after seeing the trial word, independence of successive actual outputs, exponential tail, or random source is needed.

Fix $j$. Flip each bit of an arbitrary given block independently with probability $1/(2j)$. The edit count has mean $d/(2j)$ and variance at most that mean. Exceeding $\lfloor d/j\rfloor$ implies deviation greater than $d/(2j)$, hence probability at most $2j/d$. The finitely many word tests fail with total probability tending uniformly to zero. For every sufficiently large $d$ a feasible word therefore exists for **every** block and state. This already gives an input-uniform qualitative conclusion. It supplies no numerical onset by itself.

**Universal tiles (C2.4) with slack.** Call length $b\ge q^2$ certified at level $q$ if every source word and every pair of residues modulo $2^b$ with odd slope admits a level-$q$ word. This is a finite predicate by the cut identity. Search increasing $b$ from $q^2$. The preceding argument proves termination. A certificate by itself gives no monotonicity in length at its own level.

For a desired $j\ge2$ search instead at $q=4j$, obtaining $b$. We claim that **every** length

~~~math
 d\ge F(j)=4jb
~~~

is feasible at level $j$. Repeat exact certified tiles with the true successive cuts and copy the remainder of length less than $b$. At most $d/q$ edits are used. For the marginal and joint tests respectively sum the signed observables

~~~math
 {\bf1}_{V=v}-2^{-a},\qquad
 {\bf1}_{W=u}({\bf1}_{V=v}-2^{-a})
~~~

at window starts. Each has absolute value at most one. Internal sums together cost at most $d/q$ in absolute value. The final $a-1$ starts per tile and all remainder starts cost at most $d(j-1)/b+b$. Together these are at most $3d/(4j)$ since $b\ge16j^2$. The denominator $d-a+1\ge3d/4$ proves the claim. This witness need never be the word selected. The ordinary exhaustive C2 rule attains at least level $j$ at all such lengths. Thus the **unmodified search** has a computable uniform threshold via stronger exact tiles, without extrapolating one certificate at unchanged tolerance. No certificate calculation runs inside either codec.

For completeness, even direct online use of exact certified lengths can be scheduled cheaply. On a fixed bit machine run one transition of the sequential searches for levels $2,3,\ldots$ per emitted site, retaining completed lengths. At a tile start $t$ choose the highest completed level whose length fits $L(t)$ and the remaining gap, if bounded. Otherwise copy one bit. Use a level witness at that exact length. With no gap bound, each fixed level becomes permanently available by the larger of its computable cumulative search time and two raised to its certified length. In a gap it is available except within that fixed length of the end. The search takes $N$ simulated transitions and $O(N)$ tape cells by time $N$, even halfway through a failed search. Recording and scanning the table can be charged $O(N^2)$ bit work overall by storing it sequentially with at most a constant number of new symbols per transition. This alternative is unnecessary for the reference algorithms.

## Tier 1. Public reservations

Fix a strictly increasing positive integer schedule $g(j)$, $j\ge1$, with $g(j)/j\to\infty$. Use $r_j=P+g(j)$. Copy the protected prefix and run C2 from $P$ in each intervening gap with length $\min(L(t),r_j-t)$ at $t<r_j$, testing even the shortened last block. At $r_j$ force $E_{r_j}=A_{j-1}$ and resume at $r_j+1$. Since $g(j)\ge j$, the reserved bit is already known. The schedule is part of the fixed codec, with no transmitted parameters beyond $(P,c,m)$.

The decoder inverts the protected prefix and then reads the reserved parities for $j>P$. Its exact consumption to return $N$ bits is $N$ for $N\le P$ and $P+g(N)+1$ otherwise. This is a deadline for this decoder, with no optimality claim. The square and logarithmic variants use respectively $g(j)=j^2$ and $g(j)=\lceil j\log_2(j+2)\rceil$. The latter is strictly increasing and equals the bit length of $(j+2)^j-1$. More generally a nondecreasing $\omega\ge1$ tending to infinity gives $g(j)=\lceil j\omega(j)\rceil$ and consumption $P+O(N\omega(N))$. Effective and polynomial claims for general schedules require the corresponding resources for computing positions and a polynomial bound on consumption for polynomial time in $N$.

Let $R(N)$ count reservations below $N$. Then $R(N)=o(N)$ by inverting $g(j)/j\to\infty$. Fix $j\ge\max(2,\ell)$ and put $D=F(j)$. Beyond $t\ge2^D$ the only completed blocks shorter than $D$ are terminal fragments, fewer than $D$ sites per gap. No gap has to dominate $\log t$. At any cut the number of sites outside completed good blocks is bounded by

~~~math
 U=P+2^D+D+(D+1)(R(N)+1)+L(N).
~~~

Here an early block starting before $2^D$ can extend by at most $D$ sites. The last incomplete block costs at most $L(N)$. Edits are at most $U+N/j$. Each signed sum for $B,E$ or $E$ costs at most $U+N/j+(\ell-1)N/D$, counting seam starts at their left endpoints. Replacing $B$ by $A$ adds at most $\ell$ times the number of edits, since only the indicator on the left changes. Divide by the respective denominators, let $N$ grow and then $j$ grow. The same proof with no reservations proves the original C2 limits.

These bounds give computable moduli whenever the schedule has an effective sparsity bound. In fact if $g(i)\ge Ki$ for $i\ge I(K)$ then $R(N)\le I(K)+N/K$. Use $I(K)=K$ for squares or $2^K$ for the logarithmic rule. Take $j$ large for the desired error, then $K$ large compared with $D+1$, then dilute the fixed constants and $L(N)/N$. Computability of an arbitrary schedule alone does not supply an effective divergence rate.

## Tier 2. The forced-header encoder

Copy $s_0=\max(1,P)$ bits. Initially $r=0$. At a batch start $s$ the last $r$ sites are the preceding header, with their original source bits still owed. Use the following rule.

1. Set $M=\lceil\sqrt{s(r+1)}\rceil$. On $[s,s+M)$ run full C2 blocks of length $L(t)$ while they fit, then copy the remaining short fragment. Form the chronological mask $A_i\mathbin{\mathrm{xor}} B_i$ there, of weight $h$.
2. Put $w=\lceil\log_2(M+1)\rceil$ and $d=\lceil\log_2\binom Mh\rceil$. Force the following consecutive parity fields, most significant bit first in each integer, padded on the left with zeros. Send $h$ in $w$ bits, the zero-based rank of the mask among weight-$h$ masks in tuple order in $d$ bits, then the original $A_{[s-r,s)}$ in chronological order.
3. While emitting those bits, save **all** original source bits at the current header, even those that agree with $B$. Both clocks advance one step per site. At the next batch use

~~~math
 \Delta=w+d,\qquad r'=r+\Delta,\qquad s'=s+M+r'.
~~~

For $k$ remaining mask places and $a$ ones, among $C=\binom ka$ possibilities the zero branch has exactly $Z=C(k-a)/k$ elements. Ranking adds $Z$ on a one and descends the chosen branch. Unranking chooses one exactly when the residual rank is at least $Z$, subtracting $Z$ then. The new count is $Z$ or $C-Z$. These contiguous intervals prove inversion by induction, including forced branches. For $h=0,M$ the rank is zero and its field empty. Reject $h>M$ or a rank at least $\binom Mh$ as soon as its complete field arrives. A truncated prefix is allowed. This is not an error-correcting code and other corruptions can be syntactically valid.

**Finite induction.** At $s$ the decoder knows the true cut by parity inversion, $s,r$ and $A_{<s-r}$. This holds after startup. It knows $M$ without knowing $h$. Invert the next $M$ parities to obtain the ordinary data, and advance the cut through every header bit by inversion as well. Parse the count, then the determined rank width, then exactly $r$ bits. Append those last $r$ bits to the recovered prefix and append the ordinary data toggled on the decoded subset. This yields exactly $A_{<s+M}=A_{<s'-r'}$, proving the invariant. Nothing about the encoder's trial choices has to be inferred.

For a parity prefix ending inside data or a header the reference decoder returns the last committed source prefix (or the available startup bits). For a requested source length $s<N\le s+M$ it suffices to read through length $s'$. For $s+M<N\le s'$ it suffices to read through the **next** batch end $s''$. In particular the last original bit under a header is recovered even when its replacement happened to agree with it. These are exact finite deadlines for the batch decoder.

**Example.** For $A=(01)^\infty$ and $(P,c,m)=(0,0,1)$ the first three batches are as follows. A dash means an empty field.

| Start | Owed | Data length | Source data | Ordinary data | Data parity | Count | Rank | Old originals | End |
|---:|---:|---:|---|---|---|---|---|---|---:|
| 1 | 0 | 1 | 1 | 1 | 1 | 0 | – | – | 3 |
| 3 | 1 | 3 | 101 | 101 | 000 | 00 | – | 0 | 9 |
| 9 | 3 | 6 | 101010 | 001000 | 100100 | 010 | 1011 | 010 | 25 |

At length 24 the decoder has committed six source bits. At 25 it appends 010 from sites 6 through 8 and flips data offsets 0 and 4 (mask 100010, rank 11 of 15), obtaining 101010. It has recovered 15 bits. The ten originals at sites 15 through 24 arrive at length 70. Changing rank 1011 to 1111 is rejected.

## Why the headers are sparse

**First bound the reachable range.** A previous header is a suffix after at least one startup bit. Consequently $0\le r\le s-1$ and $\sqrt{s}\le M\le s$ at **every** batch. Also $w,d\le M$, hence $s'\le5s$. These finite inequalities use no estimate on edit density. Every data block starts between $s$ and $2s$. For fixed $j$, once $s\ge2^{F(j)}$ all full blocks attain at least level $j$ regardless of the state. The last fragment is copied. Thus $h/M\le1/j$ uniformly even for the largest reachable backlog.

**Sum only new information first.** For $p=h/M$, the binomial theorem gives $\log_2\binom Mh\le M H_2(p)$, with the usual zero endpoint values, by bounding the probability of weight $h$ in Bernoulli trials of parameter $p$ by one. Hence $\Delta/M\to0$ uniformly. At a batch start $r$ is exactly the sum of earlier increments, **not** the sum of all earlier header lengths. For any $\eta>0$ all batches starting after a fixed threshold have $\Delta\le\eta M$. Their data lengths sum to at most $s$. Earlier increments have bounded sum since the last such batch ends before five times the threshold. Therefore $r=o(s)$ without any assumption that headers have zero density. Now

~~~math
 \frac Ms\le\sqrt{\frac{r+1}s}+\frac1s,\qquad
 \frac rM\le\sqrt{\frac rs},\qquad
 \frac{r'}M=\frac rM+\frac{\Delta}M .
~~~

All three ratios tend uniformly to zero. In particular $s'/s\to1$ and $s''/s\to1$, giving the claimed $N+o(N)$ deadline. Each header, including a partial one, is paid for by its preceding **completed** data portion. This gives total header length $o(N)$ at every cutoff. Copied end fragments cost at most $L(2s)=o(M)$ each, and there is at most one block interrupted by the observation cutoff. Counting seam starts on completed C2 blocks as in Tier 1 proves the edit and both word laws.

### A computable uniform bound at every cutoff

Here are explicit instructions to convert the qualitative argument into a modulus. They also specify which rate comes from certification. Fix an integer $k\ge\max(4,\ell)$ and take $j=k^{12}$. Find $S\ge\max(s_0,2^{F(j)},k^6)$ such that for every $s\ge S$

~~~math
 L(2s)+2\le\sqrt{s}/k^{12}.
~~~

For example take $S=2^b$ with even $b\ge4$ large enough that $k^{12}(b+5)\le 2^{b/2}$ as well. The same inequality persists on raising $b$ by two and covers the two intervening dyadic scales. This is a terminating integer search.

For $s\ge S$ we have $h/M\le k^{-12}$. In the binomial bound one can also use trials with parameter $q=k^{-6}$, obtaining

~~~math
 M^{-1}\log_2\binom Mh
 \le 6 k^{-12}\log_2 k-\log_2(1-k^{-6})\le 4 k^{-6}.
~~~

Indeed $-\log_2(1-x)\le3x$ for $0\le x\le1/2$ and $6\log_2 k\le k^6$. The two field roundings and the count field add at most $L(2s)+2$ beyond the log binomial. So $\Delta\le5M/k^6$. Summing increments gives $r\le5S+5s/k^6$. Put $U=5Sk^6$. For $s\ge U$,

~~~math
 r/s\le6/k^6,\qquad M/s\le3/k^3,\qquad
 r'/M\le3/k^3,\qquad s'/s\le1+4/k^3 .
~~~

For the middle bounds use $\sqrt{7}+k^{-3}<3$ and $\sqrt6+5/k^3<3$. Thus for $N>5U$ both batches needed for recovery start at or beyond $U$, and consumption is at most $(1+4/k^3)^2N\le(1+9/k^3)N$.

For $N\ge5Uk^3$ exclude startup and all batches starting before $U$ (at most $5U$ sites), headers (at most $3N/k^3$ more), and completed end fragments (at most $N/k^{12}$ more). An observation cut can interrupt either a C2 block or an end fragment. Charge the observed part to a further $L(N)$ sites in either case. Therefore the excluded fraction is at most $4/k^3+2/k^{12}$. Each remaining block attains level $j$ and has length at least $F(j)\ge j^2$. Charge $N/j$ for internal signed sums or edits and $(\ell-1)N/F(j)\le N/j$ for seams. Thus the edit fraction is at most $5/k^3$. Each signed sum is bounded by $5N/k^3$ before replacing $B$ by $A$, which adds at most $5\ell N/k^3$. Since $N-\ell+1\ge N/2$, **all** the displayed frequency errors are at most $10(1+\ell)/k^3$. Increasing $k$ until these bounds meet a requested rational tolerance gives an input-uniform computable modulus, also for the relative excess in decoding length. For smaller $N$ a crude universal deadline $25N$ follows from two applications of $s'\le5s$ or direct startup.

This is stronger than pointwise convergence. Qualitative uniformity already follows from the uniform probability lemma. For the effective assertion we used the search for stronger certified lengths and the repetition argument. Termination of individual block searches alone would not establish a modulus. No effective convergence of source frequencies to any limiting law is claimed.

## Resource bounds

Count bit operations, excluding the cost of obtaining the source bits. Let $n$ be the number of output positions encoded or parity positions consumed, $l=L(n)+1$, and $a$ the bit length of $2+|c|+|m|+P$. Bounds below are deliberately conservative.

* The recurrence gives $|M_i|\le |m|3^i$ and $|C_i|\le (|c|+2|m|)3^i$ by induction. There are $O(n+a)$ bits per true state and $O(n(n+a))$ work for its successive additions, small multiplications and shifts. Prefix inversion has this same cost. At most $n+L(n)$ source digits are read by an encoder for $n$ output sites. Only a short block can read ahead. Headers sample original digits one at a time, and reservations refer backwards.
* At a start $t<n$ a length-$d$ C2 search visits at most $d2^d\le l(n+2)$ candidate-level pairs. Pruning by distance preserves tuple order. For width $b$, put $Q=2^b$ and $z=d-b+1$. The tests are $j|Q n_v-z|\le Qz$ and $j|Q n_{uv}-n_u|\le Qz$ in integer counts. Absent $v$ requires $j\le Q$, and missing partners of observed $u$ require $j n_u\le Qz$. Missing $u$ contributes zero. This explains why storing only observed words and the number of distinct partners suffices.
* With trial residues each trial has $O(d)$-bit operands. Even charging linear scans through $O(d)$ entries for each dictionary operation, comparisons of $O(d)$ bits, schoolbook arithmetic and every width, $O(l^5)$ bit work per candidate-level pair suffices. At most $n$ blocks give $O(n(n+2)l^6)$ work and $O(l^3)$ temporary bits. This bound covers the repeated level loop in the code. An optimized search could compute each candidate's maximum feasible level once using nested tests, retaining the first maximizer.
* Header lengths, data, masks, ranks, previous and deferred originals all fit $O(n)$ bits since $M\le s$ and $r'\le3s$. Even for the last partial batch there is no need to buffer future data. Compute an initial binomial by successive exact multiplication and division (or use the standard library's integer binomial). Counts never exceed $2^M$ and each branch operation multiplies and divides by at most $M$. A schoolbook implementation uses $O(M^3)$ bit work and $O(M)$ bits, including field conversions. The sum through $n$ is $O(n^3)$ work because the data portions are disjoint, including at most one unfinished portion of length at most $n$. A direct multiplicative binomial implementation suffices for these space bounds. With true states and short blocks, $O(n+a+l^3)$ bits of working storage suffice for the header rule. The decoder need not search C2 at all.
* The reservation encoder keeps an $O(n)$-bit source buffer, in addition to the state. Squares take only $O(l)$ bits per index. For the logarithmic rule, exact integer powering by squaring at $j\le n+1$ uses $O(nl)$ bits and at most $O(n^2 l^3)$ bit work per index by schoolbook multiplication. At most $n+1$ indices suffice, so $O((n+1)^3 l^3)$ additional work and $O((n+1)l)$ additional bits cover this simple implementation. Substitute the stated deadlines for $n$ to bound decoding in terms of requested source length. The protected prefix can always be decoded immediately, without evaluating a distant reservation.

The effective threshold calculation is separate. Exhausting words, residues and candidates at length $b$ takes at most $2^{4b}$ trials times polynomial work in $b$. No claim of a practical onset or of polynomial random access in the bit length of a site follows.

## Why exact equal-length recovery fails

Suppose a fixed rule on **all** infinite inputs permits recovery of every $A_{<N}$ from $E_{<N}$ at every $N$. For each of the $2^N$ source prefixes, the set of output prefixes realized by its extensions is nonempty. These sets are disjoint by recovery, so each is a singleton and together they exhaust the $2^N$ output words. This forces a prefix bijection at each length even without an a priori causal encoder. The bijections commute with truncation by extending source prefixes to infinite streams. Therefore the inverse prefixes of any infinite output, for example all zeros, are nested. Their unique infinite source must produce that output. This contradicts normality for all outputs. The counting step uses **exactly** equal lengths and excludes no positive additive overhead by itself.

## Consequences and replay

Density-zero edits preserve every empirical cylinder limit because at most $\ell$ starts per edit change. For binary-normal $A$ both pairs thus have the fair product law. For the [GF-634 universal stream](../../../phase89/Sparse/Backgrounds.md#one-orbit-with-every-stationary-law-as-a-subsequential-limit) both paired limit sets consist exactly of $\nu$ times the fair Bernoulli measure for every stationary binary law $\nu$. Indeed any marginal subsequence has the specified product limit on cylinders, and projection gives the converse. Equal widths suffice by summing over extensions, with bounded endpoint losses. These conclusions say nothing about preserving GF-631's arithmetic inequality, sparse asymptotic orders, or the real value of an edited expansion. No assumption on the Collatz conjecture or assertion about a positive integer orbit is involved.

**Finite certificate.** From this directory run

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Both byte streams should equal [expected.txt](expected.txt) with LF endings. The scripts depend only on the standard library. Rows are chronological bytes 0 and 1. The continuous encoders take an iterable long enough for lookahead. The decoders yield only a recovered initial segment on finite input. The checks compare cuts with direct iteration on the whole prefix integer, exhaust small predicates against all words including absences, and test padded rank fields, corruption and all cuts in the worked example. Each final row gives finite counts and maximum absolute errors at width two using the **observed** left marginal on the indicated prefix. The fingerprint is the first 16 hex digits of SHA-256 on the ordinary bytes followed by the parity bytes. The adversary sets every completed header's originals opposite to its forced ordinary bits. The GF-634 example protects a long zero prefix and crosses the first lattice flip at one-based position 131072. The finite values are measurements only. The asymptotic conclusions rest on the proof.
