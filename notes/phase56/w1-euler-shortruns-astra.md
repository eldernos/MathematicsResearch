# Mixed ternary blocks in Euler's number

**Paper proof.** Suppose a digit occurs only finitely often in the ternary expansion of \(e=\exp(1)\). Let \(H\) digits starting at fractional position \(n+1\) agree with a periodic word of least period \(r\). For \(r=2\) or \(4\), uniformly over words and phases, eventually

\[
 H\le n-\tfrac12\log_3(n/\log n)+O(1).
\]

For \(r=3\), eventually \(H\le n-7\) (**Paper proof** with a **Finite certificate**). These lengths count digits, including an incomplete last copy. The first bound applies even when all constant runs in the block have length one. Unconditionally, at a period-two match with arbitrary errors confined to the last fixed \(K\) positions of its first \(n\) digits, at most **three** subsequent digits can recover the same phase for \(02,20\), and at most **four** for \(01,10,12,21\), for sufficiently large \(n\). This last test excludes the Phase 55 aperiodic short-run control on each alphabet.

Wave I, W1-Euler. Base receipt 12f22054afed354b832fb07b5944111a8ea523c9 and verified math revision 6feb54b15bc84bd15a0b4faca36d0ae255abe6eb. The bounds have no explicit starting index. [Exact verifier](../../scripts/phase56_w1_euler_astra.py)

## 1. The arithmetic at the doubled shift

**Paper proof.** Put \(A_n=\lfloor3^ne\rfloor\) and \(x_n=\{3^ne\}\). For a nonconstant word \(w\) of length \(r\), let \(c/s=[w]_3/(3^r-1)\) in lowest terms, where \([w]_3\) includes any leading zeros. This is the value of the infinite repetition of \(w\). Its shifted phase after \(h\) digits is \(y_h=\{3^hc/s\}\), with the same reduced denominator \(s\). Take

\[
 q=s3^n,\qquad p=sA_n+c,\qquad Y=q(qe-p)=s^2 3^n(x_n-c/s),\qquad M=2s^2 .
\]

In particular \(\gcd(p,s)=1\). Agreement for \(H\) digits gives \(|Y|\le s^2 3^{n-H}\). A second identity at the actual shift \(2n\), valid for all \(n\), is

\[
 M x_{2n}\equiv 2Y+2s c\,3^n\pmod M .
\]

Here a congruence between reals means their difference belongs to \(M\mathbb Z\).

Use \(D_{-1}=-1,D_0=1,E_{-1}=E_0=1\) and \(V_{k+1}=(4k+2)V_k+V_{k-1}\). The adjacent Padé determinant is \(2\sigma\), where \(\sigma=(-1)^{k-1}\). Whenever \(|Y|\le U,\ U\ge1\), the Phase 53 scale selection, for large \(n\) at fixed \(s\), gives integers

\[
\begin{split}
 a&=\sigma(pD_{k-1}-qE_{k-1}),\qquad b=\sigma(qE_k-pD_k),\\
 2q&=aD_k+bD_{k-1},\qquad 2p=aE_k+bE_{k-1},\\
 P&=\sigma ab,\qquad |2Y-P|<128U^2/k,\qquad 1/4\le q/D_k\le4U .
\end{split}
\]

Both coordinates are nonzero. In fact an adjacent vanishing determinant would force the increasing denominator \(D_i\), coprime to \(6E_i\), to divide \(s\). For fixed \(U\), \(|a|\le16U, |b|\le8U\). Thus along a bounded-error subsequence one may fix \(a,b\) and parity, obtaining \(2Y\to P\) and \(a>0\) since \(D_k/D_{k-1}\to\infty\). The index is \(O(n)\) by \(D_k\le4q\) and exponential denominator growth. If \(U=O_s(\sqrt n)\), then \(q\le4UD_k\) and \(D_k\le(4k+3)^k\) also give \(k\gg_s n/\log n\). [Scale selection, nonvanishing and error bound](../phase53/w1-e-limit-transitions-astra.md#5-ternary-digits-and-denominators-supported-on-2-and-3)

Consequently \(x_{2n}\) lies within circle distance \(128U^2/(Mk)\) of \(i/M\) with

\[
 i\equiv P+2s c\,3^n\pmod M,\qquad
 P\equiv-\sigma p^2D_{k-1}D_k\pmod \ell \quad(\ell\mid s,\ \ell\text{ prime}).
\]

This uses the reduced numerator of the mixed word itself. For \(s\) even, \(i\) is odd. For \(5\mid s\), \(5\nmid i\) since \(D_k\) is a unit modulo 5. For \(13\mid s\), \(13\nmid i\) unless \(k\equiv4,5,8,9\bmod13\). To see the last two denominator facts, iterate the recurrence for \(2\ell\) steps and check return of both entries and the coefficient. The zero classes of \(D_k\) modulo 5 are empty, and those modulo 13 are \(4,8\bmod13\).

## 2. Three digits near a mixed repetition

**Paper proof.** Primitive period two gives \(s=4,8\). Primitive period four gives \(s=5,10,16,20,40,80\), by removing the divisors of \(3^2-1\) from those of \(3^4-1\). In these cases the ternary orbit of every permitted \(i/M\) meets the interior of each first-digit interval.

- For \(s=4,8,16\), write \(M=2^t,\ t\ge5\). The odd residue \(i\) generates, under multiplication by \(3^{2^{t-4}}\), a set of four points spaced by \(1/4\) after division by \(M\). Indeed \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\), by repeated squaring from \(3^2=9\). The multiplier is \(1+2^{t-2}v\) for an odd integer \(v\). Its first four powers visit all four lifts of 1 modulo \(2^{t-2}\) to residues modulo \(2^t\).
- For \(5\mid s\) on the list, \(M=2^t25\). Take a power of two \(T\) divisible by 4 with \(3^T\equiv1\bmod2^t\). Then \(v_5(3^T-1)=1\), since \(3^4-1=80\) and each subsequent squaring multiplies the difference by a 5-adic unit. Powers of \(3^T\) keep the component modulo \(2^t\) fixed and visit all five lifts of the initial residue modulo \(M/5\). These circle points are spaced by \(1/5\).
- For \(s=13,26\), the same conclusion holds when \(13\nmid i\). Here \(M=2^t13^2\) with \(t=1,3\). The multiplier \(3^6\) is one modulo \(2^t\) and \(v_{13}(3^6-1)=1\), yielding thirteen equally spaced points. The exceptional index classes in §1 prevent this argument from covering all period-three words.

Every one of the spacings above is smaller than a third. In period two, exhaustive orbit inspection gives a uniform prefix length \(L=6\) for \(s=4\) and \(L=11\) for \(s=8\) within which all three digits occur. For the six period-four denominators in the displayed order one may use \(7,10,14,11,12,21\). For the nonexceptional period-three phases one may use \(9,16\). These upper bounds include every phase of every full-alphabet orbit for that denominator. A full-orbit center is nonterminating and its distance from any boundary of a length-\(L\) cylinder is at least \(1/(M3^L)\).

Put \(d=\max(0,n-H)\), \(U=s^2 3^d\). Whenever the selected orbit is full and \(L\) is at least its window bound above, \(128s^4 3^{2d+L}<k\) implies that the actual digits at positions \(2n+1,\ldots,2n+L\) include **all three**. Under an eventual two-letter alphabet this inequality must fail for such an orbit. If \(3^d>\sqrt n\) the claimed deficit follows directly. Otherwise \(k\gg_s n/\log n\) as in §1, so \(3^{2d}\gg_s n/\log n\) at the fixed window bound. In particular \(d>0\) eventually. This proves the logarithmic cap for periods two and four, from every shift, and the corresponding alternative for period three outside the exceptional index classes. It also proves that cofinally many fixed-deficit matches for periods two or four force all three digits to recur.

**Finite certificate, period-three return.** At \(s=26\) the only odd residues \(i\bmod1352\) whose orbit omits any digit are \(169,507,845,1183\). Their reduced centers are \(1/8,3/8,5/8,7/8\). Hence even in an exceptional index class, under an eventual two-letter alphabet, \(128s^4 3^{2d+L}<k\) with \(L\ge16\) forces the next \(L\) digits at \(2n\) to alternate. The two cycles belong to alphabets \(01\) and \(12\), respectively. A length-\(L\) cylinder around any of the four centers has the same boundary separation as above.

**Interrupted repetitions, Paper proof.** Fix \(K\ge0\). Let the first \(n-K\) digits after position \(n\) agree with \(w^\infty\), allow arbitrary substitutions in the next \(K\) digits, and suppose the following \(L\) digits at shift \(2n\) agree with the original phase \(y_n\). Let \(B\) be the difference of the two length-\(n\) integer prefixes after shift \(n\). Then \(|B|<3^K\), and exactly

\[
 2Y=M(B+x_{2n}-y_n),\qquad |2Y-MB|\le M3^{-L}.
\]

For every even \(s\), and for each period-four \(s\) divisible by 5, §1 gives \(|P-MB|\ge1\). Here \(U=s^2 3^K\) suffices. Let \(L_0\) be the least integer with \(3^{L_0}>M\). Eventually \(|2Y-P|<1-M3^{-L_0}\), so \(L\ge L_0\) is impossible. Thus \(L\le\lfloor\log_3(2s^2)\rfloor\), irrespective of the number or positions of the substitutions in those \(K\) slots. The same proof allows \(3^{2K}=o(n/\log n)\). For period two this gives the unconditional bounds three and four in the introduction. It directly tests recoveries at adjacent digit positions while allowing short constant runs throughout.

## 3. A two-sided certificate for period three

**Paper proof.** Suppose a two-letter tail has unboundedly many matches of length at least \(n-d\) for \(d=6\), at actual starts. An actual start means the preceding digit differs from the last digit of \(w\), so that the match cannot extend one place to the left. Then \(3\nmid p\), since \(c+s\,w_{\rm last}\equiv0\bmod3\). Thus \(\gcd(p,q)=1\), \(3\nmid ab\), and \(\gcd(a,b)\mid2\). The coordinates have equal parity since all Padé column entries are odd. They are odd if \(s\) is even.

Pass to a subsequence fixing the alphabet, the initial word among its six nonconstant three-letter words, \(h=n-d\bmod3\), and the bounded Padé row and its parity. At the cut \(t=x_{2n-d}\),

\[
 2Y=M3^d(t-y_h),\qquad t\longrightarrow t_*=y_h+P/(M3^d).
\]

The closed ternary digit set on this alphabet contains \(t_*\). On splitting an allowed expansion after \(d\) digits, its possible numerators \(M3^d t_*\) are precisely \(M J+z\). Here \(J\) is an allowed word of width \(d\) and \(0\le z\le M\) has \(z/M\) in the closed digit set. Both expansions of terminating interior endpoints are allowed, as are 0 and 1 on their respective alphabets. This enumerates all possible \(P=MJ+z-M3^d y_h\).

For each \(P\ne0\) enumerate all ordered \(a>0,b\ne0\) and parities with \(\sigma ab=P\), imposing the divisibility conditions above. The exact row \(F(k)=aD_k+bD_{k-1}=2s3^n\) has to pass each of these tests.

1. Modulo \(16,5,7,13,19,37,17,41,73\), the image of the row at its parity must contain \(2s3^n\) at one common \(n\bmod720\) with \(n\equiv h+d\bmod3\). The index may vary between these tests, which only enlarges the candidate set. Each cycle includes its full state return.
2. Modulo \(3^m\), \(F(k)\equiv0\), and the suffix of the actual prefix is
   \[
   A_n\equiv(-\sigma bD_k^{-1}-c)s^{-1}\pmod{3^m}.
   \]
   Its width-\(m\) digits must all be allowed, including leading zeros. Its last digit must differ from \(w_{\rm last}\). For \(m=9\), enumerate all \(2\cdot3^9\) indices once and look up the ratio at the required parity. At each greater depth visit all three lifts of each retained root. The signed Padé interpolation gives period \(2\cdot3^m\). Its term of order \(j\) is a multiple of \(j!\), so the signed sum can stop once \(3^m\mid j!\). [Interpolation and ratio isometry](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines)

**Finite certificate.** Across the three alphabets, 18 words and three phases per word, there are **187,248** signed parity rows before the even-cofactor and modular tests. **13,761** pass those tests. At depth 9 there are **506** compatible root cases. All 506 pass the optional test for known integral ratio roots, so none is discarded by it. At depth 36 there are **zero**. A direct numerator recurrence checks the suffix reconstruction at low precision. The split rational grid also agrees with a separate direct endpoint-and-remainder scan at \(d=2\).

This contradicts the proposed unbounded sequence. For a start inside an existing match, extend to its first position \(m+1\le n+1\), rotating the word accordingly. The extended match is at least \(n-6+(n-m)\ge m-6\). Infinitely many offending positions would give infinitely many actual starts, since irrationality makes every fixed periodic match finite. This proves the cap \(H\le n-7\). A logarithmic period-three cap in the exceptional classes remains **Open**.

## 4. Unconditional floors and lengths

**Paper proof with Finite certificate.** For arbitrary nearest numerators let \(q=s3^n\). The following lower bounds on \(\liminf q\|qe\|\), in order \(s=4,8,13,26\), are

\[
 7/2,\qquad 7/2,\qquad 4,\qquad 16 .
\]

For \(s=26\), restricting to numerators coprime to 26 gives **\(53/2\)**. This applies to every mixed center of reduced denominator 26 once its error is bounded, since the specified numerator is then the nearest. Attainment of each lower bound is **Open**.

Here is the exhaustive finite reduction. On a bounded sequence §1 fixes a signed product \(P\). For each magnitude below the indicated threshold, enumerate both signs, all positive divisors \(a\), both parities and \(b=\sigma P/a\). Keep all equal-parity pairs, including nonprimitive ones for unrestricted numerators. Divide by \(g=\gcd(a,b)\), obtaining \(u,v\). Both must be 3-adic units at large \(n\), since \(F/g\) tends to zero 3-adically. For the coprime test \(\gcd(g,s)=1\) is necessary: at odd primes use \(g\mid2p,2q\), and at 2 use odd coordinates when \(s\) is even and \(p\) odd. On the allowed index classes modulo 3 discard a row if each class contains an integer anchor \(j\) with \(D_j/D_{j-1}=-v/u\). The same-class ratio isometry would give \(v_3(k-j)=n-v_3(g)\) at large \(k\), impossible for \(k=O(n)\). Here \(s\) is prime to 3. The anchors checked have \(-7\le j\le7\), with \(D_{-j-1}=-D_j\).

On every remaining original row, intersect the exponent masks of §3, then lift to period 97,920 and intersect the masks for eligible moduli from \(32,64,128,256,512,25,49,121,169\) and all primes from 5 through 1,499. Eligibility means \(3^{97920}\equiv1\) modulo the modulus. The first surviving tuples \((P,a,b,k\bmod2)\) in the four searches are \((7,1,-7,0),(7,1,-7,0),(8,2,-4,0),(32,4,-8,0)\). For the coprime search at 26 the first is \((-53,1,-53,1)\). A surviving tuple is a local necessary condition. Empty masks and the anchor argument exclude all smaller magnitudes.

For a match to a mixed word, \(|Y|\le s(s-1)3^{n-H}\), since the residual phase lies between \(1/s\) and \(1-1/s\). Comparison with these floors gives unconditional eventual caps \(H\le n+1,n+2,n+3,n+2\), in the same order of reduced denominators. For instance at 26, \(H\ge n+3\) would give \(|Y|\le650/27<53/2\). Arbitrarily long repetitions far below this boundary remain possible by these estimates.

## 5. Forced patterns, frequency and discrepancy

**Paper proof.** Each alphabet \(\{0,1\},\{0,2\},\{1,2\}\) is a relabeling of the binary language \(\{u,v\}\). In an aperiodic tail both letters recur, hence both \(uv\) and \(vu\) recur. At least one of \(uu,vv\) recurs, since otherwise the word eventually alternates. Every four consecutive letters contain a double or form \(uvuv\) or \(vuvu\). Neither specified double is forced, as shown by separating copies of its letter by nonperiodic gaps of length at least two. Neither mixed square \(uvuv,vuvu\) is forced by aperiodicity, as the same separated-letter example shows. Positive transition density is also unforced by two-letter avoidance alone.

Even bounded constant runs do not force a long match of period two, three or four. Let the marker be \(uuvvuv\). Append \(uvuv\) or \(vuuv\), choosing the latter at powers of two among the ten-letter blocks. Each join has maximum constant run two. The common six-letter marker fails every period from one to four by direct inspection, and every interval of length 15 contains a complete aligned marker. The word is aperiodic because an eventual digit period would give a period divisible by ten, hence eventual periodicity of the block flags with unbounded gaps. All its matches for the four tested periods have length at most 14. This supplies a surviving short-run language for the new arithmetic tests.

For a constant run of \(H=rn\) copies the deviations of its digit frequencies before and after the run have maximum at least \(2r/[3(2+r)]\), by subtracting the centered counts. At \(H=n\) this is \(2/9\), attained at prefix frequencies \(1/9,5/9\), reproducing the Phase 55 control. For a mixed word omitting a digit, the same count for that digit has increment \(-H/3\) after centering. It gives \(r/[3(2+r)]\), tending to **\(1/9\)** if \(H/n\to1\). Along cofinally many such matches with at least one omitted digit, one can fix the omitted digit on a subsequence. [Phase 55 frequency identity and constant-run cap](../phase55/w2-ex-e-exchange-astra.md#1-a-two-sided-test-for-a-pure-ternary-run)

For extreme interval discrepancy \(D_N\) of \(x_0,\ldots,x_{N-1}\), the Phase 55 displacement lemma gives \(N(1-D_N)\ge\sum_{j<N-1}\|2x_j\|\). Under a late alphabet \(\{0,1\}\), a transition \(01\) or \(10\) has \(\|2x_j\|\ge2/9\): the remaining tail lies in \([0,1/2]\). Reflection gives the same for \(\{1,2\}\). Under \(\{0,2\}\), the mixed cylinders \(02,20\) give at least \(1/3\). Thus positive transition density gives a positive discrepancy gap; an eventual run bound of two gives \(\liminf(1-D_N)\ge1/9,1/6,1/9\) in the alphabet order \(01,02,12\). These are conditional implications. [Finite displacement lemma](../phase55/w1-pi-discrepancy-astra.md#1-finite-displacement)

There is also an unconditional, short-pattern trigger. Write \(b_j=\|8\cdot3^je\|=\|x_{j+2}-x_j\|\). Every sufficiently late interval \([p,2p]\) contains \(j\) with \(b_j\ge1/4\). Otherwise nearest integers at consecutive nonhits triple exactly, since their difference after scaling is an integer of magnitude \(<4/4\). Then \(b_{2p}=3^p b_p\), whereas the cofactor-eight floor gives \(3^pb_p\ge3/8>1/4\) eventually. At a hit the next four digits cannot be \(abab\), including \(a=b\): a length-four match to some \(i/8\) would give \(b_j\le8/81<1/4\).

In particular the squared-logarithmic packing argument for lag two gives

\[
 \liminf_{N\to\infty}\frac{N(1-D_N(e;3))}{(\log N)^2}
 \ \ge\ \frac1{\log3\,\log2}.
\]

Indeed set \(L_N=(\log N)^3/N\) and \(K=\lfloor\log_3(1/(36L_N))\rfloor\). A circular arc \(I\) of length \(\ell\le L_N\) containing one lag-two pair has \(b_j\le9\ell\) at every row inside it, by the circle triangle inequality. The \(K\) rows preceding and including a hit are therefore outside, since \(b_t\le3^h b_{t-h}\). Choose the first hit after or at \(K\), then after or at the preceding hit plus \(K\). The doubling bound puts the \(m\)-th hit at \(O(K2^m)\), yielding \((\log N-O(\log\log N))/\log2\) disjoint blocks before \(N-2\). An arc with no lag-two pair excludes at least \((N-2)/2\) rows. Longer arcs have \(N\ell\ge(\log N)^3\). Minimize \(N\ell+\#\{j:x_j\notin I\}\) over half-open circular arcs to obtain the claim. This strengthens the earlier \((\log_2N)/(6N)-O(1/N)\) gap and gives the Campaign B coefficient directly from a ternary Padé floor. It supplies no prescribed digit at a hit. [Phase 55 packing proof](../phase55/w2-ex-pi-bbp-exchange-astra.md#1-a-squared-logarithmic-discrepancy-gap)

## 6. What happens to the three Phase 55 controls

**Paper proof.**

1. **Power-of-two block reversals.** Take \(uv\) except at block numbers \(j=2^a\), where it is \(vu\). Constant runs have length at most two, and any digit period would induce eventual periodicity of the sparse flags after doubling the period. At \(n=2j\), the next \(n-2\) digits are alternating. The two final digits through position \(2n\) are reversed, with integer correction \(B=2(v-u)\). The ordinary phase then resumes for at least \(n\) more digits. This violates the unconditional interrupted-block bound with \(K=2\) on **each** of the three alphabets. It also violates the logarithmic cap under missing digits. The long alternating stretches here belong to this specific power-of-two construction.
2. **Sparse \(n_j=3^j\) word.** Put \(u^{n_j-2j}\) just after \(n_j\) for \(j\ge5\). Fill each odd gap alternately from \(v\) to \(v\). Both letters recur and the constant runs are unbounded, giving aperiodicity. At an interior shift \(n\) with residual constant run \(H\), the distance from the tail to \(\{0,1/2,1\}\) is at least \(3^{-H}/6\) by its first different digit. On a long run \(3^{n-H}\ge n_j^2\) and \(n\le2n_j\); in an alternating gap \(H=1\). Thus the scaled errors \(q\|qx\|\) for this control \(x\) at both \(q=3^n,2\cdot3^n\) are at least \(n^2/24\) eventually. This control survives the new near-boundary tests as well. A nonconstant word of period at most four has at most three consecutive \(u\)'s, so a long match here fits in one alternating gap and at most three digits on each side. That gap has length \(n_j+2j\) and starts after \(2n_j-2j\). Consequently \(H\le n/2+O(\log n)\) for every such mixed match.
3. **The missing-zero center.** \(7/8=0.\overline{21}_3\) cycles to \(5/8=0.\overline{12}_3\). It survives the old residue test for a middle run. As an entire orbit it fails the new doubled-shift test at denominator eight: its own period-two repetitions are exact at every shift, whereas sufficiently accurate near-boundary repetitions of \(e\) force all three digits within the prescribed window. A return of \(e\) to \(7/8\) for only logarithmically many digits can still follow a near-maximal run of ones.

Each synthetic control satisfies the Phase 55 pure-run inequality \(H\le n-13\) eventually. The theorem establishing that inequality for a hypothetical two-letter tail of \(e\) uses a separate 96,538-row sieve. The \(2\)-adic height barrier BA-248 concerns a uniform estimate in the coordinates. Here only the explicit variable-error approximation and, in §§3–4, fixed-product rows are used. [Phase 55 constructions](../phase55/w1-e-euler-sol.md#4-joining-actual-starts-and-the-surviving-words) · [Phase 55 doubled-shift obstruction](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement)

**Open.** OB-16 still requires a proof that each prescribed ternary digit of \(e\) recurs. The missing implication for this route is that a hypothetical two-letter tail of this particular number must generate one of the forbidden near-boundary configurations, or another trigger that forces its omitted digit. Neither the doubling hit nor frequent short changes imply this. The bounded marker construction and the surviving sparse word exhibit the distinction.

## 7. Evidence and replay

**Finite certificate.** The verifier also encloses the first 512 fractional ternary digits of \(e\) independently by the factorial series and two adjacent Padé approximants. At shifts \(0,\ldots,255\), the largest matches with words of least periods \(2,3,4\) had lengths **5, 7, 8**. Each match ended inside the certified prefix. These are finite measurements. The all-shift and recurrence statements above follow from the paper proofs.

On Hail, Linux x86_64, CPython 3.14.4, the following commands each exited 0 with empty stderr and byte-identical 1,091-byte stdout. The script audits its own AST for floating and complex arithmetic constructors/literals, true division and assertions.

~~~sh
python3 -I -B scripts/phase56_w1_euler_astra.py
python3 -I -B -O scripts/phase56_w1_euler_astra.py
~~~

- Verifier SHA-256: 31897416554f1d1e1d42cd077f95eb46e003d2b437bec63cba35d85e5287ef0d
- Stdout SHA-256: ffb50f0bf4dfed7e6b73a0b7e78ab12f17580edaf00194af2766c62aaf15d5b1
- Stderr SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

**External input.** No external theorem is needed beyond the linked repository derivations. The new arithmetic results have paper-proof and, where specified, finite-certificate evidence. This lane received a self-review. Cross-model review is not independent human peer review.
