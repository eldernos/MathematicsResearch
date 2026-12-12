# Phase 58 W1-D review · Grok 4.7 xhigh

**Verdict: Accept.**

Audited, read-only: `notes/phase58/w1-d-euler-pi-astra.md` and `scripts/phase58_w1_d_euler_pi_astra.py`. This file is the only write. No commit.

No Critical, Major, or Minor findings. Two Nits are recorded at the end; neither changes a stated constant, a share limsup, the multiplicity cap, or an evidence label. Cross-provider AI review is not independent human peer review.

## Replay receipt

Windows CPython 3.13.13. Both isolated commands exited 0, with empty stderr and byte-identical LF stdout. Raw bytes were hashed in-process; a shell redirect was not used.

```sh
python -I -B scripts/phase58_w1_d_euler_pi_astra.py
python -I -B -O scripts/phase58_w1_d_euler_pi_astra.py
```

- Script SHA-256: `732049a4ecc64f7fac0bc651198efdd54f61b81810e7960f37b19c7caaddf9b8` (15,178 bytes), matching the note.
- Pinned BA-264 input SHA-256: `6871b9cbd1011c1aa8ed62b21eb161c27912918b4ed7fb655d659cc8ee9a9c30` (12,841 bytes), matching the note.
- Stdout SHA-256: `af8a294d96658f4d82aa0bb6e57839438a069ef417f58c414e3e7df72a2148b0` (1,564 bytes, LF only), matching the note.
- Empty stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, matching the note.

An independent `ast.walk` of both files, separate from the script's own checker, found no `ast.Div`, no `ast.Assert`, and no `float` or `complex` constant, name, or attribute. The self-check, which also audits the pinned control source, agrees. Every integer printed by the verifier matches the note, including the six all-carry exponents, the three exceptional sets and run lengths, the hexadecimal hit counts, and the two grid-radius counts.

## Euler valuations and the signed box

The block recurrence \(D_0=D_1=1\), \(D_{m+1}=(4m+2)D_m+D_{m-1}\) reproduces the ordinary denominators. For \(m\ge1\),

\[
q_{3m-1}=(D_{m+1}-D_m)/2,\qquad
q_{3m}=(D_{m+1}+D_m)/2,\qquad
q_{3m+1}=D_{m+1},
\]

with the first triple \((q_2,q_3,q_4)=(3,4,7)\). The step from \(m\) to \(m+1\) uses partial quotients \(2(m+1),1,1\), and the same closed form reappears. Every \(D_m\) is odd. This is Euler's continued fraction, correctly marked **External input**.

Write \(R_t=D_t/D_{t-1}\), extended by \(D_{-1}=-1\), so \(R_0=-1\) and \(R_1=R_{-1}=1\). The Phase 54 five-adic law supplies \(v_5(R_t-R_{t'})=v_5(t-t')\) inside each class modulo 5, with residues \(4,1,2,3,1\) on those classes, and the same law at 3. No \(D_t\) is divisible by 3 or by 5. For \(t=m+1\),

\[
v_\ell(R_{m+1}-1)=v_\ell(m)+v_\ell(m+2),\qquad
v_\ell(R_{m+1}+1)=v_\ell(m+1)
\]

at \(\ell=3\) and at \(\ell=5\). The two summands on the right cannot be positive together, since \(m\) and \(m+2\) differ by 2. The classes where \(R\equiv1\) are represented by the anchors \(1\) and \(-1\); the class where \(R\equiv-1\) is represented by the anchor \(0\). Dividing by the unit \(2D_m\) gives formula (2), including the rows where the valuation is zero. The dyadic triple matches the Phase 51 evaluation: for even \(m\) one of \(m,m+2\) has 2-valuation exactly one, so the power of 2 dividing that denominator is at most \(8(m+2)\). The verifier's 512 triples at each of 2, 3, and 5, and its 378 five-adic cross-determinants on \(D_j\) through index 64, agree with these identities. The comparison count is \(\sum_{j<64}\lfloor j/5\rfloor=378\).

The signed test (1) is the centered solution of \(\sigma(vz'-qw')=Q\). Reduction modulo \(q\) fixes the first coordinate, and \(B<q\) makes that coordinate the only candidate inside the box. Unimodularity produces the integral numerator \(m=(Qh-z)/q\) and the second coordinate \(w=Qj-mv\). Because \(B\mid Q\), the carries that realize this pair are exactly the class \(m\bmod B\). Thus some incoming carry meets the centered equation if and only if both coordinates lie in \([-B/2,B/2)\), and the pair is then unique. The exhaustive check on 12,700 boxes, of which 1,857 are nonempty, tests both directions of this equivalence on the same half-open lattice condition.

At each of the six BA-264 cuts \(6561,6568,6576,6583,6591,6598\), the hooked control rebuilds the inherited cylinder, and the literal Euler columns at scale \(3^{3u/4}\) place the first coordinate strictly outside the carry box. The certified floors are

\[
2|z|/B\ge2^{5199},2^{5220},2^{5227},2^{5202},2^{5225},2^{5228}
\]

in that cut order. One coordinate outside the box excludes every carry. These six comparisons give a finite certificate and no share.

The factorial splitting through \(16384!\) encloses \((b-1)e\) on a single integer for every digit place through shift \(65536\), with 32 guard places. For \(\delta=1/2\) the threshold at shift \(p\ge64\) is strictly smaller than \(b^{-31}\), so an exception would force 31 extreme digits. The longest extreme run from those shifts is 18, 11, and 8 in bases 2, 3, and 5. The shifts below 64 are decided by a one-unit Lipschitz bound on the certified digit cylinder, in both directions. The exceptional sets are exactly \(\{0,1,2,5,6\}\), \(\{0,1,2\}\), and \(\{0,1\}\). There is no exceptional arrival in \(64\le u\le65536\) in these three bases.

## Multiplicity in every base divisible by 5

The three coordinate changes

\[
(r,-r-2s'),\qquad(r-s',r+s'),\qquad(2r-s',-s')
\]

have determinants of magnitude 2. For a primitive row, the image coefficients are therefore not both divisible by 5. A high power of 5 in \(2Q/g\) then forces both coefficients to be 5-adic units, and the ratio \(R_l\) must match the corresponding root. On the six projective rows \((1,0),(1,1),(1,2),(1,3),(1,4),(0,1)\) the five residue classes of \(R_l\) contribute \(3,3,1,3,2,3\) compatible pairs of type and class. The same six numbers were recomputed independently of the verifier. Inside one class the ratio isometry forbids two indices \(l,l'\le T_0\) once \(v_5(Q/g)>\log_5 T_0+5\). At one index and one pair type, the unimodular columns recover the reduced fraction. Each fixed primitive row therefore occurs at most three times.

The valuation hypothesis holds for late arrivals after an exceptional departure whenever \(5\mid b\), including bases coprime to 6: the carry satisfies \(0<|C|<b^K\), so \(v_5(Q/g)\ge uv_5(b)-K\log_5 b\), which eventually exceeds \(\log_5(N^A)+5\). Distinct arrivals on one chain have distinct reduced fractions, because a repeated nearest fraction would put the intervening first hit strictly below the threshold \(s\). This is the GF-510 cap, extended from bases divisible by 2 or 3 to every base divisible by 5.

## Marked index shares

An interior arrival is marked when the selected ordinary pair exposes an index \(\lambda=d\ell^j\) with \(j\ge1\), \(\ell\nmid d\), and \(d\le H\), read from formula (2). The third column of each triple is an \(\ell\)-unit and contributes no index. For large arrivals \(v_\ell(Q/g)\) exceeds \(v_\ell(q_k)\) and \(v_\ell(q_{k+1})\), and \(m_u/g\) is an \(\ell\)-unit, so the primitive coordinates have exactly those valuations.

The scale relation (5) is Stirling's estimate \(\log D_\lambda=\lambda\log\lambda+O(\lambda)\) on the column that brackets \(b^{\alpha u}\). It yields \(\lambda\le C_{b,\delta}Y/\log Y\). Each of the \(s_\ell(H)\) admissible \(d\) contributes at most \((\log Y-\log\log Y)/\log\ell+O_{b,\delta,H}(1)\) powers, which is (4). The same \(\lambda\) cannot mark two arrivals on one chain: an exceptional arrival is followed by a start at least \((2-\delta)u+O(1)\), while two columns attached to one \(\lambda\) differ by \(O(\log\lambda)\). Counting indices with multiplicity therefore obeys the same bound.

At \(H=1\) the labels are pure powers of \(\ell\). Successive labels multiply the arrival by at least \(\ell-o(1)\), while every greedy step multiplies by at most \(2+o(1)\). The factor \(2+o(1)\) is the inherited waiting envelope \(t(p)\le2p+O_b(\log p)\), uniform on the chain because every jump starts at or after \(p_0=\lceil(\log N)^2\rceil\). The resulting gap is at least \(\lceil\log_2 3\rceil=2\) steps at \(\ell=3\) and at least \(\lceil\log_2 5\rceil=3\) steps at \(\ell=5\). The limsup of the marked jump share is at most \(1/2\) in every base divisible by 3, and at most \(1/3\) in every base divisible by 5. These are bounds on the power-of-\(\ell\) subclass only.

For fixed \(H\), the ratios \(d'\ell^a/d\in[1,3]\) form a finite set. For every sufficiently small positive \(\delta<2-\sqrt2\), a single greedy step from an exceptional mark lands in \([2-\delta-o(1),2+o(1)]\), and the only surviving label ratio is 2. Unique factorization gives \(d'=2d\) and the same power of \(\ell\). A run of adjacent marks therefore has length at most \(L=1+\lfloor\log_2 H\rfloor\), and the limsup of the marked share is at most \(L/(L+1)\). The chain \(1,2,4,\ldots\) shows that the combinatorial length is sharp for the test; it is not asserted to occur for \(e\).

If a subsequence attains the leading coefficient \(1/(\log b\log2)\), the Phase 57 packing forces \(J\sim X/\log2\). The increments of \(\log p_i\) are then at most \(\log2+o(1)\) and have mean \(\log2\), so their mean absolute deviation from \(\log2\) tends to zero. The increments of \(\log\log p_i\) are nonnegative and total \(O(\log X)\). Hence \(y_i=\log_\ell(p_i/\log p_i)\) has steps tending to \(\omega=\log_\ell2\) in mean absolute deviation. For each integer \(t\neq0\), telescoping \(e^{2\pi ity_i}\) and using that \(\omega\) is irrational (since \(\ell^a=2^b\) is impossible) sends every nontrivial Fourier mean to zero. The jump indices are equidistributed modulo one. A marked index has \(y_i\) within \(o(1)\) of the finite set \(\{\log_\ell(d/(\alpha\log b))\}\), so the marked share tends to zero along that subsequence. A marked share bounded below on every large horizon would raise the leading coefficient. At \(\ell=2\) one has \(\omega=1\), and this Fourier argument stops. The note leaves that case out of the claim.

The complements of (3) still contain ordinary rows and exceptional rows whose cofactors are unrestricted. No bound below 1 on the full exceptional share follows. Unrestricted \(\theta<1\), and any unconditional improvement of the leading coefficient, stay **Open**.

## Hexadecimal displacements of \(\pi\)

The BBP formula is the stated **External input**. The closed form

\[
c_k=\frac{120k^2+151k+47}{(8k+1)(2k+1)(8k+5)(4k+3)}
\]

was checked as a rational identity, and \(0<c_k<1/k^2\) for \(k\ge1\) supplies \(0<\tau_n<1/(15(n+1)^2)\). The omitted series after \(s\) explicit terms is strictly less than \(4/(15\cdot16^s)\).

The tangent additions \((a+b)/(1-ab)=q/(q+1)\) and \((z+r)/(1-zr)=1\) are polynomial identities, so

\[
\pi/4=\arctan a+\arctan b+\arctan r
\]

on the principal branch. For even \(m=2\lceil(t+4)/4\rceil\) and \(q=2^{t+3}P\), the alternating-series tail and the third angle contribute less than \(2^{-t}\) together. The verifier's fixed-point loop rounds each odd power outward, so its interval contains \(\pi\). With \(P\) the product of the odd primes through 512, every tested band divides \(P\).

For \(h=1\) the reconstructed \(W\bmod R\) uses the weight \(15=16-1\). The integer \(J\) is the unique integer in the widened interval (6), and the replay checks it against the exact BBP head difference. There are 121 candidate starts \(6\le n\le126\); the band is empty only at \(n=7\), leaving 120 pairs and 1,314 prime incidences. Clearance from both \(\pm1/2\) and from \(\pm1/4\) makes each of the 33 negative and 32 positive hits a genuine circular displacement of size at least \(1/4\). The sum of the certified lower distances, divided by 128, is at least \(24092/100000\).

The Phase 56 identity \(N(1-D_N)=\inf_I\bigl(N|I|+\#\{\text{outside}\}\bigr)\) converts those distances into the discrepancy bound. Each consecutive pair lying in an arc of length \(\ell\) contributes at most \(\ell\), and there are at most \(N\) such pairs in the sample. Every other pair is charged at most \(1/2\) to an outside endpoint, and each outside point meets at most two pairs, for a total of at most the outside count. The sum of all consecutive toroidal distances is therefore at most \(N(1-D_N)\). The prime-bearing subsum is smaller, and the certified lower bounds are smaller again, so

\[
D_{128}(\pi;16)\le1-\frac{24092}{100000}=\frac{75908}{100000}.
\]

The constant \(75908/100000\) is exactly \(0.75908\). The argument is sharp on a two-point oscillation, so the outside charge does not carry a hidden factor \(1/2\). This is a finite certificate for one prefix. It leaves \(D^-(\pi;16)<1\) open.

The binary reduction is an equivalence for every real \(x\). A positive limsup of \(N^{-1}\sum_{n<N}\|16^nx\|\) contributes one quarter of itself to the binary lag-one mean on \(4N\) points, because \(\|2^{4n+1}x-2^{4n}x\|=\|16^nx\|\). If that hexadecimal mean tends to zero, then \(\|2^{4n+r}x\|\le2^r\|16^nx\|\) for \(0\le r<4\), the binary phases concentrate at 0, and \(D_N(x;2)\to1\). The positive limsup for \(x=\pi\) remains **Open**.

## The common-origin obstruction

Fix one irrational target and packets \([a,b)\) with \(b=\lfloor3a/2\rfloor\). The entry modulus \(M_a\) is the product of the primes in \((b,3a]\). Each such prime already divides \(E_{a-1}\), because its single slot \(\lfloor p/3\rfloor\) lies before \(a\) and satisfies \(3r<p\le4r\) for large \(a\). The same modulus is coprime to \(Q_b\) and to every single-slot product \(R_n\) on the packet. The prime-number theorem gives \(\log M_a=(3/2+o(1))a\) with the natural logarithm, and \(\tfrac12\log16=2\log2<3/2\), so the grid is fine enough to absorb the factor \(16^{b-a}\).

Propagating the nearest entry lift by 16 changes only the entry coefficient. There are \(O(\log N)\) entries through \(N\). At an entry the correction is a difference of two lifts whose denominators divide \(E_{n-1}\). Adding a rational with that denominator preserves the least common multiple with \(E_{n-1}\) in both directions, so the coefficient lcm remains exactly \(E_n\). For a prime \(3n<p\le4n\), every correction through row \(n\) has prime factors at most \(3n\), hence is \(p\)-integral. The original signed single-slot residue, its unique slot, and the cancellation when \(p\mid16^h-1\) all survive.

Inside a packet the adjusted companion \(F+16^{-a}A_a\) has denominator coprime to the packet mask, and the signed difference between the BBP head and this companion equals the original signed difference at every row. The propagated rounding error is at most \(16^{n-a}/(2M_a)\), which is the exact covering radius of one entry grid. The series of adjusted coefficients sums to the chosen target. Positivity at the first entry follows by locking a long hexadecimal prefix of \(\pi\) before that entry; later entry corrections are exponentially smaller than \(c_n\asymp n^{-2}\).

The sparse target \(y=3+\sum_{j\ge0}16^{-2^j}\), or the same fractional digits attached to such a prefix, is irrational. Each spike contributes at most \(\sum_{r\ge1}16^{-r}=1/15\) to \(\sum\|16^ny\|\), and the future spikes contribute \(O(1)\) altogether. The triangle inequality on the circle then bounds every lag mean by \(O(\log(2N)/N)\). The phases concentrate at 0, so \(D_N(y;16)\to1\) and \(D_N(y;2)\to1\). The construction therefore preserves every coefficient lcm, every single-slot residue in the band \(3n<p\le4n\), and all but \(O(\log N)\) literal coefficients, while every positive-density lag statement fails. The finite control at entries \(24,36,54,81\), through row 107, reproduces the lcm, the normalized residues, the packet coprimality, the propagated radius, and the signed identity; all 84 lag-one distances of the sparse target on starts \(24,\ldots,107\) lie below \(1/4\).

For packet width \(w=\lfloor ca\rfloor\) with \(0<c<2\), the largest entry denominator compatible with the companion mask and with every future individual single-slot test is (9). Primes \(p>3a\) have a later private slot and force the entry correction to be \(p\)-integral. Primes \(p\le b\) survive only as the powers of \(3,5,7\) already present in \(E_{a-1}\), each of size \(O(a)\). Primes \(b<p\le3a\) occur to exponent one. Thus \(\log G_a=(2-c)a+o(a)\), and the worst-case final-offset radius has logarithm

\[
c(1+\log16)-2
\]

after division by \(a\). The threshold \(2/(1+\log16)\) is approximately \(0.530\), so the packet \(c=1/2\) lies strictly below it and \(c=2/3\) lies strictly above it. The replay agrees with that split: on \(24\le a<128\) the radius is below one for all 104 half-width packets and for 5 of the \(2a/3\) packets. Equality in the threshold is left undecided, and a single prescribed target can land closer than the covering radius. An endpoint congruence alone constrains only the sum of the slots.

The positive-density input required for \(D^-(\pi;16)\le1-\rho\eta\) is not proved. The finite signed count and this fixed-origin obstruction are the outcomes actually reached.

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit 1.** The share bounds \(1/2\), \(1/3\), and \(L/(L+1)\) are limsup bounds. The comparison of \(\ell-o(1)\) with \(2+o(1)\) applies once the marked arrivals are large, and a finite horizon still carries an \(O(1/J)\) endpoint term. The argument establishes the stated limsups.

**Nit 2.** The closing Open sentence records unrestricted Euler shares, any strict leading gain for \(e\), and positive asymptotic genuine-hit density for \(\pi\). It does not repeat the identifiers \(D^-(\pi;16)<1\), `OB-07`, and `OB-16`. Those three stay open for the reasons in the next section.

## Evidence labels

Euler's continued fraction is an external input and is used for the denominator shapes, the ratio scale, and the inherited waiting envelope. The ratio isometries, the signed box, the base-5 multiplicity cap, the marked-share limsups, the equidistribution consequence, the arctangent head, the binary equivalence, and the common-origin counterexample are paper arguments. The BBP formula and the prime-number theorem are external inputs, named where they are used. Davis's all-denominator bound remains the cited source of the uniform envelope in the earlier notes; this note invokes that envelope through those notes and through the continued-fraction growth.

The six all-carry exclusions, the exceptional sets through shift \(65536\), the length-128 displacement count, and \(D_{128}(\pi;16)\le75908/100000\) are finite certificates. The conditional leading-coefficient statement is conditional. Unrestricted \(\theta<1\), any unconditional gain over \(1/(\log b\log2)\), \(D^-(\pi;16)<1\), prescribed hexadecimal digit occurrence for \(\pi\) (`OB-07`), and prescribed ternary digit occurrence for \(e\) (`OB-16`) remain open. No benchmark or registry status changes. Cross-provider AI review is not independent human peer review.
