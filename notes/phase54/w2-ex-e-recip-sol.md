# Euler reciprocity across dyadic and ternary denominators

**Paper proof with finite certificates.** The dyadic floor increases to \(287/2\) globally and on rounding-down shifts. The pair \((31,-9)\) is excluded, and \((7,-41)\) remains open. The ternary floors increase to \(13/2\) at \(q=3^n\) and \(29/2\) at \(q=2\cdot3^n\). Eventually (ineffective threshold), runs of zeros and ones beginning at position \(n+1\) have length at most \(n-2\), and runs of twos have length at most \(n-3\). A one-run of length \(n-2\) is followed by \(002\) or \(222\).

Wave II, W2-Ex-E-Recip. Base revision \(\mathtt{7e0812e972c416fdc47b9e98d7b6292c8d66d113}\). Write \(Y(q)=q(qe-p)\) for the nearest integer \(p\) to \(qe\), so that positive \(Y\) means rounding down. Each floor is a lower bound for a liminf. Attainment of the floors is open. The Wave I dyadic cover and its cross-provider review are the inherited inputs. [Wave I](w1-e-euler-astra.md) · [Wave I review](r1-e-review-opus.md) · [Wave II verifier](../../scripts/phase54_w2_ex_e_sol.py)

## 1. What the ratio determines

Put \(D_0=D_1=1\), \(D_{k+1}=(4k+2)D_k+D_{k-1}\), \(D_{-j-1}=-D_j\) for \(j\ge0\), \(R_k=D_k/D_{k-1}\), and \(F_{a,b}(k)=aD_k+bD_{k-1}\). The signed reversed Padé sum is

\[
(-1)^kD_k=\sum_{\ell\ge0}(-1)^\ell
  \frac{\prod_{i=-\ell+1}^{\ell}(k+i)}{\ell!}.
\]

Every integer index gives a finite sum. For each term, split its numerator into two blocks of \(\ell\) consecutive factors. On shifting \(k\) by \(h\), subtract the two products by changing one block at a time. Each changed block differs by a multiple of \(h\), and the other block is divisible by \(\ell!\). This proves for all integer indices \(D_{k+h}\equiv(-1)^hD_k\bmod |h|\) when \(h\ne0\). It proves the same interpolation for \(F\), including prime powers and reflected anchors. [Wave I reversed Padé sum](w1-e-euler-astra.md#2-why-the-fixed-modulus-counterexample-survives-and-the-actual-equation-fails)

**Kernel-verified inputs.** The Lean file has the 2-adic ratio distances and product-seven valuations, the exact 3-adic adjacent sum and difference valuations, and the \(5/2\) floor for \(s2^u3^v\) with fixed positive \(s\). The stronger conclusions below are paper deductions with finite certificates where indicated. [Lean statements](../../NormalityChecker/ComplementaryRadixBounds.lean)

**Lean-supported paper proof.** For distinct \(k,j\) with \(k\equiv j\bmod3\),

\[
v_3(R_k-R_j)=v_3(k-j).
\]

Indeed, let \(h=k-j>0\), \(\eta=(-1)^h\), and \(X_j=D_{j+h}D_{j-1}-D_jD_{j+h-1}\). The recurrence gives \(X_{j+1}=4hD_{j+h}D_j-X_j\). The difference of the two reversed sums at \(h\) and \(h-1\) gives

\[
X_0=-D_h-D_{h-1}=2h\eta S_h,\qquad
S_h=\sum_{\ell=0}^{h-1}(-1)^\ell\binom{h-1}{\ell}(h+1)\cdots(h+\ell).
\]

The termwise difference uses the common \(2\ell-1\) factors of consecutive products and an endpoint difference of \(2\ell\), before reindexing the sum. If \(3\mid h\), \(S_h\equiv 0!+1!+2!\equiv1\bmod3\); the remaining rising products are divisible by 3. The recurrence gives \(D_j\bmod3=1,1,1,-1,-1,-1\) on a full period. Interpolation then gives \(D_{j+h}D_j\equiv\eta\bmod3\). Thus \(X_j/h\equiv2\eta\bmod3\) for every \(j\), forwards and backwards, and both ratio denominators are units. The sign difference between \(k<j\) and \(k>j\) has no effect on the valuation. Lean already proves the unit cross-determinant factor for natural indices in \(\mathtt{pade\_three\_factor}\). It also has the specializations \(v_3(D_k+D_{k-1})=v_3(k)\) and \(v_3(D_k-D_{k-1})=v_3(k-1)+v_3(k+1)\) for positive \(k\), with infinite valuation at zero. [Lean cross-determinant and adjacent valuations](../../NormalityChecker/ComplementaryRadixBounds.lean#L1396)

The ratio is \(-1\bmod3\) at \(k\equiv0\) and \(1\bmod3\) at \(k\equiv1,2\). At precision \(3^M\), injectivity on any one index class modulo 3, and equal cardinalities \(3^{M-1}\), give a bijection onto the corresponding ratio class. For primitive \(a,b\) and \(3^n\mid F\) with \(n>0\), both coefficients must be 3-adic units. The compatible roots \(\alpha_i\in\mathbb Z_3\) above the allowed initial classes satisfy \(v_3(F_{a,b}(k))=v_3(k-\alpha_i)\) in their classes. If \(a\equiv b\bmod3\) there is one initial class. If \(a\equiv-b\bmod3\) there are two. An index parity combines independently with either root by the Chinese remainder theorem. The ratio distance across distinct initial classes need not equal the index distance. For instance \(R_1-R_2=-6\) has valuation one. The verifier uses \(M=3\) and a separate 2-adic condition.

## 2. The moving symbol and the square projection

**Paper proof.** Write the target as \(F(k)=cB^N\), with \(B=2\) or \(3\) and \(c\) supported on 2. For an integer anchor \(r<k\), put \(G=(-1)^{k-r}F(r)\) and \(w=(k-r)/2^{v_2(k-r)}\) in the dyadic case. In the ternary case also strip \(3^{v_3(k-r)}\). Interpolation gives \(F(k)\equiv G\bmod w\), so \(\gcd(G,w)=1\) and

\[
\left(\frac{G}{w}\right)_J
=\left(\frac c w\right)_J\left(\frac B w\right)_J^N .
\]

**External input.** Jacobi multiplicativity, quadratic reciprocity and the supplementary laws make the symbol depend on the positive denominator's residue modulo 8 and the odd primes of the signed square class. The verifier also checks coprimality at primes occurring to even multiplicity in \(G\). Each anchor contributes a finite relation on a full projection of the matching indices. A joint witness requires a common residue at every prime shared by its anchors. When the known index class gives too little precision to determine the stripped part and the symbols, the anchor imposes no condition. [Quadratic reciprocity and the Jacobi symbol](https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html)

**Paper proof, exact square acceleration.** For an odd prime \(p\), the Padé transfer matrix at index \(k\) has determinant \(-1\). A length-\(p\) transfer matrix modulo \(p\) sends the nonzero Padé state to its negative by interpolation. Its two eigenvalues are \(-1,1\) since the determinant is \(-1\), so the length-\(2p\) matrix is the identity modulo \(p\). Along a fixed lift \(k+2pj\), all coefficients in a block of length \(2p\) depend affinely on \(pj\). Multiplying the matrices modulo \(p^2\) gives \(M_j=M_0+jpA\), since every term with two changes vanishes. For the state \(V_j\) this yields

\[
V_j=V_0+j(M_0-I)V_0+\binom j2 pAV_0 \pmod{p^2}.
\]

Indeed \(V_j\equiv V_0\bmod p\), so in \(V_{j+1}-V_j=(M_j-I)V_j\) the right side can use \(V_0\). For each root of the target modulo \(p\), three values at \(j=0,1,2\) determine the quadratic over \(\mathbb F_p\) after subtracting the target and dividing by \(p\). Checking its discriminant, or its linear and constant cases, projects all matching lifts back to \(k\bmod p\). The program checks this procedure against full \(2p^2\)-index cycles on three small prime-square examples, then uses it on large rows. A fixed parity and index conditions modulo \(2^s3^t\) are compatible with any specified lift at an odd prime \(p\ne3\) in the ternary search, and at any odd \(p\) in the dyadic search.

## 3. Dyadic result and the remaining prime lift

**Finite certificate.** For \((31,-9)\), the inherited index is \(1382\bmod4096\) and the inherited exponent is \(5\bmod110880\). The factor-89 lift leaves \(5\bmod9868320\). The factor-1069 lift first leaves \(5\) and \(4539427205\bmod10549234080\). Modulo \(538777\), the latter has empty even-index projection. At \(r=3\), \(G=-2138=-2\cdot1069\) and \(w=k-3\equiv3\bmod8\). For the remaining exponent, the indices \(612,1067\bmod1069\) occur at prime precision. The square projection leaves just \(1067\). Its character \(((k-3)/1069)\) is \(+1\), since \(-5\) is a square modulo 1069. The factors \((-1/w)_J\) and \((2/w)_J\) both equal \(-1\), so the left side is \(+1\), while the right side is \(-1\) for odd \(N\). This proves the late exclusion.

For \((7,-41)\), the fixed exponent lifts by 19 and 281 leave \(12\bmod591988320\). At \(r=7\), \(p=28189921\), the seed target \(2^{12}\) gives the prime projection \(\{4,76822\}\) and the square projection \(\{4\}\). Here \(G=-2p\), \(w=k-7\equiv5\bmod8\), and \(w\equiv-3\bmod p\) on the square projection. Reciprocity gives \((p/w)_J=1\) since \(p\equiv1\bmod12\). Hence \((G/w)_J=-1\), while the right side is \(+1\) for even \(N\). This excludes \(N\equiv12\bmod16688103973722720\). Every other lift of \(12\bmod591988320\) remains outside this square certificate. The factor needed to expose the additional square precision is \(28189921\). The prepared Hail batch records the alternative \(r=9\), with \(p=59308553\), and auxiliary prime candidates for the square exponent lift. [Deferred batch](manifests/euler-w2-hail-batch.json)

**Paper proof.** Wave I closes every smaller admissible pair and all other pairs through product 289. Its even-numerator reduction contributes a floor of at least \(558\) by its existing \(279/2\) conclusion, which already exceeds the new targets. Hence the global and rounding-down floors are \(287/2\). The rounding-up floor is \(297/2\) from Wave I. The global floor is \(295/2\) off \(n\equiv11\bmod591988320\) and also on the excluded subclass \(n\equiv11\bmod16688103973722720\), using \(N=n+1\). **Open.** The remaining \((7,-41)\) projection prevents a global claim of \(295/2\) or \(150\). Products 295 and 297 would require their own cover.

**Controls.** The exact scan of \(1\le k\le25\) preserves \(73D_2+D_1=512\), \(F_{7,-41}(2)=8\) and \(F_{7,-41}(4)=4096\), and finds no positive-index hit for \(F_{31,-9}\) in that range. Since odd indices have \(v_2(F_{31,-9}(k))=1\) and \(F_{31,-9}(6)>2^{14}\), this connects the late exclusion to unconditional exclusion of *all* positive indices \(k\ge1\) for \((31,-9)\). The reflected seed \(F_{31,-9}(-2)=32\) remains valid. BA-242 is preserved: modulo any fixed \(2^M m\) with \(m\) odd, choose a sufficiently late \(k\) on the even 2-adic root congruent to the seed index modulo \(m\), and choose \(N\ge M\) in the seed exponent class modulo the order of 2 modulo \(m\). The signed interpolation preserves the odd congruence since \(k\) and the seed index are even. The verifier tests the three Wave I moduli for all three seed pairs. [BA-242](../../docs/atlas/barriers.toml#L3895)

## 4. Ternary roster and floors

**Lean-supported paper proof.** The adjacent Padé lattice for a bounded signed-error subsequence gives \(k\to\infty\), \(F_{a,b}(k)=2q\), \(a\equiv b\equiv p+q\bmod2\) and

\[
Y(q)=\frac{(-1)^{k-1}ab}{2}+O_U(1/k),\qquad q|qe-p|\le U.
\]

Both coordinates are nonzero for large \(q\). The Padé denominators are coprime to 6, so for \(q=s2^u3^v\) a zero coordinate would force its Padé denominator to divide the fixed cofactor \(s\). Product boundedness gives finitely many nonzero pairs, and \(D_k/D_{k-1}\to\infty\) gives \(a>0\) after fixing a pair on a subsequence. If an integer \(g\) divides \(p,q\), reduction preserves the sign and scales the error by \(g^2\). On any bounded sequence the reduced denominators tend to infinity, because each fixed denominator has positive distance to the integers after multiplication by \(e\). The kernel floor therefore excludes cancellation by 3 from all tested ternary products, whose largest magnitude is 37, since \(9(5/2)>37/2\). For \(q=2\cdot3^n\), cancellation by 2 scales the endpoint floor by 4, giving \(26\) once the endpoint floor is established. [Smooth lattice derivation](../phase53/w1-e-limit-transitions-astra.md#5-ternary-digits-and-denominators-supported-on-2-and-3) · [Lean smooth floor](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089)

For \(q=3^n\) with odd Padé coordinates, the target is \(2\cdot3^n\), and with even-even coordinates \(a=2A,b=2B\) the target for \((A,B)\) is \(3^n\). Here \(A,B\) have opposite parity and the original signed product is \(4(-1)^{k-1}AB\). For \(q=2\cdot3^n\) and an odd numerator, the coordinates are odd and the target is \(4\cdot3^n\). Relative primality follows from the Padé determinant \(\pm2\), the exclusion of cancellation by 3, and the parity normalization. Since \(R_k\equiv\sigma=(-1)^{k-1}\bmod8\), multiplying \(F/D_{k-1}\) by \(\sigma a\) in the odd-coordinate cases gives signed product \(\sigma ab\equiv1\bmod4\) at endpoints and \(\sigma ab\equiv3\bmod8\) in the middle. These include both possible signs.

**Finite certificate.** For \(F=c3^n\), each witness row is an exponent lift with fixed columns, moving anchors, prime-square refinements and the retained classes. The checker generates the primitive ordered factors with both signs and the root classes modulo 27 independently of the witness list. It then enumerates the full domains modulo 64 compatible with \(F\) on the 2-adic side, and requires exactly one stored leaf for each admissible class. Smaller moduli \(8,16,32\) compress identical cases. The cover closes 304 of 386 leaves. The surviving signed doubled limits in the tested ranges are as follows.

- Endpoint even-even coordinates, \(c=1\), through magnitude 16. Only \(+16\) survives.
- Endpoint odd coordinates, \(c=2\), through magnitude 25. Only \(+13,+17,-19,-23\) survive.
- Middle odd coordinates, \(c=4\), through magnitude 37. Only \(-29,+35,-37\) survive.

The last product-8 pair in the \(c=1\) case is \((2,1)\). The fixed columns leave exponent classes \(0\bmod26640\) or \(93240\bmod186480\), according to the index class. The anchor \(r=3\) with prime \(149\) excludes both. At \(c=4\) the final product-5 pair is \((1,-5)\), whose small seed \(F(3)=36\) occurs at \(n=2\). The fixed scan at exponent period \(95760\) leaves \(2\), and the \(r=4\) relation with \(G=-2\cdot17\cdot19\) and a \(19^2\) refinement excludes that class for large \(k\). Both examples require the moving step after the fixed filters. The verifier scans \(-8\le k\le25\), finding 15, 19 and 26 exact hits for \(c=1,2,4\) respectively over the tested coefficient ranges. These include \(F_{1,13}(3)=162\) and \(F_{2,1}(0)=1\). For any such seed, a ternary analogue of the BA-242 construction works at every fixed \(3^M m\) with \(3\nmid m\). Choose \(k\) on a ternary root modulo \(3^M\), impose the seed index modulo \(\operatorname{lcm}(2,m)\), and choose \(n\ge M\) in the seed exponent class modulo the order of 3 modulo \(m\). The CRT is soluble and the recurrence interpolation preserves the signed value modulo \(m\). Numerical instances of this construction are controls for fixed moduli.

**Paper proof.** The complete small-product cover yields global endpoint floor \(13/2\), negative endpoint floor \(19/2\), and global middle floor \(29/2\). The endpoint and middle floors exceed \(9/2\) and \(27/2\), respectively. **Open.** The endpoint pair \((1,13)\) survives on four leaves in the bounded search. The prepared batch specifies a candidate two-anchor continuation for this pair.

## 5. Run lengths and successors

**Paper proof (using the §4 finite certificate).** Put \(t=\{3^{n+H}e\}\) for the tail following a run of length \(H\) beginning at position \(n+1\). For zeros and twos respectively, the signed endpoint error is \(3^{n-H}t\) and \(-3^{n-H}(1-t)\). For ones, it is \(4\cdot3^{n-H}(t-1/2)\) at the odd middle numerator. The positive endpoint floor beats \(3\), the negative endpoint floor beats \(9\), and the middle floor beats \(6\). Thus eventually (ineffective threshold) the caps are \(n-2,n-3,n-2\) for \(0,2,1\), respectively.

At a zero-run of length \(n-2\), the bounded error is \(9t\). The positive signed roster through doubled magnitude 18 gives \(t\) approaching \(\{13/18,8/9,17/18\}\). The first and last values lie in the interiors of the \(201\) and \(221\) cylinders. At \(8/9\), the cylinders immediately to the left and right are \(212\) and \(220\). Therefore the next three digits eventually belong to \(\{201,212,220,221\}\). At a one-run of length \(n-2\), the error is \(36(t-1/2)\), and only signed doubled limits \(-29,35\) lie in its range. The corresponding \(t=7/72,71/72\) are interior to \(002,222\), respectively.

At a two-run of length \(n-3\), write the possible doubled error limits as \(-P\). Then \(t\) approaches \(1-P/54\) for \(P\in\{19,23,31,32,35,40,43,47\}\). For odd coordinates, use the negative roster through 25 followed by magnitudes \(P\equiv3\bmod4\), \(3\nmid P\), and \(P<54\). For even-even coordinates, \(8\mid P\) and \(3\nmid P\), and both negative products through 16 were excluded. Cancellation by 3 has negative floor at least \(9(19/2)>27\). Using both sides at the two cylinder boundaries \(P=32,40\), the next three digits eventually belong to \(\{010,012,020,021,100,101,102,120,122\}\). These successor laws hold eventually (ineffective threshold). Whether any of the maximal boundaries occurs infinitely often remains open.

## 6. Base 5 and other radix inputs

**Paper proof.** The ratio argument also works at 5. The \(D_j\) residues modulo 5 on \(j=0,\ldots,4\) are \(1,1,2,1,1\), and a shift by five negates them. If \(5\mid h\), the same seed sum has \(S_h\equiv\sum_{\ell=0}^4\ell!\equiv4\bmod5\). The normalized cross determinant \(X_j/(h\eta)\) starts at 3 and advances by \(z\mapsto4D_j^2-z\). Its residues on those five indices are \(3,1,3,3,1\), with the period closing. Thus \(v_5(R_k-R_j)=v_5(k-j)\) on each class modulo 5. The ratio residues are \(4,1,2,3,1\) on \(k=0,\ldots,4\bmod5\). The roots for \(R_k=-1\) and \(R_k=1\) are represented exactly by \(0\) and by \(1,-1\), respectively. Consequently product-one forms have 5-adic valuation \(O(\log(k+1))\) away from those indices. The same bounded-error lattice applies to \(q=5^n\), since no \(D_j\) is divisible by 5. The scale choice gives \(k=O(n)\). This rules out product one, and same parity leaves magnitude at least \(3\) for the doubled limit. It proves \(\liminf 5^n\|5^ne\|\ge3/2\), including both numerator parities.

For \(q=6^n\) and \(10^n\), fixed-product cancellation can be handled before the fixed-modulus rows. Along reduced denominators \(Q=2^u\ell^v\) arising from \(q=(2\ell)^n\) with \(\ell=3,5\), the bounded-error lattice gives a lower floor \(1/2\) because the coordinates are nonzero. This lower bound makes the cancellation factor \(g=\gcd(p_n,q)\) bounded on any bounded original subsequence. Hence both \(u=n-O(1)\) and \(v=n-O(1)\) hold simultaneously, so \(Q\) is even (forcing odd coordinates) and divisible by arbitrarily high powers of both \(2\) and \(\ell\). The same 2-adic root at \(k=0,\pm1,\pm2\) excludes products one and seven by logarithmic growth of their valuations. Odd coordinates then give signed doubled limits congruent to \(-1\bmod8\). Divisibility by \(\ell^v\) forces both primitive coefficients to be \(\ell\)-adic units. It follows already that the floor on this reduced subsequence \(Q=2^u3^v\) (arising from \(6^n\), distinct from unrestricted \(2^u3^v\) where \(u=0\) is \(3^n\) with floor \(13/2\)) is at least \(17/2\) and that on the reduced subsequence \(Q=2^u5^v\) (arising from \(10^n\)) is at least \(9/2\). On cancelled numerators (\(g\ge2\)) the floors are therefore at least \(34\) and \(18\), respectively. [Exact signed 2-adic distances and product-seven forms](../phase53/w1-e-limit-transitions-astra.md#1-exact-2-adic-distances-on-three-index-classes)

**Finite certificate and paper deduction.** At uncancelled base 6, the only remaining products below 41 are \(17,23,25,31\), each with two ordered coefficient pairs on the even branch. At uncancelled base 10, the only remaining products below 31 are \(9,17,23\), again with two pairs each. The verifier independently enumerates that complete sign and parity roster and certifies empty fixed-column intersections at exponent period \(110880\). Together with the cancelled-numerator bounds this gives \(\liminf 6^n\|6^ne\|\ge41/2\) and \(\liminf 10^n\|10^ne\|\ge31/2\).

## 7. Replay, self-review and Lean handoff

The exact verifier uses standard-library integers and fractions. Its AST check rejects inexact literals and constructors, true division, assertions and infix powers without a literal nonnegative exponent. It recomputes the entire declared input to each stored stage, joins compatible local residues, and checks the declared output before following the exponent-lift dependencies. The larger unfinished search is packaged separately. No Hail run is represented.

Both commands ran from the repository root on Windows with CPython 3.13.13.

~~~powershell
python -I -B scripts/phase54_w2_ex_e_sol.py
python -I -B -O scripts/phase54_w2_ex_e_sol.py
~~~

Each exited 0 with empty stderr and byte-identical 486-byte stdout containing only LF line endings. The SHA-256 digests were as follows.

- Verifier before and after both runs — `c2e58fb83424f97bb212a37d26d97c03a3b701b8c680de534ddf91822130be6f`
- Stdout, normal and optimized — `eac65e3ec2bce4cba901e96b514e666ef964a3d73159ab0aee03538784940919`
- Stderr, normal and optimized — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**Self-review.** The high-risk steps were the factor \((-1)^{k-r}\) at reflected anchors, coprimality after stripping both primes, matrix periodicity at square precision, coverage after the even-even split, and cancellation before converting floors to digit laws. The signed arithmetic uses both finite leaves and the kernel statements at their stated scopes. This is self-review. Cross-model review is not independent human peer review.

**Wave III.** The shortest Lean target is the signed ternary twos cap \(H\le n-2\) from Wave I, because it uses the existing smooth lattice, signed mod-8 condition and negative \(7/2\) floor. For a new Wave II result, the \(3\)-adic ratio-isometry public lemma can be extracted from \(\mathtt{pade\_three\_factor}\), and the exponent-period and \(w\)-symbol conditions can be expressed using \(\mathtt{jacobiSym}\). The small product-73 dyadic case is a better first moving-symbol formalization than the full ternary cover. Its two anchors and bounded exponent projection exercise the same soundness lemmas before adding sparse square projection.
