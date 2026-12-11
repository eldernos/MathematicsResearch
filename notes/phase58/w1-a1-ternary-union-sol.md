# Ternary square-residue escape for √5

Phase 58 Wave I, Track A1. Base commit cfe6a7ed4c0e967e710e0cd3be28db5c11006695. Positions are one-based fractional trits. Write \(h=3^m\), \(x=\sqrt5\), \(d=2x\), \(P_m=\lfloor hx\rfloor\), \(u_m=hx-P_m\), \(D_m=5h^2-P_m^2\), and \(r_m=(P_m^2\bmod h)/h\). The target is \(\forall K\,\exists m>K\) with \(r_m\in[0,1/20000]\cup[4/81,1/2]\). **Open.**

- **Best prior bound.** The kernel-verified raw band \([4/81,1/2]\) forces a 1 within two trits at \(m\ge4\). Phase 57 gives a six-trit band \([0,1/20000]\) at \(m\ge12\), and its exchange also gives \([25,503]/1000\) for two trits at \(m\ge12\). The exchange's synchronized endpoint tests retain at most two continuations, or exactly the indicator of the genuine continuation when its period-eight integral carry starts from a genuine prefix. [Lean statement](../../NormalityChecker/Phase57TernaryCarry.lean#L624) · [Six-trit band](../phase57/w1-a2-ternary-square-astra.md#2-two-forbidden-residue-intervals-at-arbitrary-cuts) · [Synchronized carry](../phase57/w2-ex-quad-ab-astra.md#2-synchronizing-the-carry-and-the-observed-branch)
- **Smallest useful success.** The cut-dependent intervals below give the sharp endpoints for their respective two- and six-trit cylinder tests. The genuine raw residue is nonzero at every \(m\ge2\), and the reflected residue at every \(m\ge3\). The first genuine hit of the small band among cuts \(12\) through \(100000\) is \(m=32415\). **Paper proof** for the endpoint and nonvanishing statements. **Finite certificate** for the first hit.
- **First missing implication.** From eventual omission and the full Archimedean floor condition \(0<D_m<2P_m+1\), one still needs to exclude an infinite survivor of the actual prefix recurrence. Ordered pair mass and synchronization of the square and companion phases modulo any fixed dyadic integer allow arbitrarily long outer windows after arbitrary bridges.
- **Falsifying control.** For any genuine anchor, any prescribed finite outer word, and any fixed dyadic lift divisible by eight, §3 constructs a rational ending in alternating outer trits. It passes the exact modular endpoint tests through the prescribed window. The associated nonzero polynomial level has the same prefix and same-cut companion carry. The unmodded norm inequality distinguishes the control at the first tested cut. The limiting graph also has an infinite alternating cycle. Sections 2 and 4 give the separate thin-support and periodic-denominator checks.
- **Proposed new input.** Prove a return or separation estimate for the *level-zero* trajectory under \(0<D_m<2P_m+1\), using correlations between genuinely distinct cuts. A smaller target is to show that the residues at cuts \(m=i+j-4\) associated with distinct late occupied columns cannot all stay on the same permitted side of the sharpened gap after integer wrap. An estimate for their unreduced masses alone has the controls in §2.

## 1. Forcing endpoints and exact nonvanishing

**Paper proof.** Define \(f_h(u)=du-u^2/h\) and \(e_h(u)=(9/2-d)u+u^2/h\). The genuine identities are

\[
D_m=hf_h(u_m),\qquad r_m=\{-f_h(u_m)\},\qquad
P_{m+1}=3P_m+a_{m+1},\qquad
D_{m+1}=9D_m-6P_ma_{m+1}-a_{m+1}^2 .
\]

The recurrences also hold for a symbolic prefix when \(D_m=5h^2-P_m^2\). The floor bounds, equivalently \(P_m^2<5h^2<(P_m+1)^2\), are what select the genuine prefix.

If the next two trits are outer, write \(u_m=(j+v)/9\) with \(j\in\{0,2,6,8\}\) and \(0<v<1\). On each cylinder \(f_h(u)-j/2\) increases with \(u\). The least left endpoint is \(-e_h(8/9)\) and the largest right endpoint is \(1/2-e_h(1/9)\), since \(e_h\) is increasing. Reflecting modulo one therefore gives the following two-trit forcing band at \(m\ge4\).

\[
\left[e_h(8/9),\ \frac12+e_h(1/9)\right].
\tag{1}
\]

Both closed endpoints are valid for the genuine irrational tail. The adjacent limits from within the cylinders \(22\) and \(00\) make the endpoints sharp for this argument. This sharpness concerns the ranges of real tails in the cylinders. It makes no density assertion about the actual orbit.

For the six-trit bound put \(s_j=163j/729\) and \(t_j=s_j+1/729\) for \(1\le j\le4\). For \(h\ge3^{12}\), exact comparisons give \(f_h(s_j)<j<f_h(t_j)\). The four cylinders \((s_j,t_j)\) begin with \(020001,110002,200010,220011\), respectively. The function \(f_h\) is strictly increasing, and \(j-f_h(s_j)=j(1-163d/729)+j^2(163/729)^2/h\) increases in \(j\). It follows that the closed band

\[
\left[0,\ 1-\frac{163d}{729}+\frac{(163/729)^2}{h}\right]
\tag{2}
\]

forces a 1 within six trits at \(m\ge12\). Indeed \(r_m=\lceil f_h(u_m)\rceil-f_h(u_m)\) and a residue in (2) has ceiling in \(\{1,2,3,4\}\). For \(j=1\), the preceding six-trit cylinder \(020000\) approaches \(s_1\) from below, so any enlargement of the right endpoint fails as a cylinder exclusion. Again \(u_m\) is irrational, which handles equality at \(s_1\). The script checks (1) contains the stated Phase 57 band and (2) strictly exceeds its old right endpoint.

**Conditional · Paper proof.** Under eventual omission, every sufficiently late cut with \(a_{m+3}=2\) satisfies \(1/2<r_m<521/750\). Indeed \(v=u_{m+2}>2/3\), and \(f_h(u_m)-j/2=v/2-e_h(u_m)\) lies strictly between \(1/3-7/250\) and \(1/2\) for \(m\ge12\). Here \(e_h(1)<7/250\). Each such 2 charges a distinct cut. Conversely, an avoiding cut with \(0<r_m<1/2\) has \(v/2<e_h(u_m)\), hence \(v<14/250<2/27\). Its trits \(a_{m+3},a_{m+4},a_{m+5}\) are all zero. Irrationality together with eventual omission makes each outer digit occur infinitely often. Consequently either 1 recurs or \(r_m\in(1/2,521/750)\) cofinally, with a distinct-cut count at least the late 2 count in the latter case.

**Paper proof.** If \(r_m=0\), then \(3^{\lceil m/2\rceil}\mid P_m\). Set \(n=\lfloor m/2\rfloor\). Dividing \(P_m\) by \(3^{m-n}\) gives \(P_n\), a lower approximant with \(0<3^nx-P_n<3^{n-m}\). For \(m\ge2\), \(n\ge1\) and the integer \(D_n=5\cdot9^n-P_n^2\) is in \(\{1,2,3,4\}\) if \(m\) is even and equals 1 if \(m\) is odd. Reduction modulo nine leaves only \(D_n=2\) in the even case, and excludes the odd case. Reduction modulo eight then gives \(P_n^2\equiv3\pmod8\), impossible. For the reflection \(3-x\), zero residue instead means \(3^{\lceil m/2\rceil}\mid P_m+1\). The corresponding upper numerator \(U=(P_m+1)/3^{m-n}\) has \(0<U-3^nx<3^{n-m}\). Thus \(U^2-5\cdot9^n\) lies in \(\{1,2,3,4\}\) for even \(m\) and equals 1 for odd \(m\). Modulo nine and eight leave only 4 in the even case. Then \((U-2)(U+2)=5\cdot9^n\), with positive coprime odd factors differing by four. Distributing the prime powers leaves \(U-2=5, U+2=9\), \(n=1\), as the only case with \(n\ge1\). The reflected residue is indeed zero at \(m=2\). These exclusions concern zero itself and give no positive constant lower bound.

## 2. Distinct cuts and the dense and sparse mass tests

**Paper proof.** For a fractional digit prefix write \(W_k(m)=\sum_{1\le i,j\le m,\ i+j=k}a_i a_j\) and \(S_m=\sum_{k>m}W_k(m)3^{m-k}\). These sums include both orders and all collisions. The exact relations are \(r_m=\{S_m\}\) and \(T_m=S_m+D_m/h\in\mathbb Z\). The polynomial-head carry is \(T_m=3T_{m-1}-4a_m-\sum_{i+j=m,\ i,j\ge1}a_i a_j\). These identities hold on every prefix, including the controls in §3.

If avoidance begins after \(L\), and \(m\ge2L\), the early contribution at \(k>m\) is exactly \(2\sum_{1\le i\le L<k-i\le m}a_i a_{k-i}\). Every product in a column past the cut has at least one late endpoint, and each resulting column is a multiple of four. Each distinct pair of 2s at positions \(i,j\ge4\) gives \(8/81\) mass at \(m=i+j-4\), while a diagonal gives \(4/81\). Under eventual omission (1) forces \(S_m>1/2+e_h(1/9)\) for each sufficiently late such cut. Several ordered pairs with the same sum charge one cut. Summing over a set of distinct cuts pays at most \(1/2\) in total geometric weight per ordered pair, or \(1/(2\cdot3^H)\) after omitting the next \(H\) columns at every cut. A pointwise bound for the omitted mass is \(2m/3^H\) since \(W_k(m)\le4m\). The pairwise bound applies at the upper end of a sum over cuts, including products that cross its terminal column. For fixed \(L\), removing early–late products loses at most \(2L|E(N)|\) distinct columns, where \(E(N)=\{i\le N:a_i>0\}\). This is \(O_L(\sqrt N)\) on square-root-sparse scales and can be \(O_L(N)\) on dense scales.

**Paper proof.** Alternating outer trits after a prefix give a dense control for the mass tests in both orientations. More generally, for either color on an arithmetic progression of step two, a sum in the proper residue class in \((m,m+2]\) receives linearly many ordered pairs with both endpoints in the prefix. The exact finite modular realization of alternating windows is in §3. To test sparse supports, let \(A\) consist of the nonnegative integers whose binary 1 bits lie exclusively in the even places or exclusively in the odd places, with the units bit numbered zero. Splitting the bits represents every nonnegative \(n\) by a sum of two elements of \(A\). The count of \(A\) up to \(N\) has order \(\sqrt N\), by counting subsets of either parity among the first \(\lfloor\log_2 N\rfloor+1\) binary places. Fix a prefix length \(L\), use \(t\ge L+4\), and place 2s at \(t+A\), with zeros elsewhere after \(L\). Every \(m\ge2t-1\) has an actual ordered representation at \(k=m+1\), using two endpoints between \(t\) and \(m\). Thus \(S_m\ge4/3\) at every such cut and every diagonal or distinct-pair test has mass above the upper endpoint of (1). The complement is dense and, in the reflected orientation, it supplies linearly many representations at \(m+1\): of the linearly many candidate endpoints, only \(O(\sqrt m)\) choices hit the sparse support at either endpoint. The same argument works after arbitrary early trits. To produce at least \(R\) ordered representations in every sufficiently late column, replace \(A\) by \(A+\{0,\ldots,R-1\}\) and distribute \(R-1\) between the two endpoints in all \(R\) ways. This increases the square-root count constant with \(R\). These thin-basis examples test occupancy and lower mass, including bounded windows and the dense opposite color. They make no claim about square-residue avoidance or about saturating a fixed sharp square-root count coefficient.

## 3. Long exact modular survivors and a cycle in the relaxed graph

**Paper proof.** Fix an arbitrary genuine anchor depth \(n\ge20\), any length-\(H\) outer word of value \(z\), and \(M=2^k\) with \(k\ge3\). Put \(s=3^H\) and \(v=(z+1/4)/s\). We construct a rational \(\xi\) in the anchor cylinder and a quadratic trial point \(\zeta\ne x\) that agree through the anchor, a finite bridge, and the prescribed word. Beginning just after the bridge, their common prefix tests admit \(\zeta\) as the witness at every cut with the requisite trits available, using the same lift modulo \(M\) and the same companion carry. The rational \(\xi\) has the word followed forever by \(0202\ldots\).

Take integers \(A,B\) from \(A+B\sqrt5=(9+4\sqrt5)^j\) with \(B>0\) and \(B\ge8Ms\). Then \(A\) is odd, \(A^2-5B^2=1\), and for \(q=MB/2\) we have \(\gcd(A,q)=1\) and \(|d-2A/B|<1/(2B^2)\). Choose \(h=3^a\) with \(a\ge n\), \(h>16s(q+3)^2\), and \(p=\lfloor hx\rfloor-q-2\) in the genuine depth-\(n\) cylinder after rescaling. This exists since \(x\) is strictly inside that cylinder. For \(0\le j'<q\) set \(\xi_{j'}=(p+j'+v)/h\), \(F(X)=X^2-5\), and \(\theta=hF(\xi_0)\). The phases \(\theta+2Aj'/B\bmod M\) are a uniform grid of mesh \(M/q\). Choose \(j'\) with grid phase within \(M/(2q)=1/B\) of a multiple of \(M\). The true phase differs from this grid value, modulo \(M\), by at most

\[
q|d-2A/B|+\frac{2(q+3)q}{h}
 < \frac{M}{4B}+\frac1{8s}.
\]

Here \(h(F(\xi_{j'})-F(\xi_0))=j'(\xi_{j'}+\xi_0)\) and both trial values are within \((q+3)/h\) of \(x\) from below. With \(\xi=\xi_{j'}\), the resulting \(|hF(\xi)-MJ|<1/(2s)\) for an integer \(J<0\). The sign follows from \(\xi<x-2/h\) and \(F'>4\) in the anchor. Set \(\zeta=\sqrt{5+MJ/h}\). The shorter distance from \(\xi\) to either endpoint of its prescribed \(H\)-trit cylinder is \(1/(4hs)\), so \(F'>4\) implies \(\zeta\) lies strictly inside that cylinder. This gives a constructive bridge for any \(H\); its length and level may depend on \(H\).

To check the lifts, let \(t=a+\ell\) be a cut of this common word, \(h_t=3^t\), \(P=P_t(\xi)=P_t(\zeta)\), and \(v'=h_t\zeta-P\). Then

\[
\frac{P^2-5h_t^2}{h_t}+\frac{2P}{h_t}v'+\frac{(v')^2}{h_t}
   =3^\ell MJ.
\tag{3}
\]

This is the exact period-\(M\) endpoint witness. If \(\eta=(\zeta-1)/2\), it has polynomial \(X^2+X-1\) with phase \(3^\ell MJ/4\) at the same cut. Its prefix is determined by \(P\) and \(h_t\), since the incoming carry is \(c=(P-h_t)\bmod2\) and its prefix is \((P-h_t-c)/2\). Thus the exact paired endpoint witnesses share a carry. Adding the unreduced \(S_t\) to the quadratic tail term in (3) gives \(T_t+3^\ell MJ\), so the integral carry is matched modulo \(M\), including modulo eight. This calculation retains the early prefix, colliding columns and terminal carries. The two raw bands in the mission are avoided wherever their horizons fit: reduce (3) modulo one and apply the strict outer-cylinder exclusions with \(2\zeta\) in place of \(d\). Their strict margins persist over \(D_- - 2\cdot3^{-20}<2\zeta<D_+\) with the rational brackets \(D_\pm\) used in the verifier. At the tested cuts the rational control has \(D_t>2P+1\), since even \((P+1)/h_t<x\). It therefore passes the recurrences and modular hypotheses while failing the exact normalization that identifies the genuine root. The same construction works if the finite prescribed word is a prefix of the thin-basis word.

Either companion carry can be prescribed in the construction. Restrict \(j'\) to the parity giving the desired \(c\) at the graft. Since \(q\) is even and \(A\) is odd, this doubles the grid mesh, replacing the rounding error \(1/B\) by \(2/B\). The total error remains below \(1/(2s)\). The carry stays fixed through every appended outer trit because \(P-h_t\) changes to \(3(P-h_t)+a_{t+1}\).

**Paper proof with finite certificate.** A concrete finite relaxation uses the half-open \(1/1000\)-cells of \(\sigma=-(D_m/h)\bmod8\). For \(m\ge20\) it covers every genuine state since the exact update on a trit \(a\) is

\[
\sigma_{m+1}=\{3\sigma_m+(2P_m/h)a+a^2/(3h)\}_{8},
\]

where braces with subscript 8 give the representative in \([0,8)\). Enclose the additive term by \(a[D_- -2/3^{20},D_+ + 2/3^{20}]\) for \(a=0,2\), and retain every intersecting target cell. Omit cells whose entire projection is in a forbidden band. This graph has the two-cycle with limiting tails \(u=1/4,3/4\), letters \(0,2\), and phases \(\sigma=\{-du\}_8\). These phases lie in cells 6881 and 4645 and their residues avoid both raw bands with strict slack, including the stronger Phase 57 two-trit raw band. With \(c=1\) the companion tails are \((u+1)/2\) and alternate between \(5/8\) and \(7/8\). The exact carry transport at the limit agrees with those lifted phases. Even retaining the limiting unwrapped value \(-du\) and the tail update leaves this cycle. No ranking that decreases on every allowed edge proves escape in this graph. The cycle is a limiting state calculation. Equation (3) supplies explicit finite realizations with actual integer prefixes and a common lift; it does not give one integer-prefix orbit that shadows the cycle indefinitely.

For an aperiodic sparse path in the same relaxation, take the infinite thin-basis word from §2 and let \(u_m\) be its actual remaining ternary tail at each cut. The assignments \(\sigma_m=\{-du_m\}_8\), \(c=1\), and \((u_m+1)/2\) for the companion tail obey the limiting phase update and same-cut carry transport at every cut. The cylinder arguments for (1) and (2) with \(1/h=0\) place each raw phase outside the union. The actual pair columns of the word also pass the mass bounds from §2. The graph uses these limiting phases, while the additional requirement \(\sigma_m=(P_m^2-5h^2)/h\bmod8\) for the word's actual integer prefix still needs to be imposed when passing back to the genuine problem.

## 4. A rational denominator obstruction

**Paper proof.** Let \(y=A/(3^b q)\) in lowest terms with \(q>1\), \(3\nmid q\), and let \(p\) be the order of 3 modulo \(q\). Set \(C=(3^p-1)/q\) and \(K=q/\gcd(q,C)\). Fix a class of \(m\) modulo \(p\) with \(m\ge2b\), so the rational tail \(u=\{3^my\}\) is fixed. For \(m=m_0+jp\), the values of \(h y^2\bmod1\) run through a translate of a \(K\)-point uniform lattice because \((1+qC)^j\equiv1+jqC\pmod{q^2}\) and \(3A\) is prime to \(q\). The raw residue of the square prefix is \(\{h y^2-2yu+u^2/h\}\). If \(K\ge3\), the limiting lattice therefore meets the interior of \([4/81,1/2]\), whose length exceeds \(1/3\), and the decaying correction preserves infinitely many hits.

For \(q=4\), \(K=2\). In each parity class of \(m\), both limiting residues could avoid the open band only if their common representative modulo \(1/2\) lay in \([0,4/81]\). Between the two parities the representatives differ modulo \(1/2\) either by \(\pm(1/8-y)\) (opposite-sign linkage) or by \(\pm(y+1/8)\) (same-sign linkage, depending on the ternary valuation parity and numerator class mod 4), since the tails are \(1/4,3/4\) and the change in \(h y^2\bmod(1/2)\) is \(\pm1/8\). For \(11/5\le y\le9/4\), the opposite-sign gap has half-circle distance at least \(3/40>4/81\) and the same-sign gap has half-circle distance at least \(1/8>4/81\). Hence the rational trials in §3 eventually hit the large band infinitely often despite their permanently outer suffix. Terminating rationals have \(r_m=0\) for all sufficiently late cuts. Any other rational control with eventual raw-union avoidance must have \(K\le2\), so \(q^2\mid 2(3^p-1)\).

**Finite certificate.** For every period \(1\le p\le24\), factor \(2(3^p-1)\), take half its prime exponents rounded down, and enumerate all the divisors as candidates for \(q\). Test order exactly \(p\), then the \(p\) trits of each reduced numerator. The only outer-only candidates are \(q=4\), both numerators \(1,3\), already separated above. Thus no rational in \([11/5,9/4]\) with eventual outer-only period at most 24 passes the exact raw bands at every sufficiently late cut. This finite exclusion and the elementary lift obstruction are independent of the Archimedean floor estimate for \(\sqrt5\).

## 5. Transfer scope and replay

If union hits are cofinal, the horizon-six bound proves cofinal 1s in \(\sqrt5\). Applying \(2\varphi=\sqrt5+1\) at the very same cut, the Lean doubling carry theorem gives cofinal 0s and 2s in \(\varphi\). The two flip directions alternate, so a single companion occurrence supplies one aligned outer digit, while infinitely many supply both. The words \(102,120\) in the doubled value give all three trits in the original aligned three positions. A doubled 1 alone has no such middle-digit guarantee. The word \(111\) in \(8\varphi=4\sqrt5+4\) or \(8\sqrt2=\sqrt{128}\) gives all three trits of the original value within the aligned five positions. The other pair uses \(2\sqrt2=\sqrt8\), and needs a trigger in that pair. None of these transfers infers density from unbounded occurrence. [Doubling carry](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L142) · [Three-trit trigger](../../NormalityChecker/Phase57TernaryCarry.lean#L81) · [Five-trit trigger](../../NormalityChecker/Phase57TernaryCarry.lean#L489)

**Finite certificate.** The [standalone verifier](../../scripts/phase58_w1_a1_ternary_sol.py) uses exact integers and fractions. Its AST guard rejects floating-point and complex literals and constructors, true-division syntax, and optimization-sensitive assertions. Six negative fixtures exercise the guard. The replay verifies the geometric margins, lifted cycle, three exact bridges, 505 thin-basis cut representations, the rational period screen, and both raw bands on genuine cuts \(12\) through \(100000\). The genuine recurrence is cross-checked with integer square roots every 4096 positions and independently at every small-band hit. The square-root computation at the larger cuts is finite evidence only.

~~~sh
python -I -B scripts/phase58_w1_a1_ternary_sol.py
python -I -B -O scripts/phase58_w1_a1_ternary_sol.py
~~~

Windows 11, CPython 3.13.13 (Anaconda, 64-bit). Both local replays exited 0 with empty stderr and byte-identical 742-byte stdout with CRLF line endings. The scan found 8 small-band hits and 40013 large-band hits. The small-band cuts were \(32415,52432,66087,71044,77331,83146,83147,89852\). The first has following word \(110002\).

- Script SHA-256 (13258 bytes): `0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f`
- Raw stdout SHA-256: `cd24be1952816c88ab9439a3ab9b1b1d2a40f0664c26e931111c409f9b3d42f3`

**Evidence.** The infinite deductions here are **Paper proof** with no load-bearing **External input**. The consequences under eventual omission are **Conditional**. The numerical scan and bounded rational exclusions are **Finite certificate** results. [OB-02](../../docs/benchmarks/occurrence-benchmarks.toml#L35) remains **Open**. This is author self-review, and cross-model review is not independent human peer review.

