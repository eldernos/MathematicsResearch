# Moving Pell cuts and the prefixes of the prescribed CRT seed

**Paper proof.** For each of $d=2,5$, there are infinitely many even Pell indices $s=2k$ and explicit moving ternary cuts $m=m(s)$ at which the first $\tfrac12\log_3 k-O(1)$ trits of the rational phase and of $\{3^m\sqrt d\}$ agree with those of $\{-T\sqrt d\}$. Here $T=2p_k-3^m$ is a positive odd integer of size $O(3^m/k)$. In field 5, either this shorter multiplier already identifies an aligned wide-band hit, or it restricts the genuine seed to at most $79^{j-f}$ of the $79^j$ possible avoiding cylinders, with an explicit $f\to\infty$. A second bound excludes long periodic prefixes, including the all-zero and all-two branches.

**Finite certificate.** At the moving cut $m=710$, $d=2$, $s=1770$, the next three trits are **201** in $\sqrt2$ and **102** in $\sqrt8$. In field 5, $s=726$ escapes the aligned cover eight places after its moving cut. The larger example $s=746554,\ m=490506$ certifies a shared four-trit prefix on the shorter multiplier and the true seed. [Exact verifier](../../scripts/phase59_w1_a2_pell_astra.py)

**Open.** Infinitely many target visits by these numerators remain open. The repository's OB-02 asks for recurrence of every ternary digit of $\sqrt2$. A wide visit for $\sqrt5$ forces a middle digit there. The field-2 handoff below forces all three trits in both $\sqrt2$ and $\sqrt8$. [Occurrence benchmark](../../docs/benchmarks/occurrence-benchmarks.toml#L35) · [Phase 58 forcing and controls](../phase58/w1-a2-pell-convergents-astra.md)

## The two CRT signs and a shorter multiplier

Put $x=\sqrt d$, $\alpha=\lfloor x\rfloor+x$, and $\alpha^n=p_n+Q_n x$. Write $P=p_k$, $q=Q_k$, $\sigma=(-1)^k$, $p=p_{2k}$ and $Q=Q_{2k}$. The norm and doubling identities give

$$
 P^2-dq^2=\sigma,\qquad Q=2Pq,\qquad p=2P^2-\sigma=2dq^2+\sigma .
$$

Thus $p\equiv-\sigma\bmod 2P$ and $p\equiv\sigma\bmod 2q$. Since $\gcd(P,q)=1$, the two classes determine $p\bmod Q$. An explicit lift is $\sigma+2q\,[-\sigma q^{-1}]_P$ for $P>1$, with brackets denoting least nonnegative residues. Displacements by $2P$ and $2q$ in the multiplier have opposite signed effects, respectively $\sigma/q$ and $-\sigma/P$ modulo one.

For $h=3^m$, let $z=\{hp/Q\}$ and $u=\{hx\}$. At every cut the actual numerator in the reduced phase is $[3^{m-g}p]_{Q/3^g}$, with denominator $Q/3^g$, where $g=\min(m,v)$ and $v=v_3(Q)$. Here $v=0$ if $4\nmid 2k$. Otherwise $v=v_3(2k)+2$ in field 5 and $v=v_3(2k)+1$ in field 2. In particular $3^v\le18k$. At $m\ge v$ the unit seed is $p\bmod R$, $R=Q/3^v$, at exponent $m-v$. All CRT lifts above precede this cancellation. [Phase 58 valuation proof, §1](../phase58/w1-a2-pell-convergents-astra.md#1-the-exact-rational-phase)

**Paper proof.** Take $T=2P-h$, initially assuming $0<T\le q$. The following are exact real lifts over the common value $-Tx$.

$$
\begin{aligned}
 hx-2dq &= -Tx+\frac{2x\sigma}{P+xq},\\
 hp/Q-2dq &= -Tx+\frac{\sigma}{q}-\frac{T}{Q\alpha^{2k}},\\
 hx-hp/Q &= -\frac{h}{Q\alpha^{2k}} .
\end{aligned}
\tag{1}
$$

The first equality uses $P-xq=\sigma/(P+xq)$. For the second, $2Pp/Q=p/q=2dq+\sigma/q$ and $p/Q-x=1/(Q\alpha^{2k})$. Each of the first two lifts differs from $-Tx$ by less than $2/q$, since $Q=2Pq$, $P\ge q$ and $T\le q$. Both shifts have the sign of $\sigma$. The rational lift is always above the actual one.

Write $\|y\|$ for distance to the nearest integer. For $n\ge1$ take the nearest integer $a$ to $nx$. The nonzero integer $|dn^2-a^2|$ is at least one. Since $2x+1/2<5$ in both fields,

$$
 \|nx\|\ge\frac{1}{2nx+1/2}>\frac{1}{5n}.
\tag{2}
$$

Two consequences give different tests on the same true branch.

1. For every integer $b\ge1$ with $20b^2T\le q$, both $\|bz\|$ and $\|bu\|$ exceed $1/(10bT)$. Apply (2) at $n=bT$ and subtract at most $2b/q$ using (1).
2. For every integer $D\ge1$ with $10D^2T\le q$, $z,u,w=\{-Tx\}$ lie strictly inside the **same** interval of the form $(i/D,(i+1)/D)$. At scale $D$ each displacement in (1) is smaller than $2D/q\le1/(5DT)<\|DTx\|$. Neither lift can cross an integer at this scale. Since integers themselves are grid boundaries, reduction modulo one preserves the common cell. Apply this separately to each endpoint denominator of a rational interval.

The cell number on this grid can therefore be computed as $\lfloor-DTx\rfloor-D\lfloor-Tx\rfloor$. It needs two integer square roots on the shorter multiplier. The minus sign matters for an asymmetric target.

## An infinite family in the accuracy window

**Paper proof.** At $s=2k$ choose the unique $m\ge0$ such that $h=3^m\le2P<3h$. Keep indices satisfying the two integer tests $kT\le3P$ and $20T\le q$. Since $h$ is odd, $T=2P-h\ge1$. Both tests hold infinitely often in each field. Indeed $\theta=\log_3\alpha$ is irrational, since a relation $\alpha^a=3^b$ with $a,b>0$ contradicts absolute norms. Infinitely many lower continued-fraction convergents $n/k$ satisfy $0<k\theta-n<1/k$, by alternation and the consecutive-convergent determinant. Put $h'=3^n$. Then $h'<\alpha^k=2P-\sigma\alpha^{-k}<2P+1$, so $h'<2P$ by parity. Moreover

$$
 k(2P-h')\le k\alpha^{-k}+(2P+1)\log 3<3P
$$

for all sufficiently large such $k$, using $1-e^{-t}\le t$. Consequently $h'>2P/3$ eventually and $h'=h$. Since $P/q\le\sqrt6<3$, we have $T\le9q/k$ on the selected family. Thus $20T\le q$ eventually and $m\to\infty$. The construction of $m,T$ and the tests themselves require only integer arithmetic.

At these cuts every $b^2\le k/180$ with $b$ a positive integer satisfies the first test in the previous section and

$$
 \min(\|bz\|,\|bu\|)>\frac{k}{90bq}.
\tag{3}
$$

The unit seed gives $h/Q<1/q$ at the same post-saturation cut and violates even the $b=1$ bound $1/(10T)$. The two genuine phases share at least $\lfloor\log_3\sqrt{q/(10T)}\rfloor$ initial trits with $w$, hence at least $\tfrac12\log_3 k-O(1)$. Applying (2) directly at multiplier $h$ misses the factor of order $k$ in (3).

## What this removes from the Phase 58 cover

**Paper proof.** Here $d=5$. For all sufficiently large family members $m\ge v$. Start the post-saturation block at exponent $i=m-v$, set $j=\lfloor\log_{81}R\rfloor$, and take its length $H=4j$. This is the admissible Phase 58 exponent $j=\min(\lfloor H/4\rfloor,\lfloor\log_{81}R\rfloor)$. Every cut $m,\ldots,m+H-1$ satisfies $3^{m+H-1}\le hR/3<Q^{3/2}$, since $h\le2P$ and $(2P)^2/Q=2P/q<9$. The last identity in (1) gives the signed error throughout, with the relevant power of three in its numerator.

The $j$ disjoint four-trit blocks have values from 0 to 80. Values 11 and 12 give a phase in $[11/81,13/81)\subset[1/8,1/6]$. The cover of all avoiders has $79^j$ prefix cylinders and the Phase 58 bound $2R(79/81)^j$ on their unit seeds. The following restrictions concern the single prescribed seed.

- Put $f=\min(j,\lfloor\log_{81}\sqrt{q/(10T)}\rfloor)$. Compute the first $f$ blocks of $w=\{-T\sqrt5\}$. A block of value 11 or 12 among them proves an early visit by the genuine seed at its aligned moving cut. Otherwise only the $79^{j-f}$ cylinders with this particular initial string can contain the seed. Apply the common-cell theorem at $D=81^f$. Here $f\ge\tfrac12\log_{81} k-O(1)$, since $q/T\ge k/9$ and $R\ge Q/(18k)$ grows exponentially. The surviving fraction of the cover is at most $O(k^{-\log(79)/(2\log(81))})$. This count gives no distribution law for the surviving string.
- An exclusion independent of computing $w$ applies to any rational $a/b$ with $20b^2T\le q$. Neither true phase can begin with an $L$-trit cylinder whose closure contains $a/b$ when $3^L\ge10b^2T$. Otherwise $\|bz\|$ or $\|bu\|$ is at most $b/3^L$, contradicting the strict bound. This includes the prefix of a repeating $t$-trit word, with $b$ the reduced denominator dividing $3^t-1$, and either representation at a ternary boundary. In particular, put $\ell=\lceil\log_{81}(10T)\rceil$. For $\ell\le j$, the $2\cdot79^{j-\ell}$ cover cylinders starting with $\ell$ all-zero blocks or $\ell$ all-two blocks are impossible for the true seed. Since $R/T\ge q/27$, this applies eventually. At $k=14281$ the exact values are $j=9382,\ \ell=4690$.

**External input.** Phase 58 used Corvaja–Zannier, Proposition 2, to obtain $\operatorname{ord}_{R}(3)/\log Q\to\infty$. This explains the full-period obstruction. Ridout's theorem also gives asymptotic restrictions on long periodic blocks of algebraic irrationals, as explained by Bilu. The bounds above provide explicit tests at a finite Pell index, identify a prefix of the signed CRT branch, and use only (1), (2) and elementary continued fractions. [Phase 58 order deduction, §2](../phase58/w1-a2-pell-convergents-astra.md#2-how-much-of-a-pell-modulus-can-have-a-short-period) · [Corvaja–Zannier, Proposition 2](https://arxiv.org/pdf/math/0311030v2#page=7) · [Bilu, introduction, pp. 3–4](https://www.numdam.org/item/AST_2008__317__1_0.pdf#page=4)

## Wave II Handoff

**Conditional.** For A1, use the even indices selected above, $m(s)=\lfloor\log_3(2p_{s/2})\rfloor$, $T=2p_{s/2}-3^{m(s)}$, and the **actual** seed $p_s\bmod R$ at exponent $m(s)-v$. Lift with the sign $-(-1)^{s/2}$ modulo $2p_{s/2}$ and $+(-1)^{s/2}$ modulo $2Q_{s/2}$. The unreduced signed error is $-3^{m(s)}/(Q_s\alpha^s)$. Its magnitude is strictly bounded by $E=3^{m(s)}/[Q_s(p_s+\lfloor x\rfloor Q_s)]$. At a later offset $r\ge0$ multiply each displacement and $E$ by $3^r$, then reduce on the circle.

- In field 2 take $J_2=(19/27,13/18)$. Throughout this interval the three trits of the root are **201** and those of its double are **102**, since $19<27u<39/2$ and $11<27\{2u\}<12$. A finite signed certificate is $19/27<z-E$ and $z<13/18$. A compact core trims $1/2187$ from each endpoint and allows $E\le1/2187$. On the infinite family, as soon as $10\cdot27^2T\le q$, membership of $u$ and $z$ in $J_2$ is **equivalent** to $\{T\sqrt2\}\in(5/18,8/27)$. This uses the two endpoint grids and reflection. Infinitely many such shorter-multiplier visits would settle OB-02 and the paired occurrence problem for $\sqrt8$.
- In field 5 take $J_5=[1/8,1/6]$. A finite signed error of magnitude at most $1/128$ at a rational hit gives **01** and the wide residue band. As soon as $10\cdot8^2T\le q$, the anchor hits $J_5$ exactly when $\{T\sqrt5\}\in[5/6,7/8]$, with the same test for the actual tail. For aligned offsets $r=4t$, $0\le t<f$, the first $f$ blocks already decide whether the true numerator reaches the smaller cylinder pair at that offset. More generally a denominator-$D$ endpoint at offset $r$ pulls back using the grid $3^rD$ whenever $10(3^rD)^2T\le q$. The field-5 wide conclusion concerns digit 1. The prior narrow square-residue certificates give the stronger paired alphabet conclusion at their own cuts. [Phase 58 transfers, §3](../phase58/w1-a2-pell-convergents-astra.md#3-inverse-branches-margins-and-cutoffs)

**Open.** The remaining assertion on this route is an interval visit by the specific odd differences $T=2p_k-3^{m(2k)}$ on unbounded selected indices, or a visit in a surviving part of the longer block. The cut increases across convergents. The grid transfer supplies no cancellation for averages over the resulting $T$'s. A fixed-cut average over more convergents would recover the original single phase.

## Exact checks and controls

**Finite certificate.** The verifier exhausts $1\le k\le16000$ in each field for the two displayed integer filters. Nine indices qualify in each field. It tests every $1\le b\le\lfloor\sqrt{q/(20T)}\rfloor$ and every $1\le D\le\lfloor\sqrt{q/(10T)}\rfloor$ at those anchors against direct integer square roots. The only field-2 anchor passing the signed joint test is $k=885$. Its seed with the two signs reversed misses $J_2$. No field-5 anchor in this sample hits $J_5$. The member $k=363$ reaches one of the two aligned four-trit cylinders at cut $477+8$.

Two larger selected rows check all three four-trit prefixes directly. In field 5, $k=373277,\ m=490506$ belongs to the family, allows grids through 88, and gives the common block **0220**. In field 2, $k=439665,\ m=352726$ allows grids through 91 and gives **2001**, but fails $kT\le3P$. This checks the local transfer independently of the infinite-family filter. At both rows the unit gives **0000**.

The adverse convergent $2889/1292$ has period 144 in field 5. Its only full-period $J_5$ visits are at 16, 113, 115 and 122. Even the enlarged horizon $3^m\le Q^2$ ends at cut 13. Its anchor $m=3$ fails the shortening tests. Substituting seed 1 throughout the family preserves the unit property while failing the prescribed CRT classes and the separation bound at $b=1$. At $d=5,\ k=14281$ it also gives a different prefix on the certified 27-grid.

The genuine narrow controls at cuts 32415, 52432 and 66087 recover **110002**, **220011** and **200010**, the golden-ratio alphabet, and the signed prefix locks. They satisfy their narrow tests outside this anchor family. The wide controls include $(s,m)=(128,41),(16500,32414),(16500,32416),(128,128),(1286,1286)$ in field 5, plus the separate field-2 narrow controls at $s=m=128,1286$. The verifier rounds the signed bracket outwards on the Phase 58 $2^{28}$-grid and reconstructs all 4,346 wide certificates in 11,045 pairs, including 282 brackets contained in $J_5$. All 2,200 even-index wide certificates pass reconstruction of the opposite CRT signs. The historical Hail packet numbers indices from zero. This note uses $s=1$ for the first convergent. [Hail controls and grid](../phase58/w1-hail-engine-sol.md#pell-window-ternary-criterion) · [Phase 58 adjacent wide cuts](../phase58/w2-ex-ternary-ac-sol.md)

The verifier uses integers and exact rational arithmetic. Its embedded AST audit rejects true division, assertions, floating-point and complex types, and inexact numeric literals. The following commands reproduce the ASCII output with LF line endings.

~~~sh
python -I -B scripts/phase59_w1_a2_pell_astra.py
python -I -B -O scripts/phase59_w1_a2_pell_astra.py
~~~

Both modes on Windows x86-64 (CPython 3.13.13) and Hail Linux x86-64 (CPython 3.14.4) exited 0 with empty stderr and byte-identical 1,016-byte stdout. Hail received the same source bytes over SSH and ran them from an anonymous file descriptor.

- Script SHA-256 `adca0f7860039926ea46fe408e3f4480db4a76c4ce20ca74cbb275fb0fea8db3`
- Stdout SHA-256 `d00cb94a4bb44c094bd9331d1be111223304933b5b31a4803421de6d14a13032`

Self-review against math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` and receipt checkout `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`. The universal statements above are paper proofs. The ranges and specific visits are finite certificates. Cross-model review is not independent human peer review.
