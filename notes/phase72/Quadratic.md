# What would force one outer trit?

For the ordinary fractional ternary expansion of $x$, let $d_{i+1}=\lfloor3\{3^i x\}\rfloor$. The sign $\sigma=1$ targets 2 and $\sigma=-1$ targets 0. The tests below are sufficient separately. They need not succeed on the same intervals. For $x=\sqrt2$ both arithmetic estimates remain **open**.

## 1. Which parity matters?

**Kernel-verified** in [Phase72Parity](../../NormalityChecker/Phase72Parity.lean). Write $F_i=\lfloor2\cdot3^ix\rfloor$. Then $F_i\bmod2=\lfloor2\{3^ix\}\rfloor$. A next 2 forces odd parity and a next 0 forces even parity. If 2 is absent after a given cut, the tails from there on are at most $1/2$, by summing the all-ones tail. The inequality is strict for irrational $x$. Reflect to treat absence of 0. Consequently arbitrarily late odd floors are equivalent to recurrence of 2, and arbitrarily late even floors to recurrence of 0. A favorable floor need not certify the very next digit.

Since $F_{i+1}=3F_i+d_{i+1}(2x)$, flips are precisely the ones in the doubled expansion. In particular [GF-569](../../NormalityChecker/Phase70Cosine.lean) and the parity argument give the equivalence between recurrence of both outer trits of √2 and recurrence of 1 in 2√2. This does not decide the middle digit of √2.

## 2. Two harmonics on a shifted cut

**Kernel-verified implication.** Set $p+q\sqrt2=(1+\sqrt2)^\ell$, $P=pq$, $A=p^2+2q^2$ and $j=\lfloor\log_3 P\rfloor$. For $\ell\ge2$ and $0\le i\le j$ the exact [integer reader](../phase71/Pell/README.md) gives $3^i A/P=F_i+z$ with $0<z<1$ and next trit of $2\sqrt2$ equal to $\lfloor3z\rfloor$. The initialized Lean theorems `earlier_floor` and `earlier_trit` now cover this full range.

At rows $\ell\ge3$ take $i=j-3$, $s=3^i$, $a'=(sp\bmod q)/q$. First change the power, then reduce modulo $q$. The entries $j=0,1,3$ for $\ell=1,2,3$ and $j\ge\ell$ thereafter give cofinal cuts. Since $2p^2=A+(-1)^\ell$,
$$
 2a'\equiv F_i+z+(-1)^\ell s/P\pmod 2 .
$$
Thus $(-1)^{F_i}\sin(2\pi a')\ge-\sin(\pi/27)>-1/8$. Write $M_h$ for the arithmetic mean of $\exp(2\pi i h a')$ over any nonempty finite set of eligible rows. A common floor sign $\sigma=(-1)^{F_i}$ forces
$$
 7\sigma\,\mathrm{Im}\, M_1+4\,\mathrm{Re}\,M_2\ge 3.
$$
Indeed the left side minus three on a singleton is $(1-W)(8W+1)$ with $W=\sigma\sin(2\pi a')$. A strict reverse inequality therefore forces at least one odd floor for the positive test, or an even one for the negative test.

**Quantifier.** If nonempty intervals may have length one, a strict reverse inequality on arbitrarily late intervals is equivalent to $W<-1/8$ on arbitrarily late single rows (`late_iff_single`). Averaging gives a possible proof strategy but no relaxation of this existence problem. At row 4 the positive expression is exactly 3. At row 6 it is strictly less than 3, the floor is odd and the immediate trit of √2 is 1. These examples are proved in the module.

## 3. Six harmonics at the original cut

**Paper proof.** Now $a=\{3^j p/q\}$ and $v=a$ on even rows, $v=\{1/2-a\}$ on odd rows. Use $M_h$ for means at this different phase. As in [GF-571 §3](../phase71/Pell/README.md), $2v$ modulo two is $F_j+\tau+z$ or $-F_j+\tau+1-z$, where $\tau=3^j/P$ and $z$ is taken at cut $j$. Each added part lies in $(1/3,2)$. Hence the open arcs centered at $1/12,7/12$ of radius $1/12$ force odd and even parity respectively.

Set $r=\sqrt3$, $c=r/2$, and let $S$ have coefficients $(2,2+r,3+r,3+r,2+r,2)$ in ascending powers from zero. The function
$$
 W(t)=(\cos(2\pi t)-c)|S(\exp(2\pi i t))|^2
$$
is nonpositive off the centered open arc. A strictly positive mean of its translate to either center therefore suffices for that center. Direct multiplication gives
$$
 ((z+z^{-1})/2-c)S(z)=z^{-1}+z^6+(1-c)\sum_{r'=0}^5 z^{r'} .
$$
Multiplying by $S(z^{-1})$ gives nonnegative coefficients, constant $(1-c)S(1)$ and sum $(1-c)S(1)^2$. Thus $\max_{1\le h\le6}|M_h|<1/(13+4\sqrt3)$ forces both means positive since $S(1)=14+4\sqrt3$. This improves $1/49$ at unchanged observables. The two scalar conditions may instead be tested on separate intervals.

## 4. A test using every position

**Kernel-verified** in [Phase72Sine](../../NormalityChecker/Phase72Sine.lean). Write $s_i=\sin(2\pi3^ix)$, $S=\sum_{u\le i<v}s_i$, $E=2\sum_{u\le i<v}s_i^2$, and $C$ for the target count at places $u+1,\ldots,v$. For $0\le u\le v$ put $P_i=(\sigma(\{3^ix\}-1/2))_+$ and $K=\pi(1+1/\sqrt2)^2$. Then
$$
 E/\sqrt2-\sigma S-\sigma(s_u-s_v)/4
 \le K(C+P_v-P_u)\le K(C+1/2).
$$
Indeed, for $w_i=\sigma s_i$ the triple-angle identity expresses the negative of the left side as $\sum_{u\le i<v}w_i(w_i-1/\sqrt2)^2$. For negative $w_i$ use $-w_i\le2\pi P_i$. The digit recursion gives $3P_i\le{\bf1}_{d_{i+1}=1+\sigma}+P_{i+1}$. Summation gives $2\sum P_i\le C+P_v-P_u$. The endpoint terms cancel across adjacent intervals.

For irrational $x$ the prefix energy tends to infinity. Otherwise $\|2\cdot3^ix\|\to0$, which would eventually triple each step and so must reach zero. Unboundedness above of $E/\sqrt2-\sigma S$ on prefixes suffices, in particular when the liminf of $\sigma S/E$ is strictly below $1/\sqrt2$. At $x=1/8$ the expansion repeats 01, the sine is always $1/\sqrt2$ and the positive test has equality. The Lean result `coefficient_sharp` rules out increasing the leading coefficient for general real inputs.

**Paper consequence.** For an irrational sharpness example, start at 0, repeat the preceding digit at square positions from 4 on, and toggle between 0 and 1 elsewhere. The repeats have unbounded gaps and occur infinitely often, precluding eventual periodicity. On a prefix of length $N$ the sine and energy sums differ from their periodic values by $O(\sqrt N)$, since at distance $d$ from the next repeat the error is $O(3^{-d})$. The same leading coefficient is necessary even for irrationals. Reflection interchanges the signs. For quadratic integers see the [growing remainder](Defect.md).

Cross-model review is internal AI work. No human peer review is claimed.
