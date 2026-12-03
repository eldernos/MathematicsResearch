# Phase 44 Campaign II · Finite native families and collective carry balance

Track B, W1-B-FiniteFamily-Sol. Base commit d4879e9.

A finite partition of binary \(\ln 2\) isolates a normal Stoneham core, a second normal smooth family, a positive-density packing of seven-ray packets, and its complementary family. Staggering the layers lets a packet containing seeds 5 and 7 clear the 3-adic pole on shared intervals. Any unweighted packet scheme with bounded layer offsets and normalized spread less than 3 nevertheless misses all sufficiently large prime seeds. An exact collective carry identity characterizes binary simple normality and yields a signed correction for phases near integer boundaries. The value of this correction and the carry balance for the partition of \(\ln 2\) remain **Open**.

The arguments are **Paper proof** unless labeled **Lean-supported paper proof**, **External input**, or **Conditional**. Named Lean declarations are **Kernel-verified** repository inputs. The [exact replay](../../scripts/phase44_finite_family_sol.py) is a **Finite certificate** of bounded identities. Cross-provider AI review is not independent human peer review.

## 1. Native rays and finite partitions (B1–B2)

Let \(p\) be prime. Each positive integer \(n\) has a unique expression \(n=mp^j\) with \(p\nmid m\). Take \(j=v_p(n)\) for existence. Comparing valuations gives equality of exponents in any two representations, then cancellation gives equality of seeds. Restricting to a native domain \(D\) retains just the layers with \(mp^j\in D\). For \(\gcd(p,M)=1\), on a lane \(n\equiv r\bmod M\) keep each class \(j\equiv a\bmod h\) with \(mp^a\equiv r\bmod M\), where \(h\) is the order of \(p\bmod M\). This remains true for nonunit seeds and lane residues.

Integrate the geometric series on \([0,1/2]\) for the binary identity and \(2/(1-t^2)\) on \([0,1/3]\) for the ternary identity:

\[
\ln 2=\sum_{n\ge1}\frac{2^{-n}}n
=\sum_{3\nmid m}\underbrace{\sum_{j\ge0}\frac{2^{-m3^j}}{m3^j}}_{T_m},
\qquad
\ln 2=2\sum_{n\ge1,\ n\ {\rm odd}}\frac{3^{-n}}n.
\]

For every odd prime \(p\) the ternary series partitions into odd \(p\)-free seeds and all their \(p\)-power layers since oddness survives stripping. Write \(U_m\) for a ternary 5-ray including the factor 2.

**Lean-supported paper proof (cores).** The repository defines \(\alpha(b,p)\) with powers \(p^{j+1}\) for \(j\ge0\). Thus \(T_1=1/2+\alpha(2,3)\) and \(U_1=2/3+2\alpha(3,5)\). Apply the order-one power theorem and rational affine invariance to obtain normality in their respective radices. [Stoneham definition and power theorem](../../NormalityChecker/StonehamPolynomial.lean) · [Rational affine invariance](../../NormalityChecker/ExpansionArchitecture.lean)

**Binary partition.** On the 3-free seeds take the four families \(\{1\}\), \(\{8\cdot5^a:a\ge0\}\), \(P\) from §4, and their complement. The seeds of \(P\) exceed 1 and have \(v_2(m)\le2\), whereas the second family has \(v_2(m)=3\). These facts and complementation prove exact disjoint coverage. The last family contains \(2^a\) for \(a\ge4\). Each family contains infinitely many native indices. Consequently \(\ln2=A+R_1+R_2+R_3\), with \(A=T_1\).

**Lean-supported paper proof (radix \(2^8\)).** The second family's terms have indices \(8\cdot3^j5^a\). Its sum \(R_1\) is \(1/8\) times the unsigned \(\{3,5\}\)-support series in radix \(2^8\). LS-01 gives normality in that radix, and rational affine invariance gives the same conclusion for \(R_1\). [LS-01](../../docs/registry/LS.toml) · [Rational affine invariance](../../NormalityChecker/ExpansionArchitecture.lean)

**External input (passage to radix 2).** Full normality in radix \(b^k\) is equivalent to full normality in radix \(b\) for any positive integer \(k\), so \(R_1\) is normal in radix 2. For the direction used here, normality in \(b^k\) supplies simple normality in each radix \(b^{kj}\). The aligned \(kj\)-digit blocks in radix \(b\) split into \(k\) blocks of length \(j\), each with a uniform law. Pillai's theorem then gives full normality in \(b\). [Maxfield's proof of Pillai's theorem](https://msp.org/pjm/1952/2-1/pjm-v2-n1-p04-p.pdf) · [Niven–Zuckerman's equivalent word-frequency criterion, 1951](https://msp.org/pjm/1951/1-1/pjm-v1-n1-p10-p.pdf)

\(R_2\) is the packet family of §4, where we prove its 3-adic prefix resets. The distribution of \(R_2\), \(R_3\), and of the full sum remains **Open** here.

**Ternary partition.** On the odd 5-free seeds take \(1\), the seeds \(m>1\) supported on \(\{7,11\}\), and the residual seeds in the two progression classes \(1,3\bmod4\). Unique factorization and oddness prove exact disjoint coverage. Powers of 7 give infinitely many smooth seeds, and \(13(20t+1)\), \(13(20t+3)\) for \(t\ge0\) give infinitely many residual seeds in the two classes.

**Coverage with weights.** For any finite predicate list, take successive sets \(D\cap P_i\cap\bigcap_{k<i}P_k^c\) and the final complement. This implements capped valuations, finite-prime support and its rough complement, arithmetic progressions, and multiplicative submonoids with a unique factorization test. A finite dissection replaces an atom with tagged pieces bearing rational coefficients \(c_i(n)\) with \(\sum_i c_i(n)=1\). This yields disjoint ownership of the pieces and exact recovery of the native atom. To use rational-function weights require no poles on the declared domain. Such a function grows at most polynomially, so with a contracting geometric factor all infinite regroupings here follow from absolute convergence. Coverage and equality already hold at every common native cutoff. The index tests require no digit oracle.

## 2. Exact collective carry and seam conditions (B3–B4)

For real \(Y\) write \(t_n(Y)=\{2^nY\}\in[0,1)\). Its canonical digit \(d_{n+1}(Y)\) is \(2t_n(Y)-t_{n+1}(Y)\). This follows from \(t_{n+1}(Y)=\{2t_n(Y)\}\), including for dyadic rationals and negative \(Y\).

**Theorem 1.** Let \(X=A+\sum_{i=1}^s R_i\), \(u_n=t_n(A)\), \(v_{i,n}=t_n(R_i)\), \(z_n=\sum_i v_{i,n}\), \(C_n=\lfloor u_n+z_n\rfloor\), and \(e_n=z_n-C_n\). Then \(w_n=t_n(X)=u_n+e_n\), \(0\le C_n\le s\), and

\[
\sum_{n<N}\bigl(d_{n+1}(X)-d_{n+1}(A)\bigr)
=\sum_{n<N}e_n+e_0-e_N .
\]

For binary normal \(A\), \(X\) is simply normal exactly when \(N^{-1}\sum_{n<N}e_n\to0\). If the defect mean tends to \(\beta\), the limiting one-frequency is \(1/2+\beta\). For \(s=1\) this gives \(v_n-c_n\).

*Proof.* Remove the integer parts of \(2^nA\) and \(2^nR_i\) before taking the fractional part. Subtract the two digit recurrences and telescope. The endpoint correction is bounded by 2 since \(|e_n|<1\). Only simple normality of the core is required for this implication. For \(\rho_n=\{z_n\}\), the defect is also \(\rho_n-\lfloor u_n+\rho_n\rfloor\), by pulling \(\lfloor z_n\rfloor\) out of \(C_n\). In radix \(b\) the telescope has a factor \(b-1\) on the summed defect and determines the digit mean. For \(b>2\) that mean alone does not characterize simple normality.

**Conditional threshold test.** Partition the remainder phases \(\rho_n\) into bins \(J_i=[i/K,(i+1)/K)\). At either endpoint \(t\) of each bin, require

\[
\frac{\#\{n<N:\rho_n\in J_i,\ u_n\ge1-t\}}{N}
-t\,\frac{\#\{n<N:\rho_n\in J_i\}}{N}\longrightarrow0
\]

for each fixed \(K\). The rate \(t\) is exactly the Lebesgue probability of \(u\ge1-t\), including \(t=0\). The two endpoints sandwich the actual carry probability with total error at most \(1/K\) after summing the weighted bin counts. Sending \(K\to\infty\) gives zero mean defect. In particular a product limit on the square with uniform core marginal suffices (use the same sandwich with bin endpoints continuity points of the remainder marginal, and mesh tending to zero). An eventually periodic \(\rho_n\), for example from a rational aggregate remainder, satisfies the test: a normal binary orbit is uniform on each progression by the integer-power equivalence of normality and by shifting the initial position. On each progression the carry rate is its fixed \(\rho\).

Here is a direct proof of the progression fact used in the examples. Fix a binary cylinder of length \(\ell\) and its probability \(c=2^{-\ell}\), and replace the progression modulus \(h\) by any multiple \(H\ge\ell\), splitting the progression into \(H/h\) subclasses. At shift \(n\), average the cylinder indicators at \(n,n+H,\ldots,n+(K-1)H\). By binary normality the mean square deviation of this average from \(c\), over all shifts \(n<N\), tends to \(c(1-c)/K\). Indeed each pair of the \(K\) tested digit blocks occupies disjoint positions within one finite word, whose limiting law is uniform. On any fixed residue class modulo \(H\), the mean square is bounded in the limit by \(Hc(1-c)/K\), by nonnegativity. Averaging the \(K\) translates on that class differs from the unshifted class average by \(O(KH/N)\) with \(K,H\) fixed. Cauchy–Schwarz and \(K\to\infty\) now give the cylinder frequency \(c\) on that residue class. Approximate any interval by cylinders to obtain uniformity there.

**Reflection at integers.** Set \(J(t)=\{-t\}\). Then \(J(0)=0\), and \(J(t)=1-t\) for \(0<t<1\). Reflecting all component phases induces simultaneous reflection of \(u,w\) because addition commutes with reduction modulo 1. For \(e=w-u\),

\[
e(u,w)+e(J(u),J(w))=1_{\{u=0\}}-1_{\{w=0\}}.
\]

Thus exact paired multisets have mean defect half the difference of their two zero-phase frequencies.

**Theorem 2 (Conditional seam criterion).** Assume \(u_n\) is uniformly distributed and the empirical law of the output phases \(w_n=t_n(X)\) is asymptotically reflection invariant against continuous circle functions. The corresponding joint symmetry of \((u_n,w_n)\) suffices for the output symmetry.

For \(0<\delta<1/2\), put \(g(t)=t-1/2\). Define \(g_\delta=g\) on \([\delta,1-\delta]\), set \(g_\delta(0)=g_\delta(1)=0\) and interpolate linearly on the two end intervals. The resulting circle function is continuous and odd under \(J\). Put \(h_\delta=g-g_\delta\), so

\[
h_\delta(t)=
\begin{cases}
-(\delta-t)/(2\delta),&0\le t<\delta,\\
0,&\delta\le t\le1-\delta,\\
(\delta-(1-t))/(2\delta),&1-\delta<t<1 .
\end{cases}
\]

Under those hypotheses, for **each fixed** \(\delta\), binary simple normality of \(X\) is equivalent to \(N^{-1}\sum_{n<N}h_\delta(w_n)\to0\).

*Proof.* Symmetry makes the average of the odd continuous test \(g_\delta(w_n)\) tend to zero. Uniformity gives \(\overline{u}_N\to1/2\), so \(\overline e_N-\overline{h_\delta(w)}_N\to0\). Apply Theorem 1. The correction weights arrivals from both sides of zero and counts an exact zero with weight \(-1/2\).

A **Conditional** sufficient hypothesis is that the unsigned upper visitation density in the \(\delta\)-neighborhood of the output seam tends to zero as \(\delta\downarrow0\), since \(|h_\delta|\le1/2\) there. An involution pairing simultaneous reflected phases to within circle distance \(\epsilon_N\to0\) except on \(o(N)\) shifts supplies the required continuous symmetry by uniform continuity. This still requires either the visitation hypothesis or the signed condition. A limiting atom at zero is compatible with reflection symmetry. For \(X=0\) and normal \(A\), the joint limiting circle law is uniform times a point mass at zero, and the defect mean is \(-1/2\). The same holds for irrational \(X=\sum_{k\ge1}2^{-2^k}\). Its ones have density zero. For each \(L\), outside a set of density zero the next \(L\) digits are zero, so \(w_n\le2^{-L}\). Hence each signed correction mean is \(-1/2\), although there are no exact seam hits.

**Collective examples.** For \(A=T_1\) take \(R_1=1/7\), \(R_2=2/7\). Each has one-frequency \(1/3\). Their phase sum cycles through \(3/7,6/7,5/7\) with average \(2/3\). Core uniformity on the three progressions gives carry average \(2/3\), canceling the defect. If \(R_2=1/7\) instead, the phases sum to \(2/7,4/7,8/7\). At the last phase and \(u_n\ge6/7\), the carry is 2, with overall density \(1/21\). Mean carry is still \(2/3\), since for any \(z\), \(\int_0^1\lfloor u+z\rfloor\,du=z\).

For an irrational pair, take \(R_1=D=\sum_{k\ge1}2^{-2^k}\) and \(R_2=1-D\). Their one-frequencies are 0 and 1 by complementation. The phases of \(D\) never vanish, so \(z_n=C_n=1\) pointwise and \(X=A+1\).

For a simply normal sum that fails full normality, take \(X=1/3\), with alternating digits and zero frequency of \(00\). Split the canonical digits of \(A\) by position modulo 3 into three zero-filled series \(M_0,M_1,M_2\). Their sum is \(A\). Each has one-frequency \(1/6\) by uniformity along the corresponding progression. Each is nondyadic, so \(-M_i\) has one-frequency \(5/6\). The three \(-M_i\) cancel \(A\) exactly. The remaining summands \(1/7,4/21\) have periods \(001,001100\) and one-frequency \(1/3\), and sum to \(X\). This cancellation illustrates zero mean collective defect despite five nonzero individual biases. This auxiliary construction uses digits of the specified core. The native families of §1 are defined entirely by index arithmetic.

## 3. Symbolic grammar for Track T5 (B5)

The following grammar has terminating membership on every native tuple. Store integers exactly and rationals as reduced numerator and positive denominator pairs.

~~~
Source   = Lane[id, domain, weight, radix_factor] | TaggedUnion[Source...]
Domain   = PositiveNat | PositiveNatPair | Congruence[coord, modulus, residues]
           | And[Domain...] | Or[Domain...] | Not[Domain]
IndexMap = StripPrime[coord, p] | LayerClass[h, residue]
           | SwapPair | ScaleBy[k] | NormalizeLayer[d]
Test     = Eq[expr, expr] | Lt[expr, expr] | Congruence[expr, modulus, residues]
           | Valuation[coord, p, cutoff, allowed_values]
           | Smooth[coord, finite_primes] | Shell[coord, p, a, b]
           | Template[raw_seeds, offsets, multiplier_test]
           | And[Test...] | Or[Test...] | Not[Test]
Split    = FirstMatch[Test..., Else] | Weighted[tagged_rational_functions]
Witness  = InverseMap | BooleanRefinement | CoefficientIdentity
           | ProtectedResidue | PacketReset | PhaseEnclosure
           | JointReflection | ThresholdBalance | Exclusion
~~~

Expressions use integer and rational constants, coordinate projections, sums, products, natural powers, and quotient/remainder with positive integer divisor. A lane atom is a rational-function weight without poles times a rational geometric factor with affine nonnegative exponent on its lane. A pair source may use exponent \(de\) on \((d,e)\). Shell tests membership in \(\bigcup_{k\ge0}[ap^k,bp^k)\), with rational \(0<a<b<pa\), using integer comparisons after clearing denominators. Template tests if a seed equals a listed seed times an admissible multiplier. Unweighted raw seeds must be distinct. NormalizeLayer applies an offset to a layer exponent and explicitly records the startup layers.

FirstMatch requires a final complement. Weighted supplies a pointwise coefficient identity after clearing denominators on each Boolean cell. Its signed pieces must each satisfy an absolute summability bound. Swapping and merging divisors require an inverse map or the two distinct original tags. ProtectedResidue supplies the prime, a valuation bound, and a cleared numerator. PacketReset supplies the finite startup sum, diagonal identity, and shell inequalities that certify which whole layers have completed. Its output is integrality of the declared prime at the specified rational prefixes.

PhaseEnclosure carries rational endpoints and a tail-bound proof. A floor crossing with an uncertain endpoint remains unresolved until a one-sided inequality or exact equality establishes its floor. JointReflection supplies simultaneous pairings or another continuous symmetry proof, together with an output seam witness. ThresholdBalance supplies the cut counts or their limiting identities at both bin endpoints. A finite receipt stores source, predicates, parameter bounds, native cutoff, cleared rational identities, covered tags and unresolved boundary cases. Search enumerates bounded syntax size, primes, moduli, offsets, coefficients and subsets lexicographically. It can reject a failed inverse, overlap, uncovered atom, incompatible weight or false congruence with a concrete witness. Passing bounded checks supplies finite evidence. An all-cutoff result requires the quantified proof.

## 4. Staggered reset packing and the prime obstruction (B6)

Write \(L_j(m)=2^{-m3^j}/(m3^j)\). Take distinct 3-free seeds \(m\), coefficients \(a_m\) rational and integral at 3, and nonnegative offsets \(d_m\). Put \(e_m=m3^{d_m}\), \(L=\min e_m\), \(U=\max e_m\). Suppose \(U<3L\) and

\[
\sum_m\frac{a_m(-1)^m}{e_m}=0 .
\]

**Theorem 3 (staggered reset).** Each diagonal layer \(\sum_m a_m L_{k+d_m}(m)\) is 3-integral. If the startup \(\sum_m\sum_{0\le j<d_m}a_m L_j(m)\) is 3-integral, so is a prefix through any \(n\in[U3^k,L3^{k+1})\).

*Proof.* Since \(-2\equiv1\bmod3\), cubing raises the modulus by at least one by the binomial expansion. Raising to \(m\) and taking inverses gives \(2^{-m3^j}\equiv(-1)^m\bmod3^{j+1}\). Replacing the exponential by this sign incurs a 3-integral error after division by \(m3^j\). The resulting layer is \(3^{-k}\) times the zero identity. The prefix contains the startup and exactly the completed diagonal layers \(0,\dots,k\). If every \(d_m\le1\), the startup terms are each 3-integral.

**Larger unweighted packet.** Use \(E=\{15,20,21,28,30,35,42\}\). The signed reciprocal numerators over 420 are \(-28,21,-20,15,14,-12,10\), which sum to zero. Stripping 3 gives distinct seeds \(G=(5,20,7,28,10,35,14)\) in the same order, with offsets at most 1. The normalized spread is \(42/15<3\), whereas the raw spread is \(35/5\). A smaller packet covering 5 alone uses \(E'=\{15,24,40\}\) with \(-8+5+3=0\) over 120.

Let \(P\) consist of the seeds \(a m\), \(m\in G\), \(\gcd(a,210)=1\), \(3^r\le a<(21/20)3^r\) for some \(r\ge0\). The part of \(a m\) supported on primes dividing 210 is exactly \(m\), so equality of seeds forces equality of both factors. Odd scales preserve parity and scale the zero identity by \(1/a\). Scale 1 contains 5 and 7. The full aggregate on \(P\) is 3-integral at every shift

\[
n\in I_k=[(441/10)3^k,\ 45\cdot3^k)\cap\mathbb Z .
\]

A scale in shell \(r\) places its diagonal layer \(j\) inside \([15\cdot3^{r+j},(441/10)3^{r+j})\). Thus each diagonal layer is either fully completed or still absent on \(I_k\). Any startup terms present, including those from later shells, are integral individually. Only finitely many atoms are present through any cutoff.

Without the shell restriction the seed density in the positive integers is \((\varphi(210)/210)\sum_{m\in G}1/m\). Put \(\eta=1/20\). With the shell restriction the lower density is at least this expression times \(\eta/2\) and the upper density is at most the expression times \(3\eta/(2(1+\eta))\). On each shell the coprime count is its length times \(\varphi(210)/210\) with bounded error. Up to \(t\) the cumulative error is \(O(\log t)\). The ratio of accumulated shell lengths to \(t\) increases within a shell and decreases between shells. At left and right endpoints the geometric sum gives the two indicated limiting factors. Apply these bounds at \(t/m\) and sum over the disjoint seed sets. Positive seed density gives no completed-digit frequency conclusion. The shared intervals control a single prime of the rational prefix denominator.

**Off-axis obstruction on the same gaps.** For a prime \(q>7\) in shell \(r\), a prefix at \(n\in I_r\) has all scales \(a<9q\), since every raw seed is at least 5 and \(n<45\cdot3^r\le45q\). The only admissible scale divisible by \(q\) is \(q\), because its cofactor must be coprime to 210 and any such cofactor greater than 1 is at least 11. This scale has completed exactly its startup and first diagonal layer. If \(Y_n\) is the aggregate prefix, Fermat gives

\[
qY_n\equiv \sum_{m\in G}\sum_{j=0}^{d_m}\frac{2^{-m3^j}}{m3^j}\pmod q.
\]

The right side is a fixed positive rational. Except for the primes dividing its numerator, every such \(q\) survives in the reduced denominator of \(Y_n\). The prime number theorem (**External input**, also used in GF-286) now yields \(\log \operatorname{den}_{\rm odd}(Y_n)\ge(\eta+o(1))3^r=\Omega(n)\) uniformly on \(I_r\). This gives simultaneous reset and linear off-axis height for the new aggregate.

**Theorem 4 (isolated-large-prime exclusion).** Suppose an unweighted binary packet satisfies the exact diagonal identity with \(U<3L\) and contains a prime seed \(q\ge5\) at offset \(d\). With \(K=3^{d+1}-1\), necessarily \(q\le K\,K!\). The zero-offset case excludes every \(q\ge5\).

*Proof.* Every normalized index divisible by \(q\) equals \(q\ell\) with \(1\le\ell\le K\), since \(U<3q3^d\). The \(\ell\) are distinct and include \(3^d\). The only other possible multiple of \(3^d\) is \(2\cdot3^d\). Put \(H=\sum_{q\ell\in E}(-1)^\ell/\ell\). Multiplying by \(3^d\) and reducing modulo 3 leaves \(-1\) or \(-1+1/2\), both units. Hence \(H\ne0\). If \(q>K\,K!\), the nonzero integer \(K!H\) has absolute value at most \(K\,K!\). Thus \(H\) is a unit at \(q\). Multiplying the whole packet identity by \(q\) and reducing would give \(H\equiv0\bmod q\), a contradiction. For \(d=0\) the only possibilities are \(H=-1,-1/2\). The estimate is uniform in the number and type of the other rays. The factorial cutoff is a coarse numerator bound, already \(322{,}560\) at \(d=1\).

There is an analogous odd ternary 5-ray exclusion for normalized spread less than 5. With \(\omega\) the fourth root of unity congruent to \(3^{-1}\bmod5\), the exact diagonal identity is \(\sum_m2\omega^m/e_m=0\). The congruence \(3^{-m5^j}\equiv\omega^m\bmod5^{j+1}\) follows by taking the fifth power repeatedly of the quotient by \(\omega\), which is \(1\bmod5\). The root \(\omega\) exists by unique lifting of the root of \(x^4-1\) with initial value \(3^{-1}\bmod5\), because the derivative is a unit. For odd \(m\), \(\omega^m\) is just a signed common \(\omega\). In the isolated \(q\)-part the top denominators after dividing by \(q\) are \(5^d\) and possibly \(3\cdot5^d\), with opposite signs. The resulting top term modulo 5 is a unit since \(1\) and \(1-1/3\) are units. Remove the common \(2\omega\) and the same factorial argument gives \(q\le K\,K!\) with \(K=5^{d+1}-1\).

**Weighted coverage.** Each odd \(q>1\), \(3\nmid q\), belongs to the aligned pair \(\{q,2q\}\) with coefficients \(1,2\). Its signed reciprocal sum is zero and its reset intervals are \([2q3^j,3q3^j)\). The pairs are disjoint and cover all prime seeds \(q\ge5\). Include \(-T_{2q}\) as a correction to recover the native series exactly. Alternatively assign coefficients \(1/2,1\) to the packet and \(1/2\) to the separate copy of \(T_q\), giving a positive dissection. Both conserve the exact native weight. Aggregate the packets, corrections, core and untouched seeds into four families. The untouched seeds are \(2\) and those with \(v_2(m)\ge2\). For shared intervals restrict the odd scales to the shells defining \(P\) without its coprimality restriction, retaining \(3\nmid q\) and \(q>1\). The intervals \([(21/10)3^k,3\cdot3^k)\) then complete exactly the active scaled layers. All nonselected atoms pass to the complement. Absolute convergence holds in every signed or positive piece.

GF-286 proves a normal powers-of-19 aggregate and a nonnormal synchronized Mersenne aggregate for specially chosen four-ray templates. Both exhibit the same protected-prime reset property. The seven-ray construction extends coverage and gives its own disjoint shared resets. Distributional classification of this particular aggregate remains **Open**. Even a countable series of dyadic rationals can give the irrational sparse \(D\) of §2. Neither rationality at a finite stage nor normality of two constituents gives the corresponding conclusion for a sum. [GF-286 proofs and hypotheses](../phase43/w1-rays-remainders-gemini.md)

## 5. Other native rows and grammar exclusions (B7)

Here is one finite sieve shared by the one-coordinate sources below. Use axis 3 and within each source tag take seed 1, seeds \(m>1\) with prime support in \(\{2,5\}\), and the remaining seeds of residues 1 and 2 modulo 3. Apply the source's native lane test after assigning the family. These four tests are disjoint by construction and exhaustive because \(3\nmid m\). For each allowed seed the active layers are all layers or a union of periodic classes, so every nonempty family contains infinitely many native atoms. This is a concrete source-level partition even when the family totals have no distributional classification.

- **Logarithms.** \(\ln3=2\sum_{n\ {\rm odd}}2^{-n}/n\) by evaluating \(2\operatorname{atanh}(1/2)\). For integers \(u,v>0\) choose \(2^h>u\) and \(2^k>v\). Put \(a=1-u/2^h\), \(c=1-v/2^k\), and expand \(\ln(u/v)=(h-k)\ln2-\sum_{n\ge1} a^n/n+\sum_{n\ge1} c^n/n\). For \(\ln10\) use \(4\ln2-\sum_{n\ge1}(3/8)^n/n\). Tag the rows and strip 3 independently. The binary \(\ln3\) has core \(2T_1\). An unweighted staggered packet of its odd indices has only negative signed reciprocal terms, so no nonempty packet satisfies the exact binary reset identity.
- **Higher polylogs.** For \(\operatorname{Li}_s(z)=\sum_{n\ge1}z^n/n^s\) with rational \(|z|<1\) use any prime axis and retain \(z^{mp^j}\). For \(z=1/b\), a fixed prime support containing an off-radix prime is normal by the order-\(s\) form of LS-01. For a binary diagonal sign identity \(\sum_e(-1)^e/e^s=0\), the isolated \(q\)-reciprocal sum has nonzero highest-layer contribution. After clearing \(3^{ds}\), that contribution is \(-1\) or \(-1+2^{-s}\), of 3-valuation \(<s\) since \(0<2^s-1<3^s\). All lower terms have valuation at least \(s\). Clearing \(H\) by \((K!)^s\) gives the bound \(q\le K(K!)^s\). The replacement of the exponential by its sign at layer \(j\) guarantees error valuation only \(1-(s-1)j\), so the exact sign identity alone does not certify the same prefix reset for higher orders.
- **BBP rows.** For \(\sum_{j\ge0}\sum_r c_r B^{-j}/(Mj+r)^s\) retain the tag \(r\) and strip a prime \(p\nmid M\). Use the finite layer residue test of §1 and retain the affine exponent \((mp^j-r)/M\) on accepted layers, with \(mp^j\ge r\). The four lanes \((r,c_r)=(1,4),(4,-2),(5,-1),(6,-1)\) for \(M=8,B=16,s=1\) are an example. Their identification with \(\pi\) is **External input**. [Bailey, Borwein and Plouffe](https://doi.org/10.1090/S0025-5718-97-00856-9)
- **Quadratic Dirichlet values.** BC-24 uses \((2/3)\sum_{j\ge0}(-1/3)^j/(2j+1)\). Integrating its character generating function \(1/(1+t+t^2)\) on \([0,1]\) gives \(\pi/(3\sqrt3)=(2/\sqrt3)\arctan(1/\sqrt3)\). BC-26 uses either \((1/2)\sum_{j\ge0}(3/4)^j/(2j+1)\) or \((2/3)\sum_{j\ge0}(1/3)^j/(2j+1)\). Its character generating function \((1-t^4-t^6+t^{10})/(1-t^{12})\) simplifies to \((1-t^2)/(1-t^2+t^4)\), with antiderivative \(\operatorname{atanh}(\sqrt3\,t/(1+t^2))/\sqrt3\). Integrating gives \(\ln(2+\sqrt3)/\sqrt3\). The two atanh evaluations at \(\sqrt3/2\) and \(1/\sqrt3\) give that same logarithm after taking their prefactors. Expand arctan and atanh to obtain the three rows. Integration to 1 of the character series is justified by dominated convergence of the bounded generating function on radial cutoffs and convergence of the Dirichlet series by bounded character sums, or by grouping each complete period before integrating. For each row \(2j+1=mp^a\) for any odd prime \(p\) and \(j=(mp^a-1)/2\). The BC-24 sign is determined by \(mp^a\bmod4\).
- **Lambert and modular rows.** For rational \(|z|<1\) and integer \(k\ge0\), expand \(\sum_{d\ge1}d^k z^d/(1-z^d)\) as the pair row \(d^k z^{de}\). At each product \(n\), complementary divisors interchange \(d,e\). The diagonal contributes \(d^k z^{d^2}\), and \(d<e\) contributes \((d^k+e^k)z^{de}\). This is exhaustive and disjoint by the three comparison cases and the involution. The bound \(\sum_{d\mid n}d^k\le n^{k+1}\) justifies absolute convergence. Strip prime powers independently in both coordinates and keep the comparisons or the exact merged form. For \(k=3\) the weights multiplied by 240 are the nonconstant coefficients of the usual \(E_4\) Fourier series.

**Exclusion 1 (fixed-prime support).** A finite catalogue of fixed-prime-support native families, with finitely many exceptional indices, cannot cover a row in which infinitely many primes occur as divisors of native indices. Choose a prime outside the union of the support sets and the prime divisors of exceptional indices. This applies to binary \(\ln2\), its odd log variants, both odd Dirichlet rows, the Lambert pair source, and the four BBP rows for \(\pi\) since the \(4\bmod8\) lane contains \(4q\) for every odd prime \(q\). For the binary and ternary \(\ln2\) axes, even supplementing such a catalogue with bounded-offset exact unweighted reset packets cannot cover all sufficiently large prime seeds, by Theorem 4 and its ternary counterpart. No permutation, regrouping or classification claim outside these respective cover rules follows.

**Exclusion 2 (integer-radix exponential mismatch).** Suppose original atoms equal \(c\lambda^j/(aj+d)^s\), with \(c\ne0\), \(a,d,s\) positive integers, and rational \(0<|\lambda|<1\). A finite same-index catalogue whose terms have the form \(F(j)b^{-rj-t}\), \(b\ge2\) integer, \(r>0\) rational, \(t\) rational, and \(F\) rational-function, requires \(|\lambda|=b^{-r}\) for some lane. This also holds for finite sums on each cell of a finite partition, allowing distinct integer radices. On an unbounded cell, combine terms with equal exponential rate and discard identically zero coefficients. The slowest remaining rate dominates: the logarithm of the magnitude of its nonzero rational-function coefficient (or finite sum with constant real factors) is \(O(\log j)\) from leading terms. Taking absolute \(j\)-th roots gives the rate equality. Raising to the denominator of \(r\) shows that every prime valuation of \(|\lambda|\) must be nonpositive. Thus neither \(3/4\) in the native BC-26 row nor \(3/8\) in the specified \(\ln10\) correction fits. The alternative \(1/3\) row of BC-26 illustrates the dependence of the exclusion on the chosen source.

## 6. Lean and engine handoff

1. **Source.** Formalize the inverse pair \(n\mapsto(n/p^{v_p(n)},v_p(n))\) and \((m,j)\mapsto mp^j\) on positive naturals with \(p\nmid m\). Prove the lane restriction by reducing powers modulo \(M\), and prove the finite cutoff bounds \(m\le n\), \(p^j\le n\). Derive infinite reindexing from absolute summability.
2. **Inputs.** Reuse LS-01, the Stoneham power theorem and rational affine invariance for §1. The packet argument extends the zero-offset setting of GF-286. The BBP value and the prime number theorem enter only where cited.
3. **Collective carry lemma.** For a finite index type define \(e=\sum_i\operatorname{fract}(2^nR_i)-\lfloor \operatorname{fract}(2^nA)+\sum_i\operatorname{fract}(2^nR_i)\rfloor\). Prove \(\operatorname{fract}(2^n X)=\operatorname{fract}(2^n A)+e\) by eliminating integer parts. Prove the exact telescope over a finite range and the bound \(|e_0-e_N|\le2\). Prove the piecewise identity for \(\operatorname{fract}(-t)\) on \(0\le t<1\). The limit theorem uses division by \(N\).
4. **Family-sieve lemma.** The least true predicate plus a final default gives one owner for every atom. The sum over its finite fibers equals the finite native sum, with a second lemma from the pointwise coefficient identity. For resets, formalize the modular congruence for \(2^{-m3^j}\), the diagonal substitution, the interval bounds for all normalized exponents, and the local nonzero witness obtained by clearing \(H\). These are finite arithmetic statements before any shell-counting or limiting argument.
5. **Decisive open step.** For the binary partition of §1 the necessary and sufficient condition is zero mean defect. Verified threshold balance, or continuous reflection with the signed boundary condition, would suffice. The shared 3-adic prefix resets supply neither hypothesis by themselves.
6. **Replay.** The verifier compares cutoff-indexed sums and ownership, tests carry and reflected seam identities including exact and near hits, exercises completed packet and signed-weight checks, and checks explicit witnesses of the exclusions. The asymptotic claims use the paper proofs.
