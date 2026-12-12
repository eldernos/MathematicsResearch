# Global signed carries and the surviving arithmetic tests

Phase 62 Wave II, W2-Ex-QuadPiE. The inputs are [Wave I quadratics](w1-d2-quad-gate-astra.md), [Wave I π and e](w1-d1-pi-euler-sol.md), and the [Wave I Hail measurements](w1-hail-engine-sol.md#reflected-quadratics-and-balanced-ba-285-controls).

**Paper proof.** A signed carry that exits the genuine quadratic range cannot return to zero. The planted \(N^{3/4}\) examples exit by column 10 for \(2-\sqrt2\) and by column 8 for \(2-\varphi\). A separate improvement to the energy argument raises the sufficient budget for long passing weights from \(1/30\) to \(11/200\).

**Open.** The genuine roots still need an upper estimate for their long passing weights on cofinal energy cuts. Both \(G(N)=o(N^{3/5})\) and the Ridout-free opposite-orientation overshoot remain open. For π the literal even-row parity and guarded recurrence counts remain open. For e the positive lower share of rejected edges from its actual numerator windows remains open.

## 1. Global consistency from a fixed prefix

**Paper proof.** Use \((H,C)=(4,2)\) and \((3,1)\) for the two reflected roots, respectively, and let \(F(x)=x^2-Hx+C\). Let \(d_j\) be binary digits, \(r_s\) their ordered pair columns, \(S(m)=\sum_{j\le m}d_j\), and \(T_0=-C,\ T_m=2T_{m-1}-r_m+Hd_m\). Put \(B=2^m\), \(A=\sum_{j\le m}d_j2^{m-j}\), \(L_m=\sum_{s\le m}2^{m-s}r_s\). For any binary support the exact prefix identity is
\[
 D_m=A^2-HAB+CB^2,\qquad
 BT_m=(A^2-BL_m)-D_m.
\]
Here \((A^2-BL_m)/B\) is the weighted tail of the square of the prefix, contributed by pairs with \(i,j\le m\) and \(i+j>m\). It is bounded above by \(S(m)\), strictly when \(S(m)>0\), by summing the tail with all potential partners present for each first member.

The integer bracket \(F(A/B)>0>F((A+1)/B)\) characterizes the genuine prefix. Indeed \(F\) decreases strictly on \([0,1]\) and has exactly one root there. For that prefix \(D_m>0\), so \(T_m<S(m)\). The full root equation gives \(T_m=\sum_{s>m}2^{m-s}r_s-H\{2^mz\}>-H\). Thus every genuine prefix lies in
\[
 -H<T_m<S(m).
\]
These inequalities also give a test with an absorbing failure. For any support \(r_{m+1}\le S(m)\), because the first member of a representation determines the second. If \(T_m\le-H\), then \(T_{m+1}\le2T_m+H\le-H\). If \(T_m\ge S(m)\) and \(T_m>0\), then \(T_{m+1}\ge T_m+Hd_{m+1}\ge S(m+1)\) and \(T_{m+1}>0\). Every continuation of such a prefix has no further signed zero, including at the exit.

| Support and recurrence | Occupied positions through exit | Exit \(m\) | \(T_m\) | \(S(m)\) |
| --- | --- | ---: | ---: | ---: |
| Modified, \(H=4\) | \(1,4,6,8,9\) | 10 | \(-4\) | 5 |
| Modified, \(H=3\) | \(2,3,7,8\) | 8 | 5 | 4 |
| BA-285, \(H=4\) | \(1,3\) | 3 | 2 | 2 |
| BA-285, \(H=3\) | \(1\) | 1 | 1 | 1 |

The first stages leave these prefixes fixed. For example, the baseline points at indices 5 and 6 are 9 and 14, and the planted changes above the short initial replacement start beyond them. A signed-zero gate at \(R-3\) therefore rejects all planted progression targets once \(R-3\) reaches the corresponding exit. The entire signed-zero weighted score of the modified supports is 1 for \(H=4\), from \(p=1,\ R=4\), and 0 for \(H=3\), once the cut is at least 1. The \(H=3\) early gap \(3\to7\) has \(T_4=1\). For the unmodified BA-285 prefixes the only possible early signed zero is at column 1 for \(H=4\), and the gap \(1\to3\) is too short. Both BA-285 signed-zero scores are thus zero at every cut. On the literal roots Wave I's equivalence identifies this sign test \(T_{R-3}=0\) with the numerical gate, including the true successor beyond a cut. [Wave I gate and planted support](w1-d2-quad-gate-astra.md#1-the-exact-payment-for-passing-gaps)

**Finite certificate.** Hail measured \(G(N)=1\) for both literal roots at all 57,345 even cuts from 16,384 through 131,072. All pass both energy screens. At the largest BA-285 fixture the combinatorial passing weight is 3,753 and the signed-zero weight is zero, as the prefix test predicts for the latter. The finite literal data control only the sampled cuts. [Hail quadratic packet](manifests/p62-quad-gate-results.json)

## 2. A larger sufficient budget on cofinal energy cuts

**Kernel-verified input.** The Phase 57 Abel envelope bounds the ordered-pair mass of a support under the square-root digit envelope. [Phase 57 statement](../../NormalityChecker/Phase57QuadraticFamily.lean#L521)

**Paper proof.** Retain Wave I's contrary envelope
\[
 S(n)\le c\sqrt n+K_0n^{1/10}+O(1),\qquad
 c=\sqrt{8/\pi},\qquad K_0=(40\sqrt3)^{-4/5}/(6c\,2^{3/5}).
\]
Use \(N=2X\), \(A(N)=\sum_{s\le N}(r_s-2)_+\), and
\(\mathcal E(X)=\sum_{s\le X}(r_s-2)^2\). Wave I proves cofinality at \(\mathcal E(X)\ge87X/50\) under the envelope. Along an unbounded sequence with \(G(N)=O(N^{3/5})\), its pointwise carry and Abel estimates give \(A(N)\le4cK_0N^{3/5}+4G(N)+O(\sqrt N)\) and \(S(t)=c\sqrt t+o(\sqrt X)\) uniformly up to \(N\). In particular for \(s\le X\),
\[
 r_s\le (47/50)\sqrt s+o(\sqrt X).
\]
The overlap of distinct pair fibers \(F_s=\{i:d_i=d_{s-i}=1\}\) through \(X\) is bounded by the largest positive-shift overlap \(D_X\) of the support through \(X\). Wave I gives \(D_X=O(X^{3/10})\) and proves that only boundedly many fibers have size at least \(\delta\sqrt X\) for any fixed \(\delta>0\). In units of \(\sqrt X\) their union has mass at most \(8/5+o(1)\), and their sum of sizes has the same bound since intersections cost \(o(\sqrt X)\). [Wave I overlap and incidence proof](w1-d2-quad-gate-astra.md#positive-excess-and-large-pair-columns)

Here is the extra capacity bound for two large fibers. Suppose \(r_s\ge a\sqrt X\) and \(r_t\ge b\sqrt X\) with \(s\ne t\), and choose \(q,\sigma\) with \(a>(47/50)\sqrt{\sigma}\) and \(b>(47/50)\sqrt{2q}\). Then \(s>\sigma X,\ t>2qX\) for large \(X\). The points \(i\le qX\) of \(F_s\) reflect injectively into \([s-qX,s]\), so they number at most
\[
 (8/5)(\sqrt{\sigma}-\sqrt{\sigma-q})\sqrt X+o(\sqrt X).
\]
This uses the decreasing function \(v\mapsto\sqrt v-\sqrt{v-q}\) and the uniform estimate for \(S\). At least \(r_t/2-O(1)\) points of \(F_t\) lie above \(qX\), using the larger member of each pair. Subtracting the \(o(\sqrt X)\) intersection gives a contradiction if
\[
 a+b/2-(8/5)(\sqrt\sigma-\sqrt{\sigma-q})>(8/5)(1-\sqrt q).
\]
The right side bounds all occupied points above \(qX\) through \(X\). The following rows satisfy both location inequalities and the capacity inequality. The last column gives a positive lower bound on the capacity slack using rational square-root bounds.

| \(a\) | \(b\) | \(q\) | \(\sigma\) | Capacity slack |
| ---: | ---: | ---: | ---: | ---: |
| \(3/4\) | \(7/10\) | \(1/4\) | \(63/100\) | \(1/250\) |
| \(4/5\) | \(3/5\) | \(1/5\) | \(18/25\) | \(7/2250\) |
| \(9/10\) | \(1/2\) | \(7/50\) | \(9/10\) | \(7/500\) |

Write \(x\) for the largest normalized size in a limiting list of macroscopic fibers. Their total mass is at most \(8/5\), and \(x\le47/50\). For \(x\le3/4\), filling the largest entries first bounds the sum of squares by \(2(3/4)^2+(1/10)^2=227/200\). In the ranges \([3/4,4/5]\), \([4/5,9/10]\), and \([9/10,47/50]\), respectively, the other entries have upper bounds \(b=7/10,3/5,1/2\) in the interiors, by the capacity test. Filling them gives \(x^2+b^2+(8/5-x-b)^2\). Taking the larger endpoint of each convex expression gives \(57/50,59/50,1449/1250\), respectively. At a breakpoint one can use either the bound from the side approached by the finite sizes or the weaker of the adjacent bounds. Thus the macroscopic contribution is at most \(59X/50+o(X)\).

The intermediate and small fibers use Wave I's incidence estimate without a change. For \(\eta>0\), put \(b_X=(1+\eta)\sqrt{(8/5)\max(D_X,1)\sqrt X}\). The fibers from \(b_X\) to \(\delta\sqrt X\) contribute \(O_\eta(\delta X)\). Below \(b_X\) the squared defects cost at most \(b_X A(N)+2\Lambda(N)\), with \(\Lambda(N)=\sum_{s\le N}|r_s-2|=O(N^{3/5})\). Let \(a_*=\limsup A(N)/N^{3/5}\) along the sequence. Using \(D_X(D_X-1)\le2A(N)+S(X)\) and sending \(\delta\) and then \(\eta\) to zero yields
\[
 \limsup\frac{\mathcal E(X)}X
 \le \frac{59}{50}+2\sqrt{8/5}\,a_*^{5/4}.
\]
This applies on each sequence with bounded normalized gate weight.

Under the contrary envelope, the resulting lower bound for the liminf of \(G_{\rm long}(N)/N^{3/5}\) along the qualifying cuts is
\[
 \frac14\left(\frac{87/50-59/50}{2\sqrt{8/5}}\right)^{4/5}-cK_0-\frac c{100},
\]
where \(G_{\rm long}\) sums the passing weights \(B_R(N)>N^{1/10}/100\). If the liminf is finite, take a sequence attaining it and use the bound on the short weights to apply the energy inequality there. If it is infinite the bound holds directly.

**Conditional.** All shorter weights cost at most \((2/125+o(1))N^{3/5}\) through \(N\), since at most \(S(N)\) gaps are charged and \(c<8/5\). Fifth powers give \(4cK_0<1/67\). The positive rational slack
\[
 (87/50-59/50)^4-16(8/5)^2(1/67+4(11/200+2/125))^5
 =\frac{599611688672412176}{1030063710784912109375}
\]
shows that \(G_{\rm long}(N)\le(11/200+o(1))N^{3/5}\) on unbounded qualifying cuts contradicts the envelope. In particular under the envelope \(G_{\rm long}(N)>(11/200)N^{3/5}\) at every sufficiently large qualifying cut. An upper bound at the larger budget would already give more than \(c\sqrt n+K_0 n^{1/10}\) zeros in the ordinary expansion of \(\sqrt2\) or \(\varphi\) at unbounded \(n\), using its own qualifying cuts. The global prefix test eliminates the planted contribution, while the upper estimate for literal roots at even the larger budget remains **Open**.

## 3. π · The congruence ambiguity survives a window of recursion

**External input.** Use the BBP and Machin identities and the signed BBP tail bound \(0<\tau_n<1/[64(n+1)^2]\) from Wave I. Let \(E_n\) be the odd lcm of the reduced coefficients \(c_i\) for \(i\le n\), as in the Wave I verifier. The two BBP terms with even reduced denominators combine to a term of odd denominator. [Wave I definitions and parity test](w1-d1-pi-euler-sol.md#π--disjoint-numerator-classes)

**Paper proof.** Write \(A_j=E_jH_j\) and \(P=3^{v_3(E_n)}\). If \(3^{2r}\le8n+1\) with \(r\ge1\), then \(c_{(3^{2r}-1)/8}\) has reduced denominator divisible by \(3^{2r}\). The first BBP slot has that exact valuation and the other slots have valuation at most one. Taking the largest \(r\) gives \(P>(8n+1)/9\).

At any even seed \(n\), change \(H_n\) by \(\Delta=16m/P\) for an integer \(m\), and use the BBP recurrence with the literal coefficients thereafter. The new heads are \(H_{n+j}+16^j\Delta\) and the same tails give the phases \(16^j(16^n\pi+\Delta)\). At each such row the change of numerator is \(16^{j+1}m E_{n+j}/P\), preserving the raw class modulo 16 and modulo the entire prime-to-3 part of \(E_{n+j}\). This includes every Wave I protected prime at sufficiently large \(n\).

Suppose \(16^{2k}<P\). Prescribe arbitrary digits \(d_0,\ldots,d_{k-1}\) at the \(k\) even rows \(n,n+2,\ldots,n+2k-2\). Choose the base-16 cylinder with integer-position digit \(d_0\) and successive fractional digits \(4,d_1,4,\ldots,d_{k-1},4\), for the phase at \(n\) modulo 16. Its length is \(16^{1-2k}\), greater than the translate mesh \(16/P\), so it contains a translated phase in its interior. At each selected row the phase is in the cell \(d_j+[1/4,5/16]\) modulo 16. Subtracting the positive BBP tail puts its head inside the guarded cell \(d_j+[1/8,3/8]\). Its rounded numerator parity is exactly \(d_j\bmod2\). Every pattern is thus compatible with the simultaneous raw data, the exact head recursion and the common signed BBP tails on a window with \(k\) of order \(\log n\). These are translated phases at the chosen seed. The literal unadjusted Machin clearance fixes the phase and distinguishes the translates.

**Conditional.** The first surviving discrepancy input is a positive upper share of both literal rounded parities on the same even rows, or just the odd share for the binary conclusion. In particular \(8\min(O(N),V(N))\ge N\) on unbounded cuts still suffices for both radices. Infinitely many literal guarded digit-1 hits still suffice for recurrence of ordinary hexadecimal 1 and aligned base-four 1. A fresh Hail count of the same parity or raw congruence statistic is unwarranted for this exchange. The new obstruction is uniform and the missing count requires information selecting the literal origin. [Wave I clearance and conclusions](w1-d1-pi-euler-sol.md#what-the-raw-residues-determine)

## 4. e · Exact limit of the first-hit geometry in base two

**External input.** Use the Euler continued fraction and the factorial enclosure from Wave I. Keep the actual departure \(u\), first hit \(t\), restart \(v=t+K\), and fix \(b=2,\delta=1/8\). Put \(L=t-u,\ W=2^K\), and \(\gamma_u=(2/3)2^{-7u/8}\). [Wave I edge windows (E1)–(E4)](w1-d1-pi-euler-sol.md#e--the-integer-window-after-a-first-hit)

**Paper proof.** At \(u\ge2\), a departure hitting immediately is ordinary because \(\gamma_u<1/3\). For \(t>u\), the first-hit band and the departure exception alone give
\[
 W/3\le Y<\min\{2W/3,(W/3)2^{L+1-7u/8}\}.
\]
This band is empty when \(L+1\le7u/8\), forcing an ordinary departure. Otherwise \(L+1-7u/8\ge1/8\). For \(K\ge5\), \(c=\lceil W/3\rceil\) is strictly below \(2W/3\) and is within \(2/3\) of \(W/3\). Since \(2^{1/8}>17/16\), the second upper endpoint exceeds \(W/3+W/48\ge W/3+2/3\). Hence \(Y=c\) is admissible in the band and meets the strict successor exception for every positive \(\gamma_v\). Once the lag passes the necessary departure test, this geometry alone can reject no edge at \(K\ge5\).

The uniform cutoff is sharp. At \(K=4\), take \(u\equiv1\pmod8,\ u\ge9,\ L=\lfloor 7u/8\rfloor\). The band starts at \(16/3\) and ends below \(160/27\) by \(2^{1/8}<10/9\), with a positive length. Its distance from the closest possible integers 5 and 6 is at least \(2/27\), exceeding \(\gamma_v\). The geometry excludes a double exception in this case. This is a statement about feasible bands and imposes no incidence claim on the literal chain.

**Conditional.** A lower share \(\rho>0\) of disjoint rejections from the clipped factorial and continued-fraction windows on complete horizons gives a lower discrepancy coefficient \([\log 2\,(\rho\log(2-1/8)+(1-\rho)\log 2)]^{-1}\). The Wave I finite full chain used \(K=1\). A fresh Hail scan of first-hit geometry is unwarranted here. A literal numerator inequality yielding an eventual matched share remains necessary for this application. [Wave I matching implication and finite chain](w1-d1-pi-euler-sol.md#finite-verification)

## Verification

**Finite certificate.** The [standalone verifier](../../scripts/phase62_w2_ex_quad_pie_sol.py) checks the energy slack and rational capacity estimates, both literal prefixes through 512, and the four exits with all 256 eight-bit continuations of each prefix. It tests all 16 guarded assignments on the translated literal BBP head at \(n=128\). It tests all 256 assignments to two even rows in a synthetic old-numerator fixture at \(n=66{,}430\) using literal forward BBP coefficients. The e check covers 512 first-lag cases across \(u=2,\ldots,65,\ K=5,\ldots,12\), and the \(K=4\) witness. The script audits its own AST, with 11 rejection fixtures and explicit checks active under optimization. These runs measure the declared finite cases. Uniform statements above follow from the paper proofs.

On Windows, Python 3.13.13 at repository head `6663f54f8de77da456fd3286c0196fef18a9fc7b` ran the following two commands. Both exited 0 with empty stderr and byte-identical stdout. Both deliverables have pure LF line endings.

```sh
python -I -B scripts/phase62_w2_ex_quad_pie_sol.py
python -I -B -O scripts/phase62_w2_ex_quad_pie_sol.py
```

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier | 11,665 | <code>629a7e777ababbceae3b88bc6c243e9fda2be1c2686f6d9e5c2d2a5d8bbc3c18</code> |
| Stdout | 643 | <code>6ed6b2fcf7c56ff6dbb38e6dd94c64664cf5103eed5753787cd64efc0f27fce8</code> |
| Stderr | 0 | <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code> |

The note's SHA-256 with the following digest field replaced by 64 ASCII zeros is <code>b582bd2dd442ba7751fca65318b36d80e86446cd7a9cdd03682a98fa72a587e7</code>.

Cross-model review is not independent human peer review.
