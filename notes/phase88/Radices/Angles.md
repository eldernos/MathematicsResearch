# Radix discrepancy for π and arctan(1/2)

These are comparison routes. The [independent common-fibre proof](SharedFibre.md) gives a stronger asymptotic result for both numbers without the two preliminary inputs.

Let \(D_N(x;b)\) be the extreme discrepancy over half-open intervals of the orbit points \(\{b^n x\}\), \(0\le n<N\). All logarithms are natural unless marked otherwise. Write \(F(N)=(\log N)^{5/4}/(\log\log N)^{3/4}\) for large \(N\).

| Number and scope | Lag-one event | Prefix count | Gap from maximal discrepancy | Evidence and uniformity |
| --- | --- | --- | --- | --- |
| π, every fixed integer \(b\ge2\) | \(\|(b-1)b^n\pi\|\ge 1/(b+1)\) | \(\gg F(N)\), even with spacing \(\lfloor\log_b N/2\rfloor\) | \(N(1-D_N)\gg_b(\log N)F(N)\) | **Conditional** on Darling's Theorem C. Count constant and onset can be chosen uniformly in \(b\). The discrepancy claim has fixed-base constants and onset. The numeric onsets have not been evaluated. |
| arctan(1/2), every fixed integer \(b\ge2\) | Same event with \(x=\arctan(1/2)\) | \(\gg\log N\), with the same spacing | \(N(1-D_N)\gg_b(\log N)^2\) | **Paper proof** using the classical Rosser–Schoenfeld bound. The ordinary approximation constant is explicit, the hit count can use a common constant and onset, and the discrepancy estimate is effective for fixed \(b\). |
| arctan(1/2), every fixed integer \(b\ge2\) | Same event | Count divided by \(\log N\) tends to infinity | \(N(1-D_N)/(\log N)^2\to+\infty\) | **Conditional** on Darling's earlier fixed-base partly smooth result. Its eventual cutoff may depend on \(b\) and on the fixed exponent slack. |

These bounds give additive distance from the maximum. They are compatible with discrepancy tending to one and supply no limiting digit frequencies. The scope is Phase 88 D2–D3 at base `fa73d60f7b49455953a164a74c8ae4d362bd58f6`. Cross-model review is not independent human peer review.

## 1. The π input and its versions

Darling's [Hexagon record](https://hexagonmath.org/2612.03143v1) listed v1 as current on 23 December 2026. The PDF is dated 16 December and the record dates the posting 17 December. The unversioned and v2 URLs did not supply a further text. The [aiXiv record](https://aixiv.online/abs/2612.06327) indexes this same paper. The number 2612.03143 on arXiv belongs to an unrelated paper.

In [v1, §2, (3)–(5), p. 2](https://hexagonmath.org/pdf/2612.03143v1#page=2), take any integer \(a\ge0\) and define

\[
h=2^a,\quad W=64h,\quad m=100(a+6)W^2,\quad
\sigma=\frac1{100(m+1)},\quad
\mathcal M=2(m+2)^{m+2}(1+(m+2)/\sigma)^{m+2},\quad
T=2^{2m+4}\mathcal M+W^{10}.
\]

Theorem C fixes an integer \(b\ge2\) and real \(0\le\delta\le1\) for the whole tuple. Each written pair has \(p\in\mathbb Z\), \(q=cb^v\ge2\), \(c,v\in\mathbb N\), \(1\le c\le q^\delta\), and \(|\pi-p/q|\le q^{-(1+\delta+1/h)}\). Cofactors may vary, and the pairs can be unreduced or represent repeated rational values. The theorem excludes \(m\) such pairs whose weights \(w_i=\lceil\log q_i\rceil\) satisfy \(w_1>T\) and \(w_{i+1}>Tw_i\) at every successive pair. Both growth comparisons are strict. The weight uses a ceiling in the numbered PDF. At \(\delta=0\) the cofactor is 1. At \(\delta=1\) one may set \(v=0\).

The public record distinguishes the [audited proof revision ebcafab](https://github.com/DollhouseMCP/pi-exchange-complexity/tree/ebcafabfddff246feddae47d693f0f80ad5c7ef1) and the [portable source revision 32ca491](https://github.com/DollhouseMCP/pi-exchange-complexity/tree/32ca4913ccfd96603b6c83b9509111036f181c5b). It reports that their Lean files agree and that the portable changes affect two paths. Sections 10–11 identify `PiExchange.theoremC` in the Conclusions module, a grouped Lean 4.34.1 build and external kernel replay. We checked the public statement, provenance and scope here. The outside kernel replay is the author's report. The Hail replay below concerns only our finite controls.

The exact difference from the earlier \(\pi\) interpolation assembly is the move from a product-of-earlier-weights hypothesis to successive ratios. In [§§3–4](https://hexagonmath.org/pdf/2612.03143v1#page=3), Lemma 2 uses the basis comparison for **every pair** of bases in two families sharing their positive-index vectors. In the proof it inserts the largest differing index into the second basis by displacing a smaller index, and uses the frames' agreement away from zero to extend back to a first-family basis of at least that weight. The comparison with the original second basis then fails. One cannot infer the same conclusion from comparing just a single pair of bases. The lemma supplies both logarithmic normal-space rigidity and ordinary fibre rigidity. Section 4 uses the resulting nonzero minor, a partly smooth arithmetic lower bound and an analytic upper bound with parameter \(H\) chosen only after fixing the alleged tuple. The published exclusion removes \(H\) from the conclusion. We use that exclusion as **External input**.

The [primary reproduction note](https://hexagonmath.org/api/files/16b96b17-58e1-440a-932a-341b261ce058) locates the two path changes in the verification script and identifies the post-patch, pre-ratio baseline as `718ba365539ff51802fa3d2d9a5a507bc23b9ec4`. The companion tree and Zenodo archive links did not supply their contents through the source reader. The correspondence between the two Lean trees is the author's report.

## 2. From the exclusion to logarithmic gap cost

For an integer \(d\ge1\), take the smallest power of two \(h\ge4d\), so \(4d\le h<8d\), and set \(\delta=1/h\), \(c=b-1\). Define the exceptional indices \(v\ge1\) by

\[
\|cb^v\pi\|\le b^{-v/d}.
\]

For each such \(v\ge h\), \(q=cb^v\) has \(c^{h-1}\le b^v\), hence \(c\le q^{1/h}\). Because \(q\le b^{v+1}\) and \(v/d\ge 2(v+1)/h\), the numerator nearest to \(q\pi\) gives error at most \(q^{-1-2/h}\). This includes \(b=2\), with \(c=1\).

Put \(V=\max(h,2T+2)\). For \(v\ge V\), \(w(v)=\lceil v\log b+\log c\rceil\ge v\log b>T\), since \(\log b>1/2\). For every \(v\ge1\),

\[
v\log b\le w(v)\le(v+1)\log b+1\le 4v\log b .
\]

Thus \(v'>4Tv\) implies \(w(v')>Tw(v)\). Greedily choose the least exceptional \(v\ge V\), then the least one strictly exceeding \(4T\) times the last choice. There are at most \(m-1\) choices. Every exceptional unit interval \([v,v+1)\) is covered by \([1,V)\) or one of the intervals \([e,4Te+1)\) at chosen indices \(e\). Consequently the union of all exceptional unit intervals has \(du/u\) measure at most

\[
E(d)=\log V+(m-1)\log(4T+1)\ll d^4\log^3(2d).
\]

Indeed \(m=O(h^2\log(2h))\) and \(\log T=O(m\log(2m))\) by (3). The estimate is uniform in \(b\).

For any real \(x\), call \(n\) a hit when \(\|(b-1)b^n x\|\ge s_b=1/(b+1)\). On a quiet stretch of integers \([s,t)\) with \(s\ge1\), the signed errors \(e_v\) to the nearest integer satisfy \(e_{v+1}=b e_v\). Indeed \(b e_v-e_{v+1}\) is an integer of absolute value \(<(b+1)s_b=1\). In particular for every \(v\in[s,t)\) with \(v\le d(t-1)/(d+1)\) we have \(\|(b-1)b^v x\|\le b^{-v/d}\). For \(x=\pi\) the segment up to \(\max\{s,\lfloor d(t-1)/(d+1)\rfloor+1\}\) is covered by exceptional unit intervals. The remaining log length is at most

\[
\log\!\left(\frac{t}{\max\{s,\lfloor d(t-1)/(d+1)\rfloor+1\}}\right)
\le \frac1d+\frac1{t-1}.
\]

For consecutive positive hits \(n_j,n_{j+1}\), first discard the portion of \([n_j,n_{j+1})\) below \(d\), of total log length at most \(\log d\) over all gaps. When \(n_j\ge d\), remove its first unit interval, paying at most \(1/d\). The residual nonempty integer stretch is quiet and \(t-1\ge d\). When \(n_j<d<n_{j+1}\), the stretch starts at \(d\) and needs no first unit removed. The estimate therefore gives, uniformly over finite prefixes,

\[
\sum_{j\le J}\big(\log(n_{j+1}/n_j)-3/d\big)_+
\le E(d)+\log d .
\]

The stretches charged to \(E(d)\) are disjoint. End gaps can be clipped by integer cutoffs before applying the quiet-stretch estimate.

## 3. Spaced hits and both discrepancy signs

Take \(P=\lceil\sqrt N\rceil\), \(K=\lfloor\log_b N/2\rfloor\). For large \(N\) at fixed \(b\), greedily select the first hit in \([P,N)\), then the first at least \(K\) after the preceding one. Partition \([P,N)\) into its \(M\) selected windows \([n,n+K)\) clipped at \(N\), and the at most \(M+1\) remaining quiet stretches. The initial and terminal stretches may be empty. The previous argument applied directly to these stretches gives

\[
\log(N/P)\le MK/P+E(d)+(M+1)(1/d+1/P).
\]

This also covers \(M=0\), and shows there are arbitrarily late hits. With \(L=\log N\), take \(d=\lfloor\lambda L^{1/4}/(\log L)^{3/4}\rfloor\) for a sufficiently small fixed positive \(\lambda\). Then \(E(d)\le L/8\) eventually and \(d(K+1)/P=o(1)\). This yields \(M\gg d L\gg F(N)\). Choosing spacing \(\max(1,K)\) makes the prefix count uniform in \(b\) by the common upper bound \(1+\log_2 N/2\) for the spacing.

For a half-open circular arc \(I\) of length \(l\), let \(O(I)\) count orbit points outside it, with multiplicity. The positive excess is \(1-O(I)/N-l\). Complements realize negative excess as positive excess, and every wrapped arc is the complement of a nonwrapped arc. Thus \(N(1-D_N)=\inf_I(O(I)+Nl)\). If \(l\le s_b/(2b^K)\), any adjacent orbit points \(y_i,y_{i+1}\) in \(I\) would have \(\|(b-1)b^i x\|\le l\). For \(i,i+1\in[n-K,n)\) at a selected hit \(n\), this propagates to \(\|(b-1)b^n x\|\le b^Kl\le s_b/2\), a contradiction. Each such block contributes at least \(\lfloor K/2\rfloor\) outside points. The blocks are disjoint and contained in \([0,N)\). Larger arcs pay at least \(Ns_b/(2b^K)\ge s_b\sqrt N/2\), so the infimum is \(\gg_b L F(N)\). This argument needs a positive fraction of outside points per short-arc block.

There is a second extraction using [Darling's Proposition 3](https://hexagonmath.org/pdf/2612.03143v1#page=6). At most \(m\ell\) dyadic indices are marked, where \(\ell=\lceil\log_2(8T)\rceil\), and an unmarked \(j\) has no Theorem C exception with \(b^{2^j}\le q\le b^{3\cdot 2^j}\). Choose \(h\ge32\) comparable to \(d\) as above and restrict to full bands \([P_j,2P_j)\subseteq[P,N)\) with \(P_j=2^j\). Every unmarked band has \(j\ge\ell\ge a\), so write \(P_j=hr\) with integral \(r\ge1\). Partition into cells of length \(8r\). If a cell beginning at \(v\) were quiet, its first error would be \(<s_b b^{-(8r-1)}\). Here \(8r-1\ge 2(v+1)/h\), \(v\ge h\), and \(q=cb^v\in[b^{P_j},b^{3P_j}]\). This gives the forbidden exception. Use only cells of even index beginning with index zero. The final cell has odd index, so there is a full unused cell between picks both within a band and across bands. For the chosen \(d\), \(8P_j/h\gg K\) and \(m\ell=O(d^4\log^3(2d))\). A sufficiently small \(\lambda\) leaves \(\gg L\) unmarked bands, each giving \(h/16\) picks. This proves the same spaced count without using the excess inequality.

For digits, if the three digits starting at place \(n+1\) are equal, the fractional parts at \(n,n+1\) share a two-digit prefix and differ by less than \(b^{-2}<s_b\). Hence each hit forces a change on one of the next two edges. This gives the same order of change counts with the harmless endpoint adjustment. A hit need not identify the edge, and an aggregate change count for \(b>2\) does not certify occurrence of a specified digit. Darling already proves the uniform order \(F(N)\) for digit changes. His Corollary 7 concerns a fixed Fourier frequency. The discrepancy deduction varies the test interval and gets an extra logarithmic factor by looking backwards from spaced hits.

[Yu's Theorems 1.1–1.2 and Corollary 1.4](https://hexagonmath.org/pdf/2612.00356v3#page=2) give eventual restricted-denominator estimates for fixed slack and a superlogarithmic change count. Their unspecified cutoffs do not allow the slack used here to vary with \(N\). [GF-524](../../phase60/w1-a-allradix-logpi-sol.md) applied those bounds to prove \(N(1-D_N)/(\log N)^2\to+\infty\). Neither proof above independently establishes the π tuple theorem. An ordinary finite irrationality measure, such as the [published Zeilberger–Zudilin bound](https://msp.org/cnt/2020/9-4/moscow-v9-n4-p06-s.pdf), supplies the weaker fixed-base logarithm-squared order by the waiting argument below.

## 4. An explicit Gaussian integral for arctan(1/2)

**Paper proof.** Put \(x=\arctan(1/2)\), \(z_\pm=2\pm i\). Then \(e^{2ix}=z_+/z_-=(3+4i)/5\) and the principal logarithm of this quotient is \(2ix\). The two embeddings of \(\mathbb Q(i)\) are conjugate and send this quotient to reciprocal values. The Gaussian primes \(z_\pm\) have norm 5, are nonassociate, and their valuations on powers of the quotient are \(j,-j\). Thus all integral powers give distinct centers, which lie on the unit circle. One may write them as \((3+4i)^j/5^j\) for \(j\ge0\), or use the Gaussian denominator \(z_-^j\) of modulus \(5^{j/2}\). A nonzero cleared Gaussian integer has modulus at least one since its norm is a positive rational integer. Its real or imaginary part alone can vanish, even for a difference of distinct centers (for example, the difference of the conjugate centers of exponents \(1,-1\) is purely imaginary).

For a direct ordinary approximation bound use

\[
Y(z)=z+5/z-4,\qquad B(y)=y(1-2y),\qquad
J_n=\frac1{2i}\int_\Gamma B(Y(z))^n\,\frac{dz}{z},
\]

where \(\Gamma\) is the counterclockwise arc \(z=\sqrt5\,e^{i\theta}\), \(-x\le\theta\le x\). On that arc \(Y(z)=2\sqrt5\cos\theta-4\) runs between \(0\) and \(2\sqrt5-4<1/2\). In fact \(J_n=\int_0^x B(2\sqrt5\cos\theta-4)^n\,d\theta\). On the segment of \([0,x]\) where \(Y\) runs from \(1/4\) to \(1/8\), the parameter length is at least \(1/40\), since the derivative has absolute value \(<5\). That segment exists since \(2\sqrt5-4>1/4\). On it \(B(Y)\ge3/32\). The maximum on the entire arc is \(1/8\). Since \(x<1/2\), for \(n\ge1\) this gives

\[
\frac1{40}(3/32)^n\le J_n<\frac12\,8^{-n}.
\]

Write \(B(Y(z))^n=\sum_{k=-2n}^{2n}a_{n,k}z^k\). All coefficients are integers, and invariance under \(z\mapsto 5/z\) gives \(a_{n,-k}=5^k a_{n,k}\). Integrating \(z^k\,dz/z\) for each \(k\ne0\), and using \(5/z_+=z_-\), gives

\[
J_n=a_{n,0}x+2\sum_{k=1}^{2n}\frac{a_{n,k}\operatorname{Im}(z_+^k)}{k}.
\]

Here the zero exponent uses the branch along \(\Gamma\), giving \((\log z_+-\log z_-)/(2i)=x\). The nonzero powers at conjugate endpoints supply the signed imaginary parts and the factor 2. For instance \(n=1\) gives \(J_1=26-56x>0\). Dropping the negative Laurent powers gives \(13-56x<0\).

With \(L_n=\operatorname{lcm}(1,\ldots,2n)\), write \(U_n=L_nJ_n=A_nx+C_n\), \(A_n,C_n\in\mathbb Z\). The absolute coefficient sum for \(Y\) is 10 and that for \(B(Y)\) is at most \(10+2\cdot10^2=210\). [Rosser–Schoenfeld, Theorem 12, (3.35)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8) gives \(\log L_n=\psi(2n)<2.07766n\). In particular \(L_n<(799/100)^n\), since \(e^{2.07766}<799/100\) by a rational exponential series bound. It follows that

\[
0<\frac1{40}(3/32)^n\le U_n<\frac12(799/800)^n,
\qquad |A_n|\le1680^n.
\]

Take any integers \(p,q\) with \(q\ge1\), put \(\kappa=\log(17920)/\log(800/799)\), and choose \(n=\max(1,\lceil\log q/\log(800/799)\rceil)\). If \(A_np+C_nq\ne0\), the integer bound and \(U_n<1/(2q)\) give \(|A_n||x-p/q|>1/(2q)\). Since \(1/q\ge(799/800)^n>(3/32)^n\), this implies the desired bound below. If that integer is zero, \(|A_n||x-p/q|=U_n\ge (3/32)^n/40\). In either case \(A_n\ne0\), since otherwise \(U_n\) would be a positive integer \(<1/2\). As \((3/32)/1680=1/17920\), both cases give

\[
|x-p/q|\ge \frac1{40\cdot17920}\,q^{-\kappa}.
\]

This ordinary measure is deliberately coarse. It holds for written fractions, includes a global constant, and proves irrationality independently of the unrefereed angle exclusions.

## 5. Angle transfers, comparisons and the remaining obstruction

Write \(C_*=1/(40\cdot17920)\). A quiet stretch \([s,t]\) for \(x=\arctan(1/2)\) gives an approximation with written denominator \(q=cb^s\) and error \(<s_b/(cb^t)\). The ordinary bound yields \(t<\kappa(s+1)+\log_2(1/C_*)\). Thus a hit occurs by the ceiling of this bound at every \(s\ge1\), uniformly in \(b\). For starting values \(s\ge P=\lceil\sqrt N\rceil\), restarting at \(K=\max(1,\lfloor\log_b N/2\rfloor)\) after a selected hit grows the upper bound on successive indices by a factor at most \(2\kappa\) for all sufficiently large \(N\). The first selected hit is at most \(2\kappa P\), and \(K\le1+\log_2 N/2=o(P)\). Taking all selections for which the resulting geometric upper bound is \(<N\) gives \(\gg\log N\) hits, uniformly in \(b\). The packing of §3 proves the discrepancy row for every fixed \(b\).

Bai's [arXiv v1, pp. 1 and 11](https://arxiv.org/pdf/2608.19782v1) uses a different symmetric complex contour and obtains the much smaller bound beginning 8.585166. [Chudnovsky, Corollary 4.3](https://arxiv.org/html/2610.28079v1) deduces ordinary exponent 2 for nonzero rational arctangents from a Gaussian-log theorem. The earlier [Casper manuscript](https://github.com/Mattie/math/blob/main/preprints/The-irrationality-exponent-of-nonzero-rational-arctangents-is-2-October-7-2026/build/manuscript.md) supplies a separate formal result for the same class. These stronger outside measures are context for the short direct integral argument.

At revision `d87b787`, Darling's angle development has an explicit `arctan_half_partlySmooth` endpoint and `arctan_half_ridout` in [Final.lean](https://raw.githubusercontent.com/DollhouseMCP/arctan-partly-smooth/d87b787f47877a3b2f18daa0efea33cfec16cc32/ArctanPartlySmooth/Final.lean). Its public [fixed-base statement](https://raw.githubusercontent.com/DollhouseMCP/arctan-partly-smooth/d87b787f47877a3b2f18daa0efea33cfec16cc32/ArctanPartlySmooth/Statements.lean) quantifies over all written pairs above a cutoff for each fixed \(b,\delta,\nu\), where \(c\le q^\delta\) and \(\nu>1+\delta\). With \(c=b-1\) fixed, take any \(0<\epsilon<1\), choose \(\delta=\epsilon/2\), \(\nu=1+\epsilon\), and absorb the cofactor cutoff \(q\ge c^{2/\epsilon}\). This gives a hit from each sufficiently large start \(s\) by \((1+\epsilon)s+O_{b,\epsilon}(1)\). The [GF-524 packing](../../phase60/w1-a-allradix-logpi-sol.md#2-external-approximation-and-every-start-waits) gives the two superlogarithmic conclusions in the table. The angle endpoint alone supplies no quantitative exception budget as \(\epsilon\) varies.

A route to the quantitative angle bound is to combine the successive-ratio comparison with the complex moving-center estimates. The existing [angle determinant module](https://raw.githubusercontent.com/DollhouseMCP/arctan-partly-smooth/d87b787f47877a3b2f18daa0efea33cfec16cc32/ArctanPartlySmooth/Determinant.lean) supplies more than the Gaussian norm argument. It keeps the supported radix power in the integer row expansion, the real row cost \((1-U)r_H\), and a separate denominator cost for the centers. If a column has zero-coordinate degree \(\alpha_0\) and there are \(K_0\) centers, multiplying by \(z_-^{(K_0-1)\alpha_0}\) clears that column's center denominators. For \(\alpha_0\le H/w_0\), the normalized penalty is at most \((K_0-1)\log\sqrt5/w_0\). Passing from \(x\) to \(2ix\) also scales the real errors by 2. A proof must fit both costs into the same positive minor margin and check the two normal-space hypotheses for the complex centers in the successive-ratio interpolation statement. The smallest next test is that parameter comparison on the explicit centers \(z_+^j/z_-^j\), with the row, column and Taylor estimates stated for the same minor. The explicit integral above establishes an ordinary measure and does not supply that finite tuple exclusion.

The Machin constituents are separate numbers. For example \((2+i)(3+i)=5(1+i)\) gives \(x+\arctan(1/3)=\pi/4\), and \((3+i)(7+i)=10(2+i)\) splits \(x\) into two smaller angles. Their phases do not inherit π's orbit estimates via addition. The direct target \(x\) takes priority over \(\arctan(1/3)\) and \(\arctan(1/5)\) here because its particular contour gives both a positive lower bound and a decaying integer linear form. Ordinary measures for \(\pi^2\) or \(\zeta(3)\) in the [Phase 87 dossier](../../phase87/Transfer/Sources.md) likewise only bound a single waiting interval by a fixed multiple of its start. As a control, \(u=\sum_{j\ge1}2^{-2^j}\) has finite ordinary measure. Choose the first \(Q=2^{2^j}>4q\); then \(Q\le(4q)^2\), and the prefix has reduced denominator \(Q\). Its tail is at most \(2/Q^2\), so separation from \(p/q\) gives \(|u-p/q|>1/(2qQ)\). At all \(v=2^j\), however, \(\|2^v u\|\le2^{1-v}\le2^{-v/d}\) for every integer \(d\ge2\). This gives arbitrarily many separated exceptions for any fixed threshold and factor. A finite ordinary bound alone cannot imply the desired tuple estimate.

One parameter check for the next test is explicit. On the π schedule \(w_0=B^{-m}\), \(K_0=\lfloor C^m\rfloor\) from Darling §4.1, the Gaussian center penalty above is at most \((CB)^m\le e^{-mt^2}\le t^{100}<t^2/3\), since \(t=1/W\), \(CB\le1-t^2\) and \(mt^2\ge100\log(1/t)\). The factor 2 in the scaled error can be absorbed with exponent loss \(1/(2h)\) when \(q\ge 2^{2h}\). These checks leave the comparison of the actual analytic and arithmetic margins on one minor, and the verification of the complex normal-space hypotheses at the ratio cutoff. The corresponding finite tuple exclusion for this angle remains **Open** here.

## 6. Exact finite replay

Run in a fresh Hail directory with [angles.py](angles.py) and [angles_expected.txt](angles_expected.txt).

~~~sh
python3 -I -B angles.py > ordinary.out
python3 -I -B -O angles.py > optimized.out
cmp angles_expected.txt ordinary.out
cmp angles_expected.txt optimized.out
sha256sum angles.py angles_expected.txt ordinary.out optimized.out
~~~

On Hail (Python 3.14.4) both commands exited successfully and both outputs matched the fixture byte for byte. SHA-256 of the script is `7b8d3ef0317cd9bfec0620431908df39e317f62ee94ac7a3b1272476d35feb94`. The fixture and both outputs have SHA-256 `95e7f6d927d4a521df63465641c0b279d493bd36582bc21842c6bdbe69d88f60`.

The controls use rational arithmetic for sample rounded weights and strict recurrence boundaries, clipped quiet tails, alternating cells, wrapped arcs, and eight integral forms. The direct alternating Taylor enclosure of \(\arctan(1/2)\) is independent of the contour evaluation. The script also checks the wrong cofactor below cutoff, the wrong choice \(h=d\), the failure of adjacent-pair exclusion for a larger arc, and the wrong sign caused by dropping half the Laurent sum. These checks neither test asymptotic digit statistics nor verify an external Lean development. The local arithmetic research catalogue reported no data root for this checkout.
