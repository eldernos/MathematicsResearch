# Euler’s number. Dyadic floors and ternary successors

1. **Quantified goal.** For \(e=\exp(1)\), let \(p_n\) be the nearest integer to \(2^n e\), \(C_n=2^n|2^ne-p_n|\), and \(N=n+1\). Classify bounded limits through doubled magnitude 289, test a proportional loss in binary run length, and distinguish digits in late ternary windows.
2. **Strongest prior result.** Phase 53 gave \(\liminf C_n\ge73/2\) and a floor of \(79/2\) for rounding down or off \(n\equiv8\bmod5544\). The possible \(73/2\) branch had \(k\equiv386\bmod4096\). The Lean development proves the \(9/2\) global and \(15/2\) positive floors, Padé distance identities, the \(5/2\) smooth-denominator floor, and a transition in every sufficiently late ternary window \([n+1,2n]\). [Phase 53 proof](../phase53/w1-e-limit-transitions-astra.md) · [Lean statements](../../NormalityChecker/ComplementaryRadixBounds.lean)
3. **First missing implication.** The old branch required ruling out \(73D_k+D_{k-1}=2^N\) at late positive indices. The surviving equations after the present cover are \(31D_k-9D_{k-1}=2^N\) and \(7D_k-41D_{k-1}=2^N\).
4. **Proposed new input.** Join moving Jacobi-symbol witnesses on their common index residues. Refine a prime projection with its square and factor a large exponent period into successive small lifts. For ternary runs keep the sign, numerator parity and the actual successor tail in the lattice estimate.
5. **Closest counterexample.** \(73D_2+D_1=512\). BA-242 gives arbitrarily late congruence solutions for every fixed modulus. The analogous product-105 seed is \(7D_2+15D_1=64\). A binary word with consecutive starts \(n_{i+1}=2n_i-\lceil B\log_2 n_i\rceil\) still has \(\log_2 X+O(1)\) transitions through \(X\). [BA-242](../../docs/atlas/barriers.toml)
6. **Smallest worthwhile success.** **Paper proof** with a **Finite certificate**. The product-73 equation has just the positive-index solution \((k,n)=(2,8)\). The global and rounding-down floors are \(279/2\), the rounding-up floor is \(297/2\), and the floor outside two shift classes is \(295/2\). Eventually (ineffective threshold), a run of \(n-1\) ternary zeros forces the following word \(21\), and a run of \(n-1\) ones forces \(02\) or \(22\). The valuation proposal requires height coefficient at least 2.

Wave I, W1-E. Base revision **7e0812e972c416fdc47b9e98d7b6292c8d66d113**. Fractional digits have one-based positions. In each asymptotic floor \(L\), for every positive \(\varepsilon\) the quantity exceeds \(L-\varepsilon\) at all sufficiently large admissible shifts. Attainment requires a separate argument.

## 1. The two late branches

Put \(D_0=D_1=1\), \(D_{k+1}=(4k+2)D_k+D_{k-1}\), and \(F_{a,b}(k)=aD_k+bD_{k-1}\). Reflection gives \(D_{-j-1}=-D_j\) for \(j\ge0\). Write \(R_k=D_k/D_{k-1}\) and \(\sigma=(-1)^{k-1}\). Every \(D_k\) is odd, and \(\gcd(D_k,D_{k-1})=1\).

**Paper proof.** Suppose \(n\to\infty\), \(p_n\) is odd and \(C_n\le U\) for fixed \(U\ge1\). The adjacent Padé lattice gives \(k\to\infty\), odd \(a,b\), and
\[
 F_{a,b}(k)=2^N,\qquad
 \left|2^n(2^ne-p_n)-\sigma ab/2\right|<64U^2/k .
\]
The coordinates are nonzero eventually. Boundedness gives finitely many pairs. We can pass to a fixed pair and parity. Then \(a>0\) because \(D_k/D_{k-1}\to\infty\), and \(\gcd(a,b)=1\) because any common odd divisor divides \(2^N\). The positive sign of \(2^N\) thus handles simultaneous sign reversal. For even \(k\), high divisibility requires \(b\equiv a\bmod8\). For odd \(k\) it requires \(a+b\equiv0\bmod64\), on either class modulo four. These follow from \(R_k\equiv-1\bmod8\) on even indices and \(R_k\equiv1\bmod64\) on odd indices. In all cases \(\sigma ab\equiv-1\bmod8\). [Lattice estimate](../../NormalityChecker/ClassicalDigitObstructions.lean) · [Parity and root formulas, §§1–3](../phase53/w1-e-limit-transitions-astra.md)

**Kernel-verified input.** The prior \(9/2\) floor excludes limit magnitudes with \(|ab|<9\). For distinct indices in one branch, \(v_2(R_k-R_t)=c+v_2(k-t)\), with \(c=2\) on even indices and \(c=4\) on each odd class modulo four. Thus a solution with \(N\ge16\) lies at a unique index residue modulo 4096 on its branch. For the residue represented by zero one may use 4096 or the reflected extension in Phase 53. The new checker enumerates the three finite domains at precisions 14 and 16. [Lean distance and floor theorems](../../NormalityChecker/ComplementaryRadixBounds.lean)

**Finite certificate.** For \(9\le|ab|\le289\), the primitive, parity-admissible roster has **272** members, comprising 232 even-index pairs and 20 pairs on each odd index class. The 351 stored cover stages leave exactly the following projections. A surviving projection is a necessary condition.

- \((a,b)=(31,-9)\), \(k\equiv1382\bmod4096\), \(N\equiv5\bmod110880\), signed limit \(+279/2\). The reflected seed has \(F(-2)=32\).
- \((a,b)=(7,-41)\), \(k\equiv3076\bmod4096\), \(N\equiv12\bmod110880\), signed limit \(+287/2\). The positive seeds are \(F(4)=4096\) (and small solution \(F(2)=8\), \(N=3<14\)).

There are 56 roster members through 73, 58 through 79 and 238 through 255. All 40 odd-index branches through 289 are excluded. Nonprimitive odd pairs cannot supply a power of two. Products \(\equiv3,5\bmod8\) fail the parity tests before any prime-image test. In particular the factor pairs at 81 include no missing primitive \(3\)-multiple pair, and 83 and 85 require no moving row. [Literal witness tuples and independent roster generator](../../scripts/phase54_w1_e_astra.py)

**Even nearest numerators.** Write \(2^n=2^vQ,\ p_n=2^vP\), with \(P\) odd in lowest terms. On any bounded subsequence, \(Q\to\infty\). Otherwise a further subsequence would fix \(Q\), for which \(\|Qe\|>0\), and the factor \(4^v\) would diverge. The integer \(P\) is nearest to \(Qe\), and
\[
 C_n=4^v Q|Qe-P|.
\]
The odd-numerator argument alone first gives the reduced floor \(279/2\). Hence the floor on even numerators is at least \(558\), for both signs together. This covers unbounded cancellation too.

**Paper proof, consequences.** Both surviving products have positive signed error. The signed spectrum and the reduction give:

- \(\liminf C_n\ge279/2\) globally and on rounding-down shifts \(2^ne-p_n>0\).
- Off \(n\equiv4\bmod110880\) the floor is \(287/2\). Off both \(n\equiv4,11\bmod110880\) the floor is \(295/2\).
- On rounding-up shifts \(2^ne-p_n<0\) the floor is \(297/2\). Above 289 the next possible doubled positive limit is 295 and the next possible magnitude of a negative limit is 297.
- The old exceptional class \(n\equiv8\bmod5544\) now has floor \(295/2\), since \(5544\mid110880\). Its complement includes both new exceptional classes and has the global \(279/2\) bound.
- Eventually (ineffective threshold), every binary run starting at position \(n+1\) has length at most \(n-8\), since \(C_n<2^{n-H_n}\) and \(279/2>128\).

For either surviving pair, infinitely many positive-index solutions would attain its stated signed limit. Indeed put \(q=F/2,\ p=(aE_k+bE_{k-1})/2\), where \(E_0=1,E_1=3\) and \(E\) obeys the same recurrence. The determinant gives \(E_kq-D_kp=\sigma b\), so \(p\) is odd when \(q\) is even. Since \(q/D_k\to a/2\) and \(D_k|D_ke-E_k|\to0\), the signed scaled error tends to \(\sigma ab/2\) and \(p\) is eventually nearest. The necessity follows from the finite roster. **Open.** Neither pair is known here to have infinitely many positive-index solutions.

## 2. Why the fixed-modulus counterexample survives and the actual equation fails

**Paper proof.** For each odd prime \(p\mid k-r\), the reversed Padé sum gives \(D_k\equiv(-1)^{k-r}D_r\bmod p\), including reflected anchors. Indeed the \(\ell\)-th term of \((-1)^kD_k\) is \((-1)^\ell\binom{k+\ell}{2\ell}(2\ell)!/\ell!\). Terms with \(\ell\ge p\) vanish modulo \(p\), and the remaining terms can equivalently be written as a product of \(2\ell\) consecutive linear factors divided by \(\ell!\), a unit modulo \(p\). Reflection preserves that product. The same argument at \(k-1,r-1\) gives the interpolation for \(F\). Let \(G=(-1)^{k-r}F(r)\) and \(w=(k-r)/2^t>0,\ t=v_2(k-r)\). For every solution with \(k>r\),
\[
 (G/w)_J=(2/w)_J^N .
\]
The equation implies \(\gcd(G,w)=1\). After discarding square factors of \(G\), the symbol is determined by \(w\bmod8\) and the residue of \(k\) modulo each odd prime in its square class. Every used shift satisfies \(t+3\le12\). **External input.** These are Jacobi multiplicativity, quadratic reciprocity and the supplementary laws. [Jacobi reciprocity and supplementary laws](https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html)

**The product-73 witness.** The first stage gives \(k\equiv386\bmod4096,\ N\equiv9\bmod5544\). Lift the exponent to \(238392=43\cdot5544\). The fixed images modulo \(173,431,947,1033,1549\) reduce the 43 lifts to 32, 20, 16, 9, and finally one, namely \(N\equiv9\bmod238392\). Hence the projections modulo \(3,5,173\) are respectively \(\{2\},\{0,2\},\{2,84\}\).

At \(r=-2\), \(G=-80,\ t=2,\ w\equiv1\bmod8\). The symbol forces \(((k+2)/5)=1\), leaving \(k\equiv2\bmod5\). At \(r=3\), \(G=-5190=-2\cdot3\cdot5\cdot173\) and \(w=k-3\equiv7\bmod8\). Reciprocity gives
\[
 ((k-3)/3)\,((k-3)/5)\,((k-3)/173)=+1.
\]
The first two factors equal \(-1,+1\). At 173 the two possible arguments are \(-1\) and \(81\), both squares. This is impossible for \(k>3,\ N\ge16\). In particular all \(k\ge10\) are covered by size. Direct recurrence through \(k=9\) gives the unique positive-index solution \(k=2,\ N=9\). At \(k=2\) the second moving modulus would be negative.

**BA-242 control.** For any fixed \(2^M m\), \(m\) odd, choose a late even index in the root class modulo \(2^{\max(M,3)-2}\) and simultaneously in the index class of 2 modulo \(m\,\mathrm{oddpart}((m-1)!)\). The latter preserves \(F\equiv512\bmod m\) by the reversed-sum argument. Choose \(N\ge M\) congruent to 9 modulo the order of 2 modulo \(m\), omitting this condition if \(m=1\). Both \(k,N\) can be arbitrarily large. The obstruction above uses a Jacobi condition with positive denominator depending on \(k\). [Universal fixed-modulus proof, §4](../phase53/w1-e-limit-transitions-astra.md)

**The entire product-79 cover.** The two primitive admissible pairs are \((1,-79),(79,-1)\), both even-index. In each case the image modulo 3 requires \(N\) odd, the image modulo 7 requires \(3\mid N\), and the image modulo 13 requires \(N\bmod12\in\{0,1,5,8,11\}\). The first two conditions leave \(3,9\bmod12\), exhausting both branches.

**The product-105 witness at \(r=7\).** The difficult pair is \((7,15)\), with \(F(2)=64\). Its index seed is \(2258\bmod4096\). The stored fixed images first force \(N\equiv6\bmod1441440\). The order of 2 at \(p=39360773\) divides \(p-1=4\cdot11\cdot29\cdot109\cdot283\). Lift separately by \(29,109,283\), preserving just 6 at each stage. Thus \(N\equiv6\bmod1289458890720\) and \(2^N\equiv64\bmod p\). Streaming the complete index period gives precisely \(k\bmod p\in\{2,28584002\}\). Both have \(((k-7)/p)=-1\). Yet \(G=-2p,\ w=k-7\equiv3\bmod8\), and \(N\) is even. Reciprocity requires \(((k-7)/p)=+1\). This excludes the last product-105 branch.

**How to replay any other row.** The stored tuple gives the input period and its classes, the refined period, the fixed moduli, the moving anchors, prime-square refinements, and the expected surviving classes. The verifier generates every lift. For each odd modulus \(q\) it walks all \(q\) indices of the required parity in a \(2q\)-step cycle and checks the return of the recurrence pair. The recurrence coefficients return as well. When an anchor prime is refined to \(p^2\), it projects the full matching index list back modulo \(p\). For each anchor it enumerates all relevant index tuples, constructs a positive CRT representative and evaluates the Jacobi symbol directly. Anchors that share a prime must agree on its index residue. This is an existential join of finite relations. No greedy removal order or unrecorded search state enters the proof. Each stage independently replays its complete declared input and checks its output. The dependency check composes the stages from the universal class in both record orders.

## 3. Growing coefficients and actual binary starts

**Paper proof, necessary height coefficient.** If the proposed uniform bound
\[
 v_2(F_{a,b}(k))\le Ak+B\log_2(2+|a|+|b|)
\]
holds for every nonzero form with odd coordinates, then **\(B\ge2\)**. The same necessity holds for primitive odd pairs. For large \(k\), choose \(H=2^s<D_{k-1}\) with \(H\ge D_{k-1}/2\) (the denominators here are odd). The \((H+1)^2\) pairs in \([0,H]^2\) map into \(2^{2s}\) residues of \(F\). A collision produces a nonzero vector with coordinates at most \(H\) in magnitude and \(2^{2s}\mid F\). It cannot give \(F=0\), whose primitive vector is \((D_{k-1},-D_k)\). Neither coordinate vanishes, since the other would be divisible by \(2^{2s}>H\). Divide both by their common \(2^t\), with \(t\le s\). The remaining form is even and its two coordinates are odd. Removing their odd gcd preserves valuation and decreases height. A bound with \(B<2\) would also hold with some \(1<B'<2\) in place of \(B\), giving
\[
 (2-B')s+(B'-1)t\le Ak+2B'.
\]
The recurrence gives \(s/k\to\infty\), a contradiction. This constrains the proposed law without proving it for \(B=2\) or for any larger \(B\).

**Paper proof, adjacent-index inequality.** At consecutive Padé indices write the primitive coordinate pairs as \((a,b),(c,d)\) with heights \(H=\max(|a|,|b|)\), \(H'=\max(|c|,|d|)\). Put \(u=(4k+2)c+d\) and \(\Delta=ac-bu\). Then
\[
 cF_{a,b}(k)-bF_{c,d}(k+1)=\Delta D_k .
\]
If \(\Delta\ne0\), the lesser valuation is at most \(\log_2((4k+4)HH')\). If \(\Delta=0\) the two primitive rows \((a,b),(u,c)\) agree up to sign because the transfer is unimodular. Distinct powers of two at two actual starts exclude this case. Consequently two such starts with consecutive Padé indices cannot both have tiny coordinate heights. For nonconsecutive indices the transfer-product entries can be as large as the denominator ratio, and the determinant argument loses this restriction.

**Paper proof, an average over indices.** For integer \(K\ge2\), height \(H\ge1\), and precision \(M\ge\lceil\log_2 K\rceil+5\), at most \(3(2H+1)^2\) indices in \([K,2K)\) have a nonzero odd-coordinate form of height at most \(H\) divisible by \(2^M\). For a fixed pair each of its at most three root classes has period at least \(2^{M-4}>K\). Sum over pairs. Thus polynomial heights \(H=o(\sqrt K)\) give a zero-density exceptional set of **Padé indices**. The actual transition starts could sample this exceptional set.

**Paper proof (equivalence); the positive-average hypothesis is Open.** Let \(n_i\) be successive actual late binary starts and \(\ell_i=\log_2(2n_i/n_{i+1})\). The floor makes \(\ell_i\ge0\) eventually. Telescoping gives \(\log_2 n_j=\log_2 n_1+j-1-\sum_{i<j}\ell_i\). Since the transition count differs by \(O(1)\) from \(j\) between consecutive starts and \(n_{i+1}\le2n_i\), a leading lower coefficient strictly above 1 is equivalent to
\[
 \liminf_{j\to\infty}\frac1j\sum_{i<j}\ell_i>0 .
\]
A fixed proportional deficit on positive lower density of the **actual starts** suffices. In the model \(n_{i+1}=2n_i-\lceil B_0\log_2 n_i\rceil\), take large \(n_1\); then \(n_{i+1}\ge3n_i/2\) and \(\ell_i=O(\log n_i/n_i)\) is summable. This model satisfies the additive run cap, can have arbitrarily high fixed polynomial lower bounds for its scaled errors by choosing \(B_0\) large, and supplies no law coupling its starts to consecutive Padé indices. Neither the adjacent-index estimate nor the index-density estimate supplies the missing positive average. A uniform linear-plus-log bound would supply it by the argument in Phase 53, §6. **Open.** No improved binary leading coefficient is claimed.

## 4. Which ternary digit follows a long run?

Write \(x_n=\{3^n e\}\). The smooth-denominator lattice estimate for \(q=3^n\) or \(2\cdot3^n\) gives, on any bounded-error subsequence, \(2q=aD_k+bD_{k-1}\), same-parity nonzero coordinates and signed limiting product \(\sigma ab/2\). Both signs have absolute limiting magnitude at least \(5/2\). This last floor is **Kernel-verified**. When \(q=2\cdot3^n\) approximates a middle run, \(p=2\lfloor3^ne\rfloor+1\) is odd, so the coordinates are odd. [Smooth-denominator lattice calculation, §5](../phase53/w1-e-limit-transitions-astra.md) · [Lean smooth floor and repeated-digit estimate](../../NormalityChecker/ComplementaryRadixBounds.lean)

**Paper proof, sign asymmetry.** For odd coordinates, write \(u=D_{k-1}\), so \(2q\equiv u(\sigma a+b)\bmod8\). Multiplying by \(\sigma a/u\) modulo 8 gives \(1+\sigma ab\). For \(q=3^n\) this forces \(\sigma ab\equiv1\bmod4\). For \(q=2\cdot3^n\) it forces \(\sigma ab\equiv3\bmod8\). At an endpoint with both coordinates even, \(ab\) is divisible by four. In particular, for \(q=3^n\) a negative signed limit of magnitude less than \(7/2\) is impossible. The smooth floor and same parity would leave only magnitude \(5/2\), whose doubled signed product \(-5\) violates the congruence.

Let \(H\) be the run beginning at fractional position \(n+1\), allowing \(n+1\) to fall inside a run. Lean already gives \(H\le n-1\) eventually for all three digits. Eventually (ineffective threshold, because the liminf floor and compactness argument yield no computable \(N_0\)), one has the following stronger conclusions.

- **Twos.** \(H\le n-2\). Otherwise \(q=3^n\) rounds up with scaled error of magnitude less than 3, contradicting the negative \(7/2\) floor.
- **Zeros.** If \(H=n-1\), the next two digits are \(21\). With \(t=\{3^{n+H}e\}\), the positive scaled error is exactly \(3t\), bounded by 3. The same-parity lattice and the smooth floor leave only limit \(5/2\), hence \(t\to5/6\) along any unbounded sequence of these starts. This lies in the interior of the ternary cylinder \(21\).
- **Ones.** If \(H=n-1\), the next two digits are \(02\) or \(22\), so the second following digit is **2** in both cases. Here \(x_n=1/2+3^{-H}(t-1/2)\), and the signed scaled error for \(q=2\cdot3^n\) at the odd numerator is \(12(t-1/2)\). Its magnitude is at most 6. The doubled signed limits congruent to 3 modulo 8 with magnitude between 5 and 12 are \(-5,11\). Thus \(t\) approaches the set \(\{7/24,23/24\}\), in the interiors of \(02,22\). Compactness makes the assertion eventual, including the case of finitely many such starts.

**Open.** Infinitely many extremal runs would yield named digits on unbounded windows, but their recurrence is unknown. A missing-digit tail can alternate frequently while staying far from the rational centers \(0,1/2,1\). For an explicit control omit any chosen ternary digit, call the others \(u,v\), and concatenate \(uv\) except at powers of two in the block index, where one uses \(vu\). The block sequence makes the real irrational, and every run has length at most two. Every tail avoids the interiors of \(000,111,222\), giving \(\min(\|3^n x\|,\|2\cdot3^n x\|)\ge1/27\). Both scaled errors therefore grow exponentially on this control. Lower bounds at the two denominator sequences alone cannot force a global named digit. An unconditional result for infinitely many \(1\)s, for example, would follow from infinitely many \(\{3^ne\}\) in \([1/3,2/3)\); that orbit assertion remains missing.

## 5. Replay, self-review and Wave II handoff

**Finite certificate.** The standalone verifier reads its own source and uses standard-library integer arithmetic. Its AST audit rejects true division, assertions, inexact literals and the float and complex constructors. The proof uses complete periodic residue images, including the 39,360,773-element index image for product 105. The program separately checks both small positive seeds, the reflected seed, examples of BA-242, the ternary signed residues, transfer determinants and an exact logarithmic-defect control. The Phase 53 script referenced in the brief is present under its repository name [phase53_e_limit_transitions_astra.py](../../scripts/phase53_e_limit_transitions_astra.py).

Verified locally on Windows 11 AMD64, CPython 3.13.13, from the repository root:

~~~powershell
python -I -B scripts/phase54_w1_e_astra.py
python -I -B -O scripts/phase54_w1_e_astra.py
~~~

Both processes exited 0. Direct byte comparison found identical 353-byte ASCII stdout with LF line endings and empty stderr. Script SHA-256 before and after the runs was **4b562bde7a5e6fccd4526834d9ff96b962aac95c5dcd397e9f46eb709887f8ee**. Both stdout hashes were **785fcc1f91821042915d923a1363a23ded5b93003c69ac8766f611ce695f8131**. Both stderr hashes were **e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855**.

**Self-review.** For the claim that \(F_{73,1}\) has exactly one positive-index power of two, the verdict is **proved as written** with the finite computations above. The sign at \(k-3\), repeated prime factors of the moving denominator, the positive CRT lift, common index residues across anchors, every parity and ordered divisor, and both directions of the limit criterion were checked. The original search combined local Legendre signs; the replay uses the Euclidean Jacobi algorithm on actual positive CRT representatives. The new floors, ternary successors and height obstruction have **Paper proof** evidence. Their Lean inputs are labeled above. These results have received self-review only. Cross-model review is not independent human peer review.

The prepared **P54-E-MovingMod** batch gives both surviving branches, finite and reflected seeds, prime-square refinements, and candidate moving anchors through \(|r|=20\). It asks for full index projections and order-factor lifts before removing a branch. No Hail run is represented by this handoff. Manifest SHA-256 is **08ce6cae0f3010de2e99538eb2ffcbb9f02752b88dfe3710e7089170e26844a5** (updated from `d8f5c2f2...` per `R1-E-Opus` M3 to include anchors `-3, 3` in `anchor_indices`). [Wave II batch specification](manifests/euler-moving-mod-batch.json)

