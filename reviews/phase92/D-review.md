# Phase 92 D · Independent adversarial review

**REVISE** · **Blocker 0 · Major 3 · Minor 3**

At a hypothetical rational global minimizing cut, the paper gives useful necessary conditions on **every pair of globally active pieces**, including nonadjacent pairs. The periodicity, two-sided congruence, Classes 1–3, the order-qualified part of Class 4 and the cusp inequality survive review. The broader Class 4 claim, the advertised exhaustive residual case and the single-kink twin test do not. The package as written is **refuted** on those subsidiary claims. Preserve the Profile caveat and revise before incorporating the results.

Reviewed clean base `99c46943f4af273f4da251dc8615412040b81990`, against the dispatch §D, GF-650 in full and all four files in [Binary](../../notes/phase92/Binary/). Line numbers below refer to that revision. This is an independent agent review. Cross-model review is not independent human peer review. The infinite arguments are **Paper proof** using the cited Phase 90–91 inputs. The **Finite certificate** and independent checks certify only their finite inputs. No Lean verification is claimed.

## Findings

### Blocker

None. The counterexamples below leave a genuine structural restriction for the dispatch.

### Major

1. **The non-Fermat implication fails** (README lines 21, 282). A non-Fermat prime can divide a Fermat number. Take $r=641$, prime by trial division through 25. Then $2^{32}\equiv-1\bmod641$, so the order is 64, while $2^{640}\bmod641^2=257683\ne1$. Thus $r$ is non-Wieferich and $P=64\cdot641^{e-1}$ for $d=641^e$. With $p=5$, $Q=64d$ and even $P\mid Q$. The only shared prime fails the order test. For example $1117099111433081/3462901399654432\in I$ is reduced with $e=5$. The obstruction to the inference persists for arbitrarily large $e$. This refutes the arithmetic premise, without asserting any tie. Keep the explicit order condition. For prime powers, an odd factor of the order suffices. The odd-$a$, $p=0$ non-Wieferich corollary is valid since the order is greater than one and divides $r-1$. Also restrict the conclusion to the rational minimizing cuts of Theorem 4. The proof does not cover arbitrary rational cuts in $I$.

2. **The twin test assumes a false shape of $G$** (README lines 32, 304, 328–329 and verify.py lines 284–304). At $t=1/3$, the orbit of $2/5$ is $2/5,4/5,3/5,1/5$ with costs $(8,2,6,4)/15$. Hence

   ~~~math
   G_{1/3}(0)\ \ge\ C(1/3,2/5)
   =\frac{8+2/2+6/4+4/8}{15(1-2^{-4})}
   =\frac{176}{225}=\frac{16}{21}+\frac{32}{1575}.
   ~~~

   Both proposed lines at zero give only $16/21$. Their intersection cannot be the claimed single switch. CHECK 03 sets the switch to zero and checks a convex combination. The resulting secant and valuations are algebraically correct, but the purported single kink contribution and merge interpretation have no such justification. Keep the genuine endpoint tie, report the convex combination as a secant identity, and add the exact $2/5$ control. A freely sliding isolated kink is also no model for moving one of several constrained kinks across the whole interval.

3. **The residual case is not exhaustive** (README lines 22, 310–318). The argument leaves open even preperiodic sets satisfying the size and divisibility bounds, late cyclic singletons passing the digit test, multiple cyclic and mixed sets. An early cyclic summand vanishes modulo the stated power of two, which says nothing about any other summands. Coprimality removes the shared-prime test while the full merge congruence remains necessary. With shared primes the required multiplicities are prime powers, not just their radicals. The clearance estimate gives a lower bound on agreement, with no proof of departure at that scale or of a kink attaining the bound. Describe an early singleton as one unresolved scenario. The missing comparison is still global equality or strict separation of the top scores across **all** surviving opposite-drift configurations. The cusp rules out sufficiently small descent at the specified cut. It cannot rule out every return-map argument or prove a tie exists.

### Minor

1. **Make the variable budget explicit** (lines 116, 158–172, 196, 272). The strict inequality with $(n_0+404+j)\delta$ can be equality at the floor endpoint in the displayed estimate. Use the strict tail bound or the measured $181/5>36$ margin. The fixed $N$ comparison only runs through $N$. Include the $Q>N(\delta)$ calculation below and apply the return proof to a threshold-free first $Q$ steps to avoid circularity. It is the action sequence and maximizing slope that are constant between kinks. The states translate with $L$.
2. **Separate local and global scope** (lines 333–334). The signs at $t_5,t_4$ exclude both endpoints of the minimum on the closed interval between them. Compactness gives an interior local minimum there. No global bracketing follows. Theorem 1 assumes a minimizing cut, so the independent rejection of $z_4$ at $t_4$ comes from GF-650 A1. Line 307's cyclic bound controls $d\,2^{P-\ell_{\min}}$, with no uniform doubled exponent for $d$ alone.
3. **Narrow the verifier labels** (verify.py lines 231–264, 372–380, 457, 574–615 and README §6). Six cuts receive orbit checks. Only the four with $P\le20$ receive all-pairs checks. The other two use a residue check after construction of $2^P$ in sweep_pieces. The residual samples are $m=3,4,5$, the wrap tests are finite truncations, and the cusp signs are synthetic. CHECK 06 uses $\ell<\min(P,12)$ and $M=\min(40,2P)$. The lower-lift guard should compare $-0.55-2$ with the lower boundary to exclude a third lift throughout the arc. The stronger inequality holds. The optional 22-step check traces a predecessor path without testing uniqueness of every inverse. None of these diagnostics supplies a universal proof.

## Proof audit

**§1 · Passed.** GF-650 supplies localization, exclusion of orbit and mesh endpoints, the common side of $w$, opposite active drifts and the active no-threshold result. For $i<p$ reduction leaves an odd unit numerator over $2^{p-i}d$. For $i=p+\ell$ the denominator is $d$ and the numerator is $2^\ell a\bmod d$. Order $P$ makes the cyclic residues distinct. The weights are $2^{-i}$ and $2^{P-\ell}/(2^pB)$, summing to 2 including $p=0$. Crossing $b$ increases the slope by its weight and decreases the intercept by weight times $b$. This proves $b_{r,s}=-\Delta\beta/\Delta L$ over all intervening points. Equality of the two extended scores alone does not imply global activity. Maximizing over all lines and all endpoints gives $(1+t)\Psi$ before minimization in $t$.

Across a pair the drift difference is $z_s-z_r-c/P$. With no cyclic residue in the **full** hull, the common count $a_0$ forces $a_0/P$ strictly inside by opposite signs. Its reduced denominator is at most $P$, hence $P>2^{66\,068\,480}$. A single cyclic-free subinterval without opposite signs cannot invoke this jump. With $c>0$ the claimed sign reversal for opposite drifts uses strict width $<c/P$. The common prefix gives strict width even at $P=2^{N(\delta)}$ since the endpoints are nondyadic.

**§2 · Passed with the budget details above.** Put $F=N(\delta)$ and $H_b=F-40$. Distinct reduced cuts give $\delta\ge1/(520192q)$, hence

~~~math
F<\rho/\delta\le (36/127)q<Q.
~~~

For $n_0\le40$ the worst-case floor at $E=549/71494644084506624$ is $70\,963\,703$ before subtracting $n_0+404$. For $n_0\ge41$, use $\rho/\delta\ge100\rho\,2^{n_0}$, already sufficient at 41 and doubling per step. Agreement of indicators through $n_0$ and the strict tail estimate give $|L-L_0|<(n_0+401)\delta$ also between extreme tilts. Adding $j\delta+3\delta$ keeps the displacement strictly below $\rho$ through $j=F$ in both directions. This also justifies replacing $N$ by $F$ in the rational hull comparison with $w$.

I independently iterated all $1\,040\,384$ reference states. In units of $1/66064384$ I obtained the four minima $181/5,\ 49462722036407/2614631,\ 454/5,\ 181/5$ in the stated order, exact closure and the stated 64-bit suffix. The 40-phase maximum gap is $151203/520192$ before adding $80E$. The open arc has just the two lifts throughout $I$, since $\alpha+h-4>-2.55$ and $\alpha+h<1.50$. Actions 0 and 2 coalesce in one step there.

For each $0\le k\le H_b$, the shadow at $-(k+40)$ and the actual state at $Q-k-40$ have equal phase. They coalesce by step 40, with no tie after coalescence by strict shadow clearance. At $k=0$ this proves return even if only the first period was specified. The other $k$ fix every trailing action. This applies equally to intermediate non-kink tilts. The finite linear tilt term contributes only $O(|\epsilon|)$ to the endpoint variation in A1. Thus the same zero-mean slope condition gives $sh\in2\mathbb Z$ for any such maximizing word of least period $s$, so $Q\mid s\mid Q$.

In $\mathbb Z_2$ the correct expansion is

~~~math
w=-W_R(1+2^R+2^{2R}+\cdots),\qquad
z\equiv-N_L\pmod{2^{H_b}}.
~~~

Concatenation is anchored at the right edge. The two minus signs agree, including a partial final copy. No $R\mid Q$ hypothesis or cyclic shift is needed. The suffix gives $7z\equiv4$ modulo $2^{57}$ and failure modulo $2^{58}$.

**§3 · Passed.** The first-period threshold equations give finitely many candidate kinks. Off them, return repeats the unique word. Integrating the slopes with the leftmost as baseline gives

~~~math
-\Delta\beta=\Delta L\,z_r+\sum_j(L_s-\xi_j)(z^{(j+1)}-z^{(j)}).
~~~

Each $2^p\xi_j$ is integral at 2 by the odd threshold denominators. The preperiod terms of $2^pL_s$ are $c_i/d$ minus an integer, and the cyclic terms have odd denominator dividing $dB$. Each jump in $2^p\Delta L$ is even. Subtracting $w\Delta L$ and multiplying by $2^p$ therefore kills every term modulo $2^{H_b}$ independently. Clearing the odd $dB$ gives exactly

~~~math
B\sum_{i\in S_{\rm pre}}(c_i-2^{p-i}dw)
+\sum_{\ell\in S_{\rm cyc}}2^{P-\ell}(c_{p+\ell}-dw).
~~~

Only the preperiodic numerators survive modulo 2. In the pure preperiod case each is $a$ modulo $2^{\min(p-i_{\max},H_b)}$, giving the stronger count condition. All deviations from $w$ have the same strict sign. After clearing $2^R-1$, the absolute nonzero integer is at least $2^{H_b}$ and less than $2^{R+p-i_{\min}+1-F}d$. Thus $2^{p-i_{\min}}d>2^{133177303}$ and $i_{\min}\ge40$ gives $q>2^{133177343}$. The pure cyclic version replaces $p-i_{\min}$ by $P-\ell_{\min}$. For a singleton cancel exactly $2^{P-\ell}$ when $P-\ell<H_b$. Iterating $c_i=2c_{i-1}-d b_{i-1}$ gives the same negative suffix sum as for $w$, with cyclic indices modulo $P$. The odd $d$ cancels. This forces the stated 3-bit and 58-bit tests at their respective depths.

**§4 · Main congruence passed.** At a kink use the two one-sided itineraries. Before a split the incoming state increases with unit slope. Both forced continuations return to the same state, so subsequent splits again compare the lower and upper words in that order. Each threshold phase occurs at most once per period. Strict shadow clearance passes to the one-sided limits near both ends. A merge cannot straddle the seam since the final actions differ and the two terminal bands agree. The word differences are $17-12=5$ and $105456785-76695844=28760941$. Consequently the contribution to the numerator of the slope jump is $m_\theta 2^{Q-m-\ell_\theta}$ per event, with nonnegative shift.

Multiplication by $Bq(2^Q-1)$ leaves $(2^Q-1)c a$ on the left modulo $d$, and zero from $Bq\Delta L$ on the right. In each event $Bq m_\theta\xi_j$ is an integer multiple of $B$, while $Bq m_\theta L_s\equiv m_\theta Pa\bmod d$. Cancel only the unit $a$. This gives exactly Theorem 4 with no division by $m_\theta$, no assumption $P\mid Q$ and no invertibility required of $2^Q-1$ globally. At a shared prime $r$ whose order does not divide $Q$, this factor is a unit modulo every $r$-power. Reduction modulo $r^{\min(v_r(d),v_r(P))}$ proves the stated count divisibility. See Major 1 for its scope.

**§5 and stress inputs · Cusp passed.** Use the positive drift witness on the right and negative drift witness on the left in GF-650 A1. Since $n=\log_2(1/|\delta|)+O(1)$, division by the positive normalization gives the two claimed positive lower limits. This proves strict local minimality. The twins have positive drifts $2/7,1/14$, genuine score $4/9$ by the Phase 90 upper certificate, and nonadjacent barycenter $4/9$. The single-kink assertion fails separately. The preperiod, period and count triples are $(12,7,4),(624,58,33),(5,51,29)$ for $T,t_5,t_4$, with signs negative, negative, positive. The 62-cycle counts $(41,20,1)$ give $62t_4-20>0$. The finite kink residuals and wrap samples reproduce with the scope in Minor 3.

## Isolated replay and independent finite controls

On Windows AMD64, CPython 3.13.13, I copied only verify.py into a fresh temporary directory and captured raw output from `python -I -B verify.py` and `python -I -B -O verify.py`. Both completed in about 1.1 seconds each, exit 0, empty stderr, 671 bytes LF, identical to expected.txt. All eight rejection calls passed. Independent AST inspection found zero asserts, true divisions, float or complex literals or builtin references. Arithmetic inspection found integer and Fraction operations. No separate manifest was written under the one-file review constraint.

| Observed input or output | SHA-256 |
| --- | --- |
| verify.py before and after both runs | f2edf506d287c02630e26547b73f427faeb02c1db32febfda0455b76623de2b6 |
| expected.txt and both stdout streams | 6dca7c11dac657cb0b2bceb8cc93c9f469e093e78e13321a98ef729f2e76d39f |
| .gitattributes | a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9 |
| README.md | 3de119c5463cf30a04c61ca551155b18c2537894cbb11d68f806ff7ede0116c5 |

I independently interpolated the negative sweep from its exact kernel sums at successive vertices and compared all line intersections with direct weighted averages. All 324 pairs passed, including both arithmetic residues, on $1/3,5/12,7/40,13/35,10/31,T$ (3, 10, 28, 78, 15, 190 pairs).

I also ran the threshold translations as an algebraic model outside $I$, without assuming optimality there. At $26385/81791$ and $141424/438401$, both $L_0$ and $L_0+10(t-T)$ returned after $Q=81791,876802$ respectively and matched 23,130 and 124,217 trailing actions and modular bits. At $1368857/4243327$ and $L_0$, $Q=4243327$ is not a multiple of $R$. The last 1,202,778 actions agreed across the reference seam. Modular inversion and integer cross-multiplication agreed using the original $R$-bit numerator and denominator. Doubling the numerator word while retaining the old denominator failed as expected. Both lifts synchronized in 40 steps at offsets $0,1,39,40,57,58,R-1,R,R+1,1202778$. As a small wrap check I tested all nonconstant reference words of lengths 2–8 against their repeated suffixes of lengths $Q=3$–12 with $R\nmid Q$, at depths $1,Q-1,Q,Q+1,Q+R+2$. Digit agreement and the rational congruence agreed in every case.

**Disposition.** Retain the conditional arithmetic restrictions after the revisions above. Uniform cross-piece exclusion, existence of a rational minimizing tie, irrationality of the minimizing coordinates or value, and uniqueness remain **Open**.
