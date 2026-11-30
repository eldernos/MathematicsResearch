# Decimal disagreements for π and dyadic norm products

The BBP and even-Machin paths of GF-104 disagree in the ordered decimal-7 band at exactly three shifts through 262,144. For the prescribed quadratic orbits the geometric mean of a weighted integer norm defect over **all shifts** has an exact limit. The corresponding unweighted geometric means have positive lower bounds. The mean over ground returns alone remains open, although successive ground visits satisfy stronger congruences than the individual norm restrictions of GF-105.

## π and the actual ordered band

Let $A_m$ be the first $m$ BBP rows, and $B_k$ the Machin approximation using $2k$ terms in each arctangent. At decimal shift $n$ take the least $m,k\ge1$ satisfying $10^n\le4m^2 16^m$ and $10^{n+1}\le13k625^k$. Define $r_A=10^n(\pi-A_m)$, $r_B=10^n(\pi-B_k)$ and $y_n=\{10^n\pi\}$. The target is $0.7\le r_B<r_A\le0.8$ and $r_B\le y_n<r_A$. This last interval is exactly a disagreement of the lower prefix floors. It certifies the digit at $n+1$. [Clock law and definitions, GF-104](../phase31/classical-innovation-frontiers.md#two-natural-truncation-clocks-for-π)

**Finite certificate.** Among $1\le n\le262144$ there are 134 shifts in the ordered band. Exactly three also satisfy the crossing inequality. The eight fractional digits shown give half-open enclosures of width $10^{-8}$.

* At $n=15985$, $(m,k)=(13268,5716)$ and $y_n=0.77217515\ldots$.
* At $n=24932$, $(m,k)=(20698,8916)$ and $y_n=0.74941582\ldots$.
* At $n=60482$, $(m,k)=(50221,21631)$ and $y_n=0.74749063\ldots$.

Thus the first such certified seven is at position 15,986 on this pair of schedules. The search decides membership for every shift through the cutoff. The stage comparisons precede the use of any true digits. To reproduce run `python3 -B scripts/phase33_classical.py`. Each power is enclosed by two integer mantissas and a shared power of two, rounding lower mantissas downward and upper mantissas upward. The GF-90 BBP tail is strictly between $16^{1-m}/(8m+98/15)^2$ and $16^{1-m}/(8m+1)^2$. For the Machin residual, multiplying by $625^k$ gives the bounds

$$\frac{40/13-(4/239)(5/239)^4}{4k+1}<625^k(\pi-B_k)<\frac{10}{13k}.$$

Indeed the unsigned even arctangent remainder at $1/a$ is $a^{-4k-1}\int_0^1 t^{4k}/(1+t^2/a^2)\,dt$. For the lower bound at 5 use $1/(1+t^2/25)\ge25/26$, and upper-bound the subtracted remainder at 239 by its first omitted term. For the upper bound use $t/(1+t^2/25)\le25/26$ and integrate $t^{4k-1}$. Both actual scaled tails are positive and strictly below one under the scheduling inequalities. A separate binary-split finite sum for each arctangent, with a bound by the first omitted term, certifies the corresponding eight digits of $\pi$ at **every** band shift. None of the 134 phase comparisons straddled an endpoint. The argument grants no further crossing beyond this finite cutoff. [Exact enumeration](../../scripts/phase33_classical.py)

## Positive-dimensional decimal phases avoiding every disagreement

**Paper proof.** Keep the **actual** two scaled error sequences fixed. There is a set of decimal phases of positive Hausdorff dimension with a positive lower frequency of sevens for which the two lower-prefix comparison flags agree at every shift. This tests the information available in the two-clock law, including its exact time dependence.

Let $S=\{j\ge1:\min(r_A(j),r_B(j))>4/5\}$. The GF-104 joint log-uniform law gives $S$ natural density $\delta=\log^2(5/4)/(\log16\log625)>0$. At the positions $j+1$ for $j\in S$ write a freely chosen digit 0 or 7, with zero elsewhere. For a given $n$, let $j\ge n$ be the first shift with following digit 7. The phase $y_n(x)=\{10^nx\}$ satisfies $y_n(x)=10^{n-j}y_j(x)\le(7/9)10^{n-j}$. The stages are nondecreasing, and the unscaled BBP and even-Machin errors decrease. For Machin this follows by subtracting the two positive pair increments at 5 and 239 with their Machin weights; the former dominates term by term using $a^{-4k-1}[(4k+1)^{-1}-a^{-2}(4k+3)^{-1}]$. Hence $r_i(n)\ge10^{n-j}r_i(j)>(4/5)10^{n-j}$ for each path $i$. If there is no future seven then $y_n(x)=0$. In either case both correction flags are 1. In fact $y_n(x)\le(35/36)r_i(n)$ uniformly. The upper bound $r_i(n)<1$ proved above ensures one single integer is crossed.

Set every other eligible digit to 7, leaving the others free. The lower seven frequency is at least $\delta/2$. There are $(\delta/2)N+o(N)$ free positions among the first $N$ digits. Equip them with independent fair choices. A prefix cylinder of width $10^{-N}$ has mass $2^{-\delta N/2+o(N)}$, and an interval of that width meets at most two cylinder interiors. The mass bound and the cylinder cover yield Hausdorff dimension $(\delta/2)\log 2/\log10$ for this subset.

One may also realize eventual agreement with **rational** comparison paths at each such target. At BBP stages use the GF-104 grid of the actual full reduced denominator in $(x-U_m,x-L_m)$, with the GF-90 strict BBP bounds. Since $U_m/L_m\to1$ and $U_m<16^{-m}/(4m^2)$, its errors exceed $(35/36)$ of the actual errors at all sufficiently late stages while staying under the scheduled cap. At Machin stages translate $B_k$ by a dyadic rational approximating $x-\pi$ so precisely that the positive error exceeds $(35/36)(\pi-B_k)$ and stays below the strict proxy bound. Such choices preserve all odd principal parts and can preserve strict monotonicity by imposing tighter tolerances than the neighboring positive increments. These modeled paths have the prescribed comparison behavior. The true π numerators determine which phase belongs to the actual pair. An infinity of crossings in the ordered band remains open. [Full-denominator grid and scope](../phase31/classical-innovation-frontiers.md#how-much-denominator-data-survives-a-change-of-limit)

## An all-shift geometric mean on the quadratic orbits

**Paper proof using Ridout.** Take $(\alpha,c)=(\sqrt2,8),(\sqrt3,12)$ or $(\phi,5)$, where $\phi=(1+\sqrt5)/2$. For $n\ge1$ put $M=2^n$, $y_n=\{M\alpha\}$ and $z_n=2y_n-1$. Let $v_n$ be the nearest odd integer to $M\sqrt c$. Then $z_n=M\sqrt c-v_n$, using $M$ even in the golden-ratio case. Put $J_n=|v_n^2-cM^2|$ and $d_n=|z_n|\in(0,1)$. The following is an exact limit on the actual orbit:

$$\lim_{N\to\infty}\left(\prod_{n=1}^N \frac{J_n}{2^n}\frac{\sin(\pi d_n/2)}{d_n}\right)^{1/N}=\sqrt c.$$

In particular the lower and upper limits of the **unweighted** geometric means of $J_n/2^n$ are bounded below by $2\sqrt c/\pi$ and above by $\sqrt c$, respectively. To see this, $J_n/2^n=(\sqrt c+v_n/2^n)d_n$ and the geometric mean of the factors in parentheses tends to $2\sqrt c$. The remaining factor is $\sin(\pi d_n/2)=|\cos(\pi 2^n\alpha)|$. The sine double-angle identity gives

$$\prod_{n=1}^N |\cos(\pi 2^n\alpha)|=\frac{|\sin(\pi 2^{N+1}\alpha)|}{2^N|\sin(2\pi\alpha)|}.$$

For an algebraic irrational $\alpha$, Ridout's theorem for denominators supported at 2 implies $-\log_2\|2^m\alpha\|=o(m)$. To handle unreduced nearest-numerator fractions, reduce them to denominator $q\mid2^m$. Infinitely many violations with exponent $1+\epsilon$ would give infinitely many distinct reduced solutions of $|\alpha-a/q|\le q^{-1-\epsilon}$, since bounded $q$ gives only finitely many relevant nearby rationals. Thus the endpoint sine has $N$th root tending to 1. Finally $1\le\sin(\pi d/2)/d\le\pi/2$ by concavity and the tangent bound. At endpoints immediately before ground returns the terminal sine already has a positive absolute lower bound. [Quantitative Ridout-type theorem, Corollary 5.2](https://irma.math.unistra.fr/~bugeaud/travaux/CugiEv1.pdf) · [Ground and norm definitions, GF-91](../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1)

The measure in this identity counts each unit of **elapsed time** once. GF-91's discrepancy criterion counts each **ground return** once. The visits occupy a set whose positive lower density itself remains open. Splitting the identity at successive visits simply puts back one factor $2^{-G}$ for a gap $G$. Therefore the positive all-shift product does not give a positive ground-sampled geometric mean.

## A global tail bound for deep normalized defects

Define $h_n=n^{-1}\max(0,\log_2(2^n/J_n))$ for every $n\ge1$. For $0<\epsilon\le1$,

$$\#\{n\ge1:h_n\ge\epsilon\}\ll_c \epsilon^{-3}\log(2/\epsilon),\qquad \sum_{n\ge1}h_n^p<\infty\quad(p>3).$$

Indeed $h_n\ge\epsilon$ implies $|\sqrt c-v_n/2^n|=J_n/[2^n(v_n+2^n\sqrt c)]\le(2^n)^{-1-\epsilon}$. Take $S_1=\varnothing,S_2=\{2\},f_\infty=1+\epsilon,f_2=1$ in Bugeaud–Evertse Corollary 5.2. For $2^n>\max(2H(\sqrt c),2^{4/\epsilon})$ it gives at most $2^{32}(1+\epsilon^{-1})^3\log(12)\log((1+\epsilon^{-1})\log(12))$ rational lines. Each line contains at most one such pair since $v_n$ is odd and the denominator $2^n$ is already reduced. Smaller denominators add $O_c(1+1/\epsilon)$ positions. Integrating the count against $p\epsilon^{p-1}$ proves summability since $h_n\le1$. The same global bound holds after selecting actual ground visits. GF-91 gives $|G_r-\log_2(2^{n_r}/J_{n_r})|\le6$ there, so $\sum_{r:n_r\ge1}(G_r/n_r)^p<\infty$ as well. The factor $n_r$ in this denominator precludes deducing bounded mean $G_r$. Ordinary Roth gives a bound for unrestricted denominators at exponent $2+\epsilon$; the 2-adic condition and nonproportionality above supply the stronger count. [Bugeaud–Evertse, equations (5.10)–(5.13)](https://irma.math.unistra.fr/~bugeaud/travaux/CugiEv1.pdf)

## Consecutive ground returns and common prime factors

**Paper proof.** Enumerate the prescribed ground visits with $n_r\ge1$, and put $G_r=n_{r+1}-n_r$. The ground intervals for the three $\alpha$ are $(3-2\sqrt2,2-\sqrt2)$, $(2-\sqrt3,6-3\sqrt3)$ and $(2-\phi,4-2\phi)$, respectively. Each lies inside $[1/8,7/8]$ and contains $1/2$. At every return the actual nearest-odd numerator satisfies

$$v_{n_{r+1}}=2^{G_r}v_{n_r}+\varepsilon_r,\qquad \varepsilon_r=\operatorname{sgn}(z_{n_r})\in\{-1,1\}.$$

The difference is odd and equals $2^{G_r}z_{n_r}-z_{n_{r+1}}$. If $d_{n_r}\le1/2$, then $\|2y_{n_r}\|=d_{n_r}$, and GF-91's two-step cover gives $2^{G_r}d_{n_r}\le2$. Hence the difference has magnitude strictly below 3. If $d_{n_r}>1/2$, the only possible part of the $\sqrt2$ interval is $y<1/4$, which immediately doubles back into the interval. For $\sqrt3$ and $\phi$ the only possible part is $y>3/4$, and $2y-1$ immediately returns there. Thus $G_r=1$ in this case, where the difference is directly $2\lfloor2y_{n_r}\rfloor-1$. Its sign in either case is forced by $|z_{n_{r+1}}|<1$. Iteration gives the convergent signed expansion $\sqrt c=v_{n_0}/2^{n_0}+\sum_{r\ge0}\varepsilon_r/2^{n_{r+1}}$. Ground visits continue indefinitely since an irrational binary orbit has infinitely many transitions and the two-step cover applies.

Let $D_r=\gcd(J_{n_r},J_{n_{r+1}})$. It is odd. Any odd prime dividing $c$ and $J_{n_r}$ divides $v_{n_r}$ and cannot divide $v_{n_{r+1}}$ by the increment formula. For $p^e\mid D_r$, the two units $v_{n_{r+1}}$ and $2^{G_r}v_{n_r}$ have equal squares modulo $p^e$. Exactly one of their sum and difference is divisible by $p$; the difference is $\pm1$. Thus their sum vanishes modulo $p^e$, giving

$$D_r\mid 2v_{n_{r+1}}-\varepsilon_r,\qquad D_r\mid 4c\,4^{n_{r+1}}-1.$$

For $D=\gcd(J_{n_r},J_{n_{r+1}},J_{n_{r+2}})$ two consecutive changes of sign modulo $D$ give $D\mid 2^{G_{r+1}}\varepsilon_r+\varepsilon_{r+1}$. In particular the sum of $\log_2 D$ over $R$ consecutive triples is at most their $R$ middle gaps summed plus $R\log_2(3/2)$. For $c=8$, $D_r\mid2^{2n_{r+1}+5}-1$, so 2 has odd order modulo $D_r>1$. Equal signs $\varepsilon_r=\varepsilon_{r+1}$ force $D=1$. With opposite signs,

$$D\mid 2^{\gcd(2n_{r+1}+5,G_{r+1})}-1.$$

Thus even a split prime, for example 17 in $\mathbb Q(\sqrt2)$, cannot divide consecutive actual ground defects if the order of 2 modulo that prime is even. These divisibilities bound overlaps in factorizations. They give no lower bound on the individual sizes relative to the different powers $2^{n_r}$. [Earlier shell sieve, GF-105](../phase31/classical-innovation-frontiers.md#fixed-orbit-norm-products-and-height-tails)

**Finite certificate.** On shifts $1\le n\le8192$, the means of $\log_2(J_n/2^n)$ lie in $[1.059,1.064]$, $[1.347,1.352]$ and $[0.712,0.717]$ in the order $c=8,12,5$. Integer leading bits and 256th powers enclose every term. The maximum triple gcd is respectively 31, 11 and 11. The script checks both consecutive-return congruences on every eligible pair and the full triple restriction, including the sign refinement at $c=8$. [Integer checks](../../scripts/phase33_classical.py)

Rational affine changes of a quadratic representative preserve finite-state dimension in a fixed base. Applying that theorem here would require a **positive** dimension bound on some particular representative. A lower bound for counts of digit changes that is sublinear in prefix length, or visits to ground intervals that switch between representatives, does not give such an input. Rudolph's rigidity theorem concerns an invariant measure under both relatively prime multipliers with joint ergodicity and positive entropy; this one doubling orbit supplies no such second invariance hypothesis. The return-sampled product for the prescribed quadratic starts and infinitely many decimal sevens for π remain open. Cross-model review is not independent human peer review. [Doty–Lutz–Nandakumar, Theorem 4.3](https://www.cs.ucdavis.edu/~doty/papers/fsdra-icalp.pdf) · [Rudolph, Theorem 4.9](https://doi.org/10.1017/S0143385700005629)
