# Isolating a signed divisor term in the binary expansion of E₊(8)

Write $X=E_+(8)=\sum_{r\ge1}(8^r+1)^{-1}=\sum_{r\ge1}c(r)2^{-3r}$. For odd $m$, the coefficient is $c(2^a m)=(1-a)\tau(m)$, where $\tau$ counts positive divisors. A binary shift $t$ reads its first two digits in the fractional part of $2^tX$.

**Paper proof.** In each of the two midpoint families of GF-115, a set of shifts of lower density greater than $1/15000$ has absolute raw tail less than $1/16$ beyond the next sixteen columns. This counts distinct shifts in the actual signed series. An explicit sixteen-column frequency test below would certify positive lower frequency of the completed transitions.

**Paper proof with published analytic inputs.** Every fixed binary word has positive lower frequency in $E_+(8)$. The signed deduction uses the same marked prime-incidence numerators as Mira Cult's ordinary Erdős–Borwein argument, and counts the restricted denominator separately. The needed weighted estimates are reconstructed in this repository using published short-interval prime progression and sieve results. The original public ordinary proof is unrefereed. Independent AI review of the reconstruction and signed deduction is complete. Independent human peer review remains outstanding. [Published-input reconstruction](mira-audit.md) · [Independent review](reviews/mira-signed.md)

## An unconditional sixteen-column bound

For odd squarefree $m$, let $t=3\cdot2^am-\omega(m)-3$. At $a=4$ the selected term is $5/8$ modulo one. At $a=6$ it is $3/8$. If $R$ is the centered residue in $[-1/2,1/2)$ of all other terms, the completed two digits are mixed exactly when

~~~math
R\in[-3/8,1/8)\quad(a=4),\qquad
R\in[-1/8,3/8)\quad(a=6).
~~~

The endpoints follow from the half-open mixed cell $[1/4,3/4)$. The narrower condition $|R|<1/8$ preserves the prescribed word in either family. [GF-115 midpoint counts](../phase32/lambert-power-radices.md#exact-midpoint-terms-in-the-signed-series)

Expand each actual $c(r)$ in its canonical nonadjacent signed binary form. Let $A_j$ count raw nonzero digits arriving in column $j$, with multiplicity, and let $S_j$ sum their signs. Put

~~~math
L_{t,W}=\sum_{i=1}^W 2^{-i}S_{t+i},\qquad
T_{t,W}=\sum_{i>W}2^{-i} A_{t+i}.
~~~

The fractional part of $2^tX$ differs from $L_{t,W}$ modulo one by a real remainder of absolute value at most $T_{t,W}$. The top NAF bit of a nonzero $c(r)$ is at most $\lfloor\log_2(2|c(r)|)\rfloor$, and $|c(r)|\le\tau(r)\le r$. Hence only $O(\log N)$ extra sources past $N/3$ can contribute to the first $N$ columns, with $O(\log N)$ bits each. Every source through $N/3$ contributes all its bits there. The known mean signed weight $W_+\le0.908184$ gives $N^{-1}\sum_{j\le N}A_j\to W_+/3$. For each fixed $i$ the shifted mean has the same limit, and its bound $O(1+i)$ follows from the linear bound for cumulative arrivals. Summation against the geometric weights gives the exact tail mean

~~~math
\lim_{N\to\infty}\frac1N\sum_{t=1}^N T_{t,W}
=\frac{W_+}{3\,2^W}.
~~~

Markov therefore bounds the upper density of $T_{t,16}\ge1/16$ by $16(0.908184)/(3\cdot65536)$. Each GF-115 family has distinct-shift lower density greater than $1/7000$. Subtracting the full exceptional upper density leaves more than $1/15000$ for each family. A sufficient unconditional arithmetic target is now a lower density of **distinct** candidate shifts with $\{L_{t,16}\}\in[5/16,11/16)$ exceeding $16(0.908184)/(3\cdot65536)$. Subtracting the same exceptional bound then gives completed mixed words. The two transition counts differ by at most one in a prefix, so each has positive lower frequency. More generally inner margins $\epsilon$ and width $W$ have exceptional budget $W_+/(3\epsilon 2^W)$. The tail-small set by itself gives no lower bound on the intersection with the local mixed cell. [Coefficient weight and its exact arithmetic certificate](../phase25/naf-geometric-transfer.md)

## Embedding the signed series in the ordinary arithmetic row

Fix a word of length $\ell\ge1$ and integer value $0\le u<2^\ell$. Choose $a$ as the least nonnegative residue of $-2u$ modulo $2^{\ell+1}$. Since $0\le a/2<2^\ell$, apply the external fixed-word incidence construction to the ordinary word of the **same length** $\ell$ and value $a/2$. Its ordinary cofactor is $b=2^a m'$, with $m'$ odd squarefree, $b\le N^\theta$. For a prime $p>b$ in its prescribed interval it selects the physical start $n=bp-j_0$, $j_0=\omega(m')+\ell+1$. The ordinary shift is $n-1$. Retain the incidences with $3\mid m'$, writing $m'=3m$. Their positive share tends to $1/4$ since the local proportions for odd squarefree integers at 3 are in ratio $1:3$ for divisible and coprime. Squarefree harmonic summation followed by partial summation against $1/\log(N/b)$ gives the same ratio in the incidence mass. The source's removal of $j_0>C\log\log N$ costs $o(1)$ in that mass. [Fixed-word intervals, weights and second moment](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/fixed-word-incidences.md)

The special index in the signed series is $r_0=bp/3=2^a m p$. Shift one place later, so $d=1$ and $t=n-1+d=n$. Then

~~~math
3r_0-t=\omega(m)+\ell+2,\qquad
2^{t-3r_0}c(r_0)=\frac{1-a}{2^{\ell+1}}
\equiv \frac{2u+1}{2^{\ell+1}}\pmod 1.
~~~

In particular $\ell=2$, with $a=4$ or $a=6$, recovers the precise GF-115 shifts at odd squarefree $mp$. These are ordinary incidences shifted by one binary place. The case $a=2$ supplies the $7/8$ midpoint. For the complementary row indexed by $s=n+j$, $j\ge0$, include the signed term only when $3\mid s$, with $r=s/3$. Its angle at $t$ is $2^d c(r)/2^{j+1}$. Terms before $n$ are integers at this shift. Erase only the chosen index $j_0$.

Let $D(s)=\Omega(s)-\omega(s)$, the number of repeated prime factors. For $s=3r$, $c(r)\ne0$, the following bounds are independent of the particular incidence.

~~~math
|c(r)|\le\tau(s),\qquad
|v_2(c(r))-v_2(\tau(s))|\le D(s)+2,\qquad
\log_2\operatorname{odd}(\tau(s))\le 2D(s).
~~~

Here $v_2$ uses the absolute value, and $\operatorname{odd}(z)=z/2^{v_2(z)}$. Indeed only the factors at 2 and 3 differ. Write $e=v_2(r)$, $f=v_3(r)$. Replacing $e+1$ by $|1-e|$ costs at most $e$ in valuation. The case $e=1$ is the erased zero coefficient. Replacing $f+2$ by $f+1$ costs at most $f+1$. Their sum is at most $D(3r)+2$. A prime exponent $k\ge2$ has $\log_2(k+1)\le 2(k-1)$. Simple primes contribute no odd part. These estimates pay the losses incurred by changing ordinary coefficients to signed ones even at an ordinary angle that equals an integer.

## Applying the reconstructed marked estimates

The arithmetic input is the reconstructed fixed-order weighted bank comparison, its marked Bonferroni and outer estimates, and its ordinary true-valuation envelope. Fix $7/12<\alpha\le1$ and use the reconstructed estimates uniformly on $N^\alpha\le H\le N$. The progression range, the bounded incidence second moment, and the ambient divisor-pair estimate are uniform over these windows. The weighted bank estimates concern the ordinary prime intervals and the original stripped forms $s/g$, $g=\gcd(b,j-j_0)$. Their auxiliary weights consist of at most two distinct-prime or repeated-power tests in the central comparison and up to four in the outer envelope. No joint distribution of signed divisor residues is assumed. [Weighted comparison](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/weighted-local-comparison.md) · [Conditional isolation, sections 1–4](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/conditional-isolation.md) · [True-valuation and far-tail estimates](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/marked-tail.md)

Write $T=\log\log N$. In the central strip the source uses the truncated distinct-prime count $U_j$ of $s/g$, bank deficit $B_j=j+1-U_j$, $G=\Omega(g)$, supplementary upper-prime count $Q_j$ and clipped repeat count $R'_j$. Off its negligible high-power exceptional sets, it bounds $|v_2(\tau(s))-U_j|\ll 1+G+Q_j+R'_j$ and $D(s)\le G+R'_j+O(1)$. Put $Z_j=(1+G)^2+Q_j^2+(R'_j)^2$. For $3\mid s, c(s/3)\ne0, B_j\ne0$ the preceding inequalities give

~~~math
\left|e^{2\pi i 2^d c(s/3)/2^{j+1}}-1\right|
\ll_d 2^{-|B_j|/2}+Z_j/B_j^2.
~~~

Indeed $v_2(c(s/3))\ge U_j-O(\sqrt{Z_j})$ and $\log_2|c(s/3)|\le U_j+O(\sqrt{Z_j})$. When $|B_j|>2(d+C\sqrt{Z_j})$, a negative deficit gives an integer phase and a positive deficit gives an angle of magnitude at most $2^{-|B_j|/2}$. In the complementary range the second term pays the trivial chord bound 2. The zero coefficients and omitted sites have zero error. This is precisely the type of positive mark estimated on the **same** event $\mathcal A$ that avoids $|B_j|\le W$ at all central sites besides $j_0$. After fixing $W$, the source gets $\Pr_b(\mathcal A)\ge P_0/2$ for every cofactor $b$ and all sufficiently large $N$, with $P_0\ge e^{-4W}$. Its marked bound integrated over the full incidence measure is $O_d(P_0(1+\log^2(W+2))/W)+o_N(1)$. The original bounds on $Z_j$ cover the signed coefficients before removing the unwanted residue classes. The central extreme-bank range $|B_j|>e^{50W}$ has additional unconditional cost $O_d(e^{-30W}\log^2(W+2))+o_N(1)$ by the source's one-coordinate comparison.

For the outer sites, put $V=v_2(\tau(s))$, $v= j+1-V$ and $R=D(s/g)$, so $D(s)\le G+R$. For **either sign** of $v$, the signed chord is bounded by

~~~math
C_d 2^{-|v|/2}+2\,\mathbf 1_{1+G+R\ge c_d |v|}.
~~~

This follows from the same integral-or-small-angle argument with $V$ in place of $U_j$. The source's actual valuation envelope bounds the expectation at each such $v$ by

~~~math
\ll_d\frac{(1+G)^4}{\sqrt T}
\frac{1}{1+(j+1-v-T)^2/T}
\left(2^{-|v|/2}+\frac{1}{1+v^2}\right)
~~~

for $V=O(T)$, using the unmarked bound for bounded $v$. To remove larger $V$ in $0\le j\le J=O(T)$, note that $\tau(s)\ge 2^{C T}$ there if $V>CT$. The first moment of $\tau$ in an interval of length $H$ here is $O(\log N+\sqrt N/H)$ by counting complementary divisor pairs. Clipped incidence multiplicity is $O(T)$ since at each possible offset the large prime factor is unique. Thus all high-$V$ costs together are $O(T^2(\log N+\sqrt N/H)2^{-CT})=o(1)$ for a fixed sufficiently large $C$.

For $|j-T|>L\sqrt T, L=e^{20W}$, sum first over $j\equiv j_0\bmod d'$ for every divisor $d'\mid g$ in the positive expansion of $(1+G)^4$, then sum over incidence cofactors $b$ divisible by $d'$. This is the original adaptive order of summation. The sum of the translated envelope divided by $\sqrt T$ on that progression is $O(1/d'+1/\sqrt T)$. For $|v|\le L\sqrt T/2-O(1)$ the outside-strip integral improves this to $O(1/(Ld')+1/\sqrt T)$. The incidence weights of $d'\mid b$ are $O_a(1/d')$ after absorbing the fixed anchor into the constant. Only $d'=O(T)$ occur away from $j_0$. The convergent weighted divisor sum and the summability of the two-sided $v$-weights give $O_{a,d}(1/L)+o_N(1)$. For the remaining $|v|> L\sqrt T/2-O(1)$ the full progression bound and the tail of the summable weights suffice. The real tail $j>J$ is bounded by $2^d\sum_{j>J}\tau(n+j)2^{-j-1}$. The original positive far-tail estimate gives $o_N(1)$. All constants here can depend on the fixed word.

Restricting the nonnegative error numerators to $3\mid m'$ only decreases them. The denominator retains at least $(1/4-o(1))P_0/2$ of all incidence mass, since the avoidance bound holds for each $b$. Dividing gives conditional mean total signed chord error

~~~math
O_{a,d}\big((1+\log^2(W+2))/W+e^{-16W}\big)+o_{N;W}(1).
~~~

Choose $W$ sufficiently large before $N\to\infty$. Telescoping the full product and applying Markov leave a positive fraction of the original incidences where the complementary chord is strictly smaller than the distance $2\sin(\pi/2^{\ell+1})$ from the midpoint to the target word's endpoints. The actual signed residual on those incidences therefore has circle norm strictly below $2^{-\ell-1}$. Each $r_0$ has a unique certifying factorization for large $N$, since $p>b$ is its unique prime factor larger than $\sqrt{3r_0}$. Hence this is also positive lower density of source indices uniformly on the eligible windows. If $F(n)$ counts all original incidences and $F_{\rm ok}(n)$ the surviving ones, the source's bounded second moment gives

~~~math
\Pr_n(F_{\rm ok}>0)\ge (\mathbb E_n F_{\rm ok})^2/\mathbb E_n F^2>c_w>0 .
~~~

The lower bound is uniform for all sufficiently late eligible windows. Keep the incidence window $N<n\le N+H$ through Cauchy–Schwarz. A signed occurrence at shift $n$ occupies positions $n+1,\ldots,n+\ell$ for a word of length $\ell$. Discard at most $\ell$ distinct starts with $n>N+H-\ell$. All retained words are wholly contained in positions $N+1,\ldots,N+H$, including when $\alpha=1$ and $H=N$. This costs $O_w(1)=o(H)$ starts. For a prefix of length $M$, choose $N=H=\lfloor M/2\rfloor$ to obtain positive lower prefix frequency. In particular the two mixed words yield $D^+(E_+(8);2)<1$ through the binary transition inequality. For each fixed $s\ge1$, the word $0^s1$ breaks period $s$. GF-114 therefore also gives $D^+(E_+(8);2^s)<1$ using the same published-input proof, with a gap depending on $s$. [Binary discrepancy inequality](../../NormalityChecker/BinaryDiscrepancy.lean) · [GF-114 power-radix bound](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

## Exact finite checks

The reproduction computes nonadjacent signed coefficients and the local sixteen-column counts. It independently encloses the actual binary prefix by truncating the positive reciprocal series $\sum_{r\ge1}(8^r+1)^{-1}$, with a strict bound on the sum of termwise rounding and the infinite omitted tail. The output distinguishes mixed words from the one prescribed orientation. The 510 choices of length up to eight check the midpoint congruence exactly. These checks concern finite data. [Reproduction](../../scripts/phase33_signed.py)

At 8,192 binary digits the valuation-four class has 69 distinct candidates, 54 completed mixed words, 54 prescribed words and 45 shifts in the trimmed local cell. The valuation-six counts are 18, 16, 15 and 16. At 16,384 digits the corresponding counts are 140, 107, 107 and 86 for valuation four, and 35, 32, 30 and 32 for valuation six. Hail reproduced these counts and the exact exceptional upper bound $37841/512000000$.
