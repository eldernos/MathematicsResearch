# Signed increments for log 2 and π

**Paper proof.** This version supersedes the claims in the preliminary [LP note](LP.md) about a single cut, equidistribution, and the unverified irrationality exponent. The relevant benchmarks are BC-09 and OB-12 for log 2, BC-08 and OB-07 for π.

Let $R_i=\lfloor b^ix+1/2\rfloor$, $\Delta_i=R_{i+1}-bR_i$, and let $a_h(N)$ be the fraction of the first $N$ increments different from $h$, for integral $|h|<(b-1)/2$. Write $m(N)=\min_h a_h(N)$.

## What the criterion needs

For even $b$ and $N\ge2$ the [Phase 65 bound](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/w1-lp-ln2-pi-neon.md#L98-L109) gives $1-D_N\ge\min(1/(2b^2),m(N))$. To see the key endpoint step, an arc of length $l$ missing $M$ of the $N$ orbit points costs $M+Nl$. Taking the infimum and allowing arbitrarily small endpoint enlargements gives $N(1-D_N)$ by also considering complements. If this cost is less than $N/(2b^2)$, there is an adjacent pair of hits, since otherwise $M\ge\lfloor N/2\rfloor$. Write each hit in a common real lift $a+[0,l]$ modulo one. The adjacent pair gives one integer in $[(b-1)a-l,(b-1)a+bl]$, unique by its length. Reduce it modulo $b-1$ to the mode $h$. Every hit is within $bl/(b-1)$ modulo one of $h/(b-1)$. Multiplication by $b$ leaves its error below $1/(2(b-1))$, the rounding clearance. Thus even the last hit forces its next increment to equal $h$. This gives $Nm(N)\le M$ and proves the bound.

If $m(N)<1/2$ at every sufficiently late cut, there is an eventual unique strict majority among the modes. It cannot change on adding one observation, since two different strict majorities at successive cuts would require more than $N+1$ observations. If instead $m(N)\ge1/2$ infinitely often, the stronger large-arc inequality (1.2′) in the same source gives $D^-\le b/(b+1)$ for $b\ge4$. **One isolated cut does not suffice.** In the remaining case $D^-=1$ precisely when one fixed mode has density one. Indeed if the increments are $h$ for $k$ consecutive steps, the starting centered phase differs from $h/(b-1)$ by at most $b^{-k}$, by backward iteration. At most $kNa_h(N)+k$ starts fail this test. Let $N$ and then $k$ tend to infinity. The same argument on subsequences shows $D^+<1$ precisely when $\min_h\liminf a_h>0$. This concerns one orbit. An arbitrary stationary law with the same histogram is insufficient.

## Exact shared residuals

At scale $4^i$, take the two rational heads
$$
A=4^i\sum_{k=1}^{2i}1/(k2^k),\qquad
B=2\cdot4^i\sum_{k=0}^{m-1}1/((2k+1)3^{2k+1}).
$$
The exact residual $z=4^i\log2-A$ lies strictly between $1/(2i+2)$ and $1/(2i+1)$ by Jensen's inequality for weights $2^{-j}$, $j\ge1$, of mean 2, and the largest summand denominator bound. Also $0<z+A-B<(9/4)4^i/((2m+1)3^{2m+1})$ by geometric summation. Use the intersection of these rational constraints, with a single variable $z$.

At scale $16^i$, let $A$ be the BBP head through $k=i$ with coefficients $(4,-2,-1,-1)$ at offsets $(1,4,5,6)$ in denominators $8k+j$, scaled by $16^i$. Put $B=16^i(16S_m(1/5)-4S_l(1/239))$, where $S_m(t)=\sum_{j=0}^{m-1}(-1)^j t^{2j+1}/(2j+1)$. For $z=16^i\pi-A$, use $|z|<8/(15(8i+9))$ and
$$
|z+A-B|<16^i\left(\frac{16}{(2m+1)5^{2m+1}}+\frac{4}{(2l+1)239^{2l+1}}\right).
$$
These follow from the absolute BBP tail and alternating series estimates. For either pair the increment is $\lfloor b(A+z)+1/2\rfloor-b\lfloor A+z+1/2\rfloor$. Both rounding boundaries must be controlled. Finer rational enclosures resolve finite cuts by irrationality. No estimate here gives a positive density of exclusions for each fixed mode. Equidistribution would be sufficient and is stronger than required. The earlier base-four and binary work (Phase 63 B2 and GF-27) precedes the general criterion.

## An elementary limitation of finite anchors plus an exponent bound

Let $y=\sum_{k\ge1}b^{-3^k}$. The partial sums $p_n/q_n$ have reduced denominator $q_n=b^{3^n}$ and errors between $q_n^{-3}$ and $2q_n^{-3}$. Given a large denominator $q$, take the least $n$ with $q_n^2\ge4q$. Then $q_n<(4q)^{3/2}$. A distinct rational $p/q$ is at least $1/(q q_n)$ from the truncation, hence at least $1/(2q q_n)$ from $y$. Equality with the truncation gives error at least $q^{-3}$ since $q\ge q_n$. This proves irrationality exponent exactly 3, including the lower direction from the truncations. A rational affine transformation with nonzero slope preserves that exponent by clearing fixed denominators in both directions.

Take any finite collection of strict real constraints or stable digit and rounding cuts on the target. A sufficiently small radix cylinder around it preserves them. Append the digits of $y$ after its prefix. The resulting real has exponent 3 and $D_N\to1$ by the sparse-window argument in [Controls.md](Controls.md). Thus a finite prefix plus an ordinary exponent upper bound larger than 3 cannot prove the desired gap. This example need not satisfy the full infinite Taylor, BBP or Machin identities, nor strong restrictions on smooth denominators. It only refutes the indicated relaxation.
