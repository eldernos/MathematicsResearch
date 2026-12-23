# Natural reciprocal-prime sum · What a period would force

**Finite certificate.** The increasing-order decimal sum has no expansion
periodic with period *h* after *L* digits for any integers

~~~math
1\le h\le4096,\qquad 0\le L\le4\,566\,660-h .
~~~

For example, even a period of 4,096 starting immediately after digit
4,562,537 is excluded. **Open.** Irrationality and normality remain unresolved.
The interval theorem below is a **Paper proof**. The runs use the genuine
arithmetic history, with separately marked synthetic controls.

## The number and its past

For integer *b* ≥ 2 enumerate all primes in increasing order from $p_1=2$.
Write $k_i$ for the number of base-*b* digits of $p_i$. Set $S_0=V_0=0$ and

~~~math
S_i=\sum_{\ell=1}^i k_\ell,\qquad A_i=\frac{b^{k_i-1}}{p_i},
\qquad V_i=\sum_{\ell=1}^i b^{-S_{\ell-1}}A_\ell,\qquad U=\lim_i V_i .
~~~

Each reciprocal continues through all later slots. In decimal the first
twenty primes end at 71 with $S_{20}=36$. Both $V_{20}$ and
$V_{20}+2\cdot10^{-36}$ give the first 32 places
$0.53556787473329158140799188049858\ldots$ by truncation.
BC-48 concatenates primes. Truncating the reciprocals, placing them at
prime positions, and permuting them randomly also give different problems.

[GF-595, §§2.1 and 3.3](../../phase80/Primes/README.md) gives tail bounds
and the incoming phase. [GF-600, §3.1](../../phase81/Primes/README.md)
retains its whole history in a Fourier reduction. [GF-615](../../phase84/Primes/README.md)
concerns random prime pools and a prescribed-seed difficulty.
The [reciprocal-prime preprint, §§1, 2 and 10](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations.pdf)
poses the decimal irrationality question. Here we use equality of two
shifts to force the past phases into a particular circular order with
numerically constrained increments. No distribution hypothesis enters.

Write $\{x\}=x-\lfloor x\rfloor$ and define

~~~math
W_i=b^{S_i}V_i,\qquad \Phi_i=\{W_i\},\qquad
T_i=b^{S_{i-1}}(U-V_{i-1}).
~~~

Since $1/b<A_i\le1$ and each shift advances at least one place, the
series converges and $1/b<T_i<2$ by geometric comparison, strict because
some later coefficients are below one. Splitting at one slot gives

~~~math
T_i=A_i+b^{-k_i}T_{i+1},\qquad
W_i=b^{k_i}(W_{i-1}+A_i).
~~~

In fact $T_i<1$ if $p_i>b$. For every remaining prime $p$ of length
*m* then $p\ge b^{m-1}+1$, so $b^{m-1}/p\le b^m/(b^m+b)<1-b^{-m}$
for $m\ge2$. The shifted differences telescope. This restriction matters
at $p=b$, where $A_i=1$.

## A necessary interval and the order of the offsets

Use terminating expansions at endpoints. Period *h* ≥ 1 after *L* ≥ 0
digits means the digits at positions $n$ and $n+h$ coincide for every
$n>L$, counting from 1. Neither parameter need be minimal. Equivalently
$(b^h-1)b^L U$ is integral, by comparing fractional parts. This includes
terminating tails with $h=1$.

Suppose $p_j,p_{j+1},p_{j+2}$ have common length *k*, $B=b^k>2b$,
$h\mid k$ and $S_{j-1}\ge L$. Write $g_j=A_j-A_{j+1}$ and
$\Delta_j=\{\Phi_j-\Phi_{j-1}\}$. Then

~~~math
g_j-\frac{2}{B^2}<\Delta_j<g_j+\frac{2}{B}.
~~~

**Proof.** The two shifts at $S_{j-1},S_j$ are congruent modulo one.
They equal $W_{j-1}+T_j$ and $W_j+T_{j+1}$, respectively. Thus
$\Delta_j=\{D_j\}$, where

~~~math
D_j=T_j-T_{j+1}=g_j+\frac{T_{j+1}-T_{j+2}}B .
~~~

The numerator in the correction is $g_{j+1}+(T_{j+2}-T_{j+3})/B$,
strictly between $-2/B$ and 2 (use $T_{j+1}<2$ for the upper bound).
Moreover $g_j=(B/b)(p_{j+1}-p_j)/(p_jp_{j+1})>1/(bB)$ and
$g_j<1-1/b$. Hence the entire proposed interval lies inside $(0,1)$,
so $D_j=\Delta_j$.

**Sharper test.** With $z=A_{j+2}$ put

~~~math
c_j=g_j+\frac{g_{j+1}}B+\frac z{B^2},\qquad
w=\frac{B-1}{B^3}.
~~~

Substitution gives $D_j=c_j-wT_{j+3}$. Since $p_{j+3}>b$, we have

~~~math
c_j-w<\Delta_j<c_j-w/b .
~~~

This has width $(1-1/b)(B-1)/B^3$. It uses three known local terms
and allows a free remaining tail in $(1/b,1)$. It is strictly inside
the first interval since $0<g_{j+1}<1$ and $0<z\le1$.

**Travel.** In a class $j_0,\ldots,j_1$, take any
$j_0\le u\le v\le j_1-2$ with $S_{u-1}\ge L$. Then

~~~math
0<\sum_{j=u}^{v}\Delta_j=T_u-T_{v+1}
=A_u-A_{v+1}+\frac{T_{u+1}-T_{v+2}}B
<(1-1/b)(1+1/B)<1 .
~~~

Indeed both tails in the numerator lie in $(1/b,1)$, and $B>b-1$.
The entries $\Phi_{u-1},\ldots,\Phi_v$ occur strictly in that positive
circular order. Starting at $\Phi_{u-1}$ their increasing real lifts are
$\Phi_{u-1}+T_u-T_{j+1}$ for $u-1\le j\le v$, all within one turn.
They may cross zero. For a full class with at least three primes already
beyond the preperiod, take $u=j_0,v=j_1-2$. Otherwise start at the
first qualifying slot *start*, discarding a slot that straddles *L*.
Fewer than three remaining primes give no triple test.

**Last pair.** For $j=j_1-1$ with both primes of length *k* and the
same period and start hypotheses, $D_j$ need not be positive.
Put $a=A_j-(1-1/B)A_{j+1}$ and $r=(B-1)/B^2$. The exact identity
$D_j=a-rT_{j+2}$ gives

~~~math
a-r<D_j<a-r/b .
~~~

Since $-1<D_j<1$ (use $D_j=A_j-(1-1/B)T_{j+1}$), test **both**
$\Delta_j$ and $\Delta_j-1$ for membership. This extends the range of
cuts without appending an unjustified positive increment to the travel sum.

### Initialized calculation and controls

Independently of any period, the forward recurrence gives
$\Phi_0=0$, $\Phi_j=\{B(\Phi_{j-1}+A_j)\}$ and

~~~math
\Delta_j=\{(B-1)W_{j-1}+BA_j\}.
~~~

Only previous primes and the current prime enter. Exact agreement with
$D_j$ modulo one would force period *k* from $S_{j-1}$, by reversing
the two-shift identity. It would not prescribe a smaller divisor or an
earlier onset. The finite intervals alone do not even force this equality.

[The checker](checker.py) constructs rational controls with artificial
prefixes. At $S=4$ insert the local slots $11,13,17,19$, then a scaled
tail $1/2$. Compute their combined tail $T$ backwards and use prefix
$V=U-10^{-S}T$, choosing

~~~math
U=3\cdot10^{-S}+10^{-L}\left(1+\frac{d}{10^h-1}\right).
~~~

For $(h,d,L)=(1,0,4),(2,12,4),(2,12,5)$ exact shifts verify minimal
period and onset. Both triples pass both tests in the first two cases.
In the third case the first fails and the second passes. Adding
$10^{-(S+10)}$ to the completed number changes only the free continuation
and leaves the tested phases unchanged, while destroying period 2 at *S*
in the first two cases. Finally use $983,991,997,1009$ with
$(h,d,L)=(3,123,4)$. The first increment and the next, from the last
pair of three-digit primes, sum to **more** than one even with the correct
period. The second exceeds $0.99$ because its signed lift is negative.
These controls test local logic only. The actual prime history always
starts with $W_0=0$.

## Initialized witnesses

**Finite certificate.** Each row excludes all $(h,L)$ with *h* in the
listed set and $0\le L\le S$ for **each** displayed cut *S*. The cuts are
the number of digits before the first triple, the last eligible triple,
and the last pair respectively. The increment column gives
$\lfloor10^{10}\Delta_j\rfloor$ for the first triple. Both triple tests
fail at the first, second, middle, penultimate and last eligible starts.
Both signed lifts fail at the last pair.

| Decimal length | Periods | First | First increment scaled | Last triple | Last pair |
|---:|:---|---:|---:|---:|---:|
| 2 | 1, 2 | 4 | 3376623376 | 40 | 42 |
| 3 | 1, 3 | 46 | 4585193648 | 466 | 469 |
| 4 | 1, 2, 4 | 475 | 9225362906 | 4707 | 4711 |
| 5 | 1, 5 | 4719 | 2141192417 | 46519 | 46524 |
| 6 | 1, 2, 3, 6 | 46534 | 1092689239 | 459952 | 459958 |
| 7 | 1, 7 | 459970 | 3307079266 | 4562516 | 4562523 |

At length 3 the first two increments sum to less than 0.753, so this
two-step one-turn test misses both local failures. At length 2 the
corresponding sum exceeds 1.117 and already contradicts the order.
At length 7 the first pair of increments passes the travel threshold of
one, while the final two exceed it. The last triple alone still works for
a preperiod ending seven digits later than the start of those two.

There are also genuine cases where the sharper window is decisive.
In each row below the first interval **passes**, the next increment
still leaves the two-step travel below one, and the sharper interval
**fails** at the indicated triple. The exclusion is for every divisor
*h* of *k* and $0\le L\le S$ in that base.

| Base | Length | Start | Primes | Upper bound on two-step travel |
|---:|---:|---:|:---|---:|
| 2 | 7 | 106 | 79, 83, 89 | 0.938 |
| 6 | 2 | 9 | 17, 19, 23 | 0.976 |
| 9 | 2 | 4 | 11, 13, 17 | 0.454 |

In base 5 the very last eligible triple $107,109,113$ of length 3 at
$S=70$ passes the first window and fails the sharper one. This rules out
$h=1,3$ through $L=70$ when no second eligible increment remains.

### Integer enclosure ledger

For target $S=S_{j-1}$ use one residue per prime through $p_j$.
For $i<j$ reduce $(B-1)b^{S-S_{i-1}+k_i-1}$ modulo $p_i$. For $i=j$
reduce $b^{2k-1}$ modulo $p_j$. These exponents are positive, so even
$p_i=b$ or $p_i\mid b$ contributes residue zero. With $M=10^{32}$
sum $\lfloor M r_i/p_i\rfloor$ to get *N* and count the nonzero division
remainders to get *R*. A division contributes one error unit exactly when its remainder
is nonzero. In particular even a nonzero residue can divide exactly
at this scale. Cancellations from $B-1$ cost no rounding unit.
The unrounded sum lies in $[N,N+R]/M$ before taking fractional parts.
Only the lower endpoint is reduced modulo *M*, then add $R/M$ and
split at one if necessary. A split in a numerical witness causes the
checker to stop, as does any ambiguous comparison. A separate test forces
a split. Travel uses sums of lifted intervals without reducing modulo one.

[Expected output](expected.txt) gives counts per triple, including
664,577 terms and 664,572 roundings for the last decimal triple at length
7. Independent trial division, exact unshifted rational prefixes and the
forward phase recursion check all qualifying triples through lengths
7, 4, 3, 2, 2, 3 in bases 2, 3, 5, 6, 9, 10 respectively. Binary class
sizes begin 0, 2, 2, 2, so even a class with $B>2b$ can be too short.

## A simultaneous exclusion with no divisibility requirement

Let $S=4\,562\,537$, the end of all 664,579 decimal slots below $10^7$.
We enclose the first 4,128 digits of $\{10^S U\}$. Its last 32 digits

~~~text
83309181645303619975194920696998
~~~

occur just once in that word. If $1\le h\le4096$ and $L+h\le S+4096$,
their copy *h* places earlier would start at $S+4097-h>L$ inside the
same word. This proves the initial exclusion, including overlapping copies.
The [independent check](../../../reviews/phase87/B-check.md)
shortens the comparison to the last five digits, 96998. Both replays
now check a mismatch at each of the 4,096 shifts on those five places.
The earlier copy would begin at $S+4124-h$. Hence every
$L\le S+4123-h=4\,566\,660-h$ is excluded.
The hash identifies the computed word. The comparison uses the digits.

For each slot take $e=S-S_{i-1}+k_i-1$. For $e\ge0$ the numerator
is $10^e\bmod p_i$. For $e<0$ retain the full $10^e/p_i$ by dividing
$10^{4144+e}$ by $p_i$ at scale $10^{4144}$. Stop after 518 more
eight-digit primes, exactly 4,144 places. Of 665,097 divisions, 665,095
round down with nonzero remainder. Add two units to the error count
for the entire remaining tail. The two reduced enclosure endpoints give
the same 4,128-place truncation, with no wrap.

[Independent reverse check](reverse.py) uses a single sieve below
10,020,000, evaluates all 1,242 eight-digit slots there backwards as one
rational tail and rounds down once at scale $2^{13760}$. The omitted
part costs less than one unit. Scanning earlier primes backwards makes
the running length sum equal $S-S_{i-1}$ after including $p_i$.
For primes other than 2 and 5, Fermat's theorem reduces the exponent
modulo $p_i-1$. Allow one rounding unit per earlier prime and two for
the tail. Both endpoints again certify the same word, and each candidate
shift is checked separately.

### Work bounds and replay

The main sieve uses segments of 32,768 bytes and trial-divided sieving
primes up to $\lfloor\sqrt{10\,019\,999}\rfloor$. For a bound *X* it marks
multiples from the larger of the square and the first multiple in each
segment. Every composite has a prime divisor at most its square root.
A target scans at most $\pi(X)$ primes with one modular power per term,
using $O(\log(S+k+2))$ modular multiplications per power. The decimal
run budgets six such scans per class through length 7, one counting
pass and one shifted-word pass. Only the last uses the 4,144-place scale.
The sieve and a fixed number of integer accumulators suffice for these
passes. Exact forward prefix checks stop below 1,000. The reverse control
instead reserves 10,020,000 sieve bytes and a rational tail whose denominator
divides $10^{8\cdot1242}$ times the product of the 1,242 primes.

Run from this directory on Linux with standard-library Python. The reverse
check is silent on success. Neither checker relies on removable assertions.

Use the LF fixtures in a clean Linux checkout. Windows working copies may have CRLF line endings.

~~~sh
set -e
python3 -I -B checker.py > actual
cmp expected.txt actual
python3 -I -B -O checker.py > optimized
cmp expected.txt optimized
python3 -I -B reverse.py
python3 -I -B -O reverse.py
~~~

**First open step.** To exclude all eventual periods by the triple method
one would need, for each fixed *h*, violations at unbounded starts with
$h\mid k$ (a full turn on an eligible run would also suffice). Arbitrarily
many bad lengths without that divisibility coverage need not address a
given period. The finite block test also stops at a finite onset and
period. Neither witness family classifies the number. Cross-model review
is not independent human peer review.
