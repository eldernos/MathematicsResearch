# Two synchronized heads of ln 2

**Original digits — Open.** The proposed joint count below would give
both binary digits positive lower frequency. In fact it reduces to
[LS-41 §§3,5](../../phase84/Logarithm/README.md) and
[GF-322](../../../docs/results.md#gf-322). We stop at that reduction.
There is a **Paper proof** obstruction for a specified relaxation.
Even simultaneously fixing both reduced denominators at the initial
cuts, linearly many low numerator digits on each side, the exact next
blocks and overlapping strict remainder bounds allows the same rational
target at each sufficiently large $M=3^j$ separately. The increment
over the one-cut control [BA-334](../../../docs/barriers.md#ba-334)
in LS-41 §6 is the binary coprime construction and its simultaneous
use with the ternary construction for a common target.

The comparison of the Taylor and atanh series already occurs in
[GF-172](../../../docs/results.md#gf-172) and
[GF-182](../../../docs/results.md#gf-182).
[GF-545, part 2](../../../docs/results.md#gf-545)
([Phase 63 B1](../../phase63/w1-b1-ln2-heads-sol.md)) synchronized
the literal heads at unique valuation maxima, established their strict
signed difference and proved rigidity of the endpoint. See also the
denominator controls [BA-288](../../../docs/barriers.md#ba-288) and
[BA-294](../../../docs/barriers.md#ba-294).

## Intended consequence and test

Use the event and quantifiers of LS-41 §1. Fix the countable field
containing the roster and ln 2 before the draw. On the stated common
event take any nonempty proper union with odd-series sum $z$ and put
$w=a-z$, $a=\ln 2$. Write $E_N$ for the proportion of equal first
bits of $\{2^nz\},\{2^nw\}$ over $0\le n<N$. For either fixed
$k=1,3$, the following target would give $\liminf E_N\ge\eta/(12k)$,
$D^+(a;2)<1$ and lower frequency at least $\eta/(48k)$ for each bit.
Here $D^+$ is limsup extreme interval discrepancy of the binary orbit.

For some $\eta>0$ and every sufficiently large $j$, put $M=3^j$,
$R=M+2\lfloor M/24\rfloor$, $U=\lceil\log_2 3^R\rceil$.
With the literal heads $X=H_2(U), Y=H_3(R)$ defined below, seek

~~~math
\#\{0\le n<M:\ \min(\|k2^nX\|,\|k2^nY\|)\ge 1/8\}\ge\eta M.
~~~

Double bars denote distance to the nearest integer. The count uses
both actual numerators at the same starts. There is no choice of a new
split or multiplier as the prefix changes.

## Exact overlap and the lost coordinate (Paper proof)

For $q=2,3$ take $f_q(i)=(q-1)/(iq^i)$ on indices starting at 1
with step $q-1$. Sum through an admissible $s$ to obtain $H_q(s)$.
Integrating the geometric series for $1/(1-x)$ to $1/2$ and
$2/(1-x^2)$ to $1/3$ gives the same endpoint $a$. Initialize
$P/Q=0/1$. At each index replace the pair by

~~~math
(iq^iP+(q-1)Q,\ iq^iQ)
~~~

and divide by its positive gcd. Equivalently for $D_s=q^s$ times the
lcm of the included indices the initialized constraint is

~~~math
D_sP=Q\sum_{i\le s}(q-1)D_s/(iq^i)
~~~

on that grid. The signed error head minus endpoint is $-e_q(s)$,
where $f_q(s+q-1)<e_q(s)<c_q f_q(s+q-1)$ with $c_2=2,c_3=9/8$
by strict geometric comparison.

For any observation radix $b\ge2$, start $n\ge0$ and integer guard
$g\ge1$, take the least positive odd $R$ with $3^R\ge b^n2^g$,
then $U$ as above. Thus $3^R\le2^U<2\cdot3^R$. Both errors are
below $2^{-g}b^{-n}/R$. The prefix schedule above likewise covers
every $n<M$ in binary with scaled error below $(2/3)^M/R$.
Writing $e_2,e_3$ at these final cuts, the overlap is exactly

~~~math
X-Y=e_3-e_2,\qquad
P_2Q_3-P_3Q_2=Q_2Q_3(e_3-e_2).
~~~

In particular the two open intervals obtained by adding the respective
error bounds intersect. For either head let $r$ be the least residue
of $kb^nP$ modulo $Q$. The corrected representative is
$r/Q+kb^ne-\lfloor r/Q+kb^ne\rfloor$. This charges a wrap even at
exact equality to one and works also for negative multipliers.
The two corrected representatives agree. Without correction one must
use circle distance across the seam.

For fixed integers $h,l$, the phase $b^n(hX+lY)$ differs from
$(h+l)b^na$ by $-b^n(he_2+le_3)$. Hence the exponential averages
differ by at most $2\pi(|h|+|l|)$ times the maximum scaled error.
With vanishing error the difference character tends to one and all
others test just the original coefficient at $h+l$. In contrast the
additive pair of [LS-38 §1](../../phase83/Factors/README.md)
has phase $(h-l)z+la$ before scaling. Its exceptional rows are $h=l$.
Neither construction cancels the unknown endpoint character.

For the count, write $A_N(x)=N^{-1}\sum_{n<N}\|2^nx\|$.
A hit gives true distance at least $1/8-o(1)$ uniformly. Retaining
the first $M$ terms for $M\le N<3M$ gives
$\liminf A_N(ka)\ge\eta/24$. Use $A_N(ka)\le kA_N(a)$ and
LS-41 §3, which gives $E_N=2A_N(a)+o(1)$ and the stated digit bounds.
Conversely $D^+(ka;2)<1$ gives positive lower density of binary
changes by GF-322. Each change has true distance at least $1/4$,
so both heads pass eventually at every such start. Thus existence of
a positive constant is equivalent to strict discrepancy for $ka$.
For $k=3$ this is stronger in general, as $a=1/3$ shows.

For $u=\{2^nz\},v=\{2^nw\},t=\{2^na\}$ the carry is
$\lfloor u+v\rfloor=u+v-t$ and the bit is $2t-\{2t\}$.
At sum one the carry is one and the bit zero, at sum zero both vanish,
and at $t=1/2$ the bit is one. Telescoping and uniform marginals
give mean carry equal to zero frequency up to $o(1)$ (LS-41 §2).
A limit of one half would give simple normality. No signed bound follows
here beyond what the proposed unsigned estimate would imply.

## Simultaneous rational controls (Paper proof)

The moving-origin construction of GF-545 already preserves the signed
difference, both valuations and the cleared numerator modulo each
retained lcm. It subsumes the following elementary control.
A common translation $X,Y,a\mapsto X+\delta,Y+\delta,a+\delta$
preserves the exact difference and all tail inequalities. Taking
$\delta=1-a$ kills every integer character's oscillation. It violates
both initialized sums already at the first term if the entire history
is shifted. It need not preserve denominators. The next control
preserves more one-cut arithmetic but requires only interval overlap,
not the literal cross determinant.

Put $T=\lceil\log_2 3^M\rceil$. Let $J$ be the **first** maximizer
of $i+v_2(i)$ through $T$, where $v_p$ counts prime factors with
multiplicity at prime $p$. Then $T-\log_2 T\le J\le T$. Take the
initial cuts $(s_2,s_3)=(J,M)$ and final cuts $(t_2,t_3)=(U,R)$.
Write $P_q/Q_q$ now for each reduced initial head and
$W_q=H_q(t_q)-H_q(s_q)$ for the literal block restored afterward.

For every sufficiently large $j$ and each $d=1,1/3$ there are
integers $B_2,B_3$ simultaneously satisfying, on each side,

~~~math
\gcd(B_q,Q_q)=1,\qquad B_q\equiv P_q\pmod{q^{\lfloor s_q/12\rfloor}},
~~~

~~~math
f_q(t_q+q-1)<d-B_q/Q_q-W_q<c_q f_q(t_q+q-1).
~~~

Thus even the corrected intervals have a common point. On multiplying
by $k2^n$ the raw congruences persist, including after reduction modulo
$Q_q$ since the protected power divides it. For $d=1$ neither restored
head has any hits at either frequency eventually. At $d=1$ the corrected
residue reaches one exactly, so subtracting the floor returns phase zero.
Circle distance alone would not specify the representative. For $d=1/3$ every
start hits at 1 and none at 3 by the uniform error bound. With the
same $z$ and complement $d-z$, LS-41 §4 gives respective limiting
carry means 1 and $1/2$, agreement means 0 and $2/3$.
Neither $1-z$ nor $1/3-z$ is the complementary subsum $a-z$.

**Proof.** For 3 this is exactly LS-41 §6, including the choice of
$R$ and $v_3(Q_3)=M+j$. For 2 the term at $J$ uniquely minimizes
the valuation through $J$ by the first-maximizer rule. Consequently
$v_2(Q_2)=J+v_2(J)$ and $P_2$ is odd. Each odd prime in $(J/2,J]$
occurs in only one term denominator and survives reduction.

For completeness let $\theta(x)=\sum_{p\le x}\log p$ over primes.
The central binomial coefficient of order $s$ contains all primes in
$(\lceil s/2\rceil,s]$, so iteration gives
$\theta(s)\le(2s+O(\log s))\log 2$. For $m=\lfloor J/2\rfloor$,
$\binom{2m}{m}\ge 2^{2m}/(2m+1)$. Primes through $\sqrt{2m}$
contribute at most $\sqrt{2m}\log(2m)$ to its log by the factorial
floor formula (at most one per power). Larger primes occur at most
once and those in $(2m/3,m]$ among them contribute zero since
$\lfloor 2m/p\rfloor=2\lfloor m/p\rfloor$. Subtracting
$\theta(2m/3)$ therefore leaves at least $J(\log 2)/3-o(J)$
in $(m,2m]$, contained for integer primes in $(J/2,J]$.
Hence $\log_2 Q_2\ge J+J/3-o(J)$.

Set $B_2=P_2+2^{\lfloor J/12\rfloor}h$. The allowed open interval
for $h$ has length

~~~math
L=Q_2/((U+1)2^{U+1+\lfloor J/12\rfloor}).
~~~

Since $U-J=J/12+O(\log J)$, $\log_2 L\ge J/6-o(J)$.
All odd prime divisors of $Q_2$ are at most $J$ and their number
$r=o(J)$ by splitting at $\sqrt J$ and using the upper theta bound.
Each excludes one class of $h$. Chinese remaindering and
inclusion-exclusion give at least $L2^{-r}-2^r>0$ survivors,
allowing unit counting error per subset. The two choices are independent
integer feasibility problems for the **same fixed** $d$. Once that target
is fixed the problems decouple. Overlap follows automatically and adds
no further restriction. The proof uses no probabilistic independence.

Both replacements violate the displayed initialized constraint at
their initial cuts. Indeed $2/3<a<3/4$ by the first ternary term
and strict geometric comparison, so the shrinking errors exclude
either rational with the genuine heads. Exact updates from zero
would force those heads. No consistency of alternate updates between
scales or preservation of final reduced denominators is claimed.
The distinction parallels [BA-294](../../../docs/barriers.md#ba-294)
for scaled base-4 heads. Here the comparison is with its registered
scope only. No priority claim is intended.

## Finite certificate and stopping point

[checker.py](checker.py) includes the inputs. It checks the fraction
sums against independent lcm numerators, searches the two progressions,
checks strict overlap and seams, and rejects two wrong alignments.
Omitting the last binary term while keeping its final tail bound puts
the upper endpoint below the ternary lower endpoint. Counting the last
odd term twice with unchanged tail puts its lower endpoint above the
binary upper endpoint. These are finite failures of the exact update
at $U,R$ respectively. The alternate pairs also change the actual
head difference in these examples.

[Expected output](expected_output.txt) lists $M,T,J,U,R,d$, the two
literal hit counts at 1 and 3, then the two replacement counts, followed
by $B_2,B_3$ on the next line. Literal counts are 57 and 65 at 81,
180 and 187 at 243. These are finite measurements only. Replay here
with shell pipeline failure propagation enabled.

~~~sh
python3 -I -B checker.py | cmp - expected_output.txt
python3 -I -B -O checker.py | cmp - expected_output.txt
~~~

**First missing estimate.** One needs a uniform positive fraction of
starts away from the seam using the initialized numerator updates,
already for the single LS-41 §5 count at frequency 1. A proposed
two-head argument must use the initialized updates across scales on
at least one side. The literal determinant already follows from those
updates. The next test is to find how long a block can be restored at
one cut while retaining coprime substitutes for $1$ and $1/3$, and
whether excluding them beyond that length yields a quantitative hit
count beyond the endpoint rigidity of GF-545. No new frequency bound,
normality, nonnormality or all-thin law follows. The
[endpoint assessment](../../../docs/phase84-logarithm.md) remains
unchanged. Cross-model review is not independent human peer review.
