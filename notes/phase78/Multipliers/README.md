# Exceptional multipliers in translated intervals

**C1–C4 · Paper proof.** Let $b\ge2$ be an integer, $x$ any irrational real,
$M,H\ge1$ integers and $I=\{H,\ldots,H+M-1\}$. Take any finite list $F$ of
nonempty strings on $\{0,\ldots,b-1\}$. Repetitions have no effect.
Use fractional parts even for negative inputs. Cut $n\ge0$ skips the first
$n$ fractional digits. The next $L$ digits of $y$ have code
$\lfloor b^L\{b^n y\}\rfloor$ padded to width $L$.
This half-open convention takes terminating expansions at ties.

Write $A_F(k)$ for the number of strings of length $k$ containing no
member of $F$ wholly inside, testing every start including overlaps.
Thus $A_F(0)=1$. Let $E_F(I,x)$ count those $m\in I$ for which there
exists $N_m$ such that for every $n\ge N_m$ and every $w\in F$ the word
at cut $n$ of $mx$ differs from $w$ at its own length. Then

$$
 E_F(I,x)\le\min(M,A_F(k)),\qquad
 k=1+\lfloor\log_b((b+1)M)\rfloor.
$$

The proof works for **every** integer $k\ge0$ with $b^k\ge(b+1)M$,
and for $M>1$ even with $b^k\ge(b+1)(M-1)$. These are separate bounds,
since language counts need not increase with length. For the displayed
choice, $(b+1)M$ cannot equal a power of $b$ by coprimality.

## C1. Simultaneous separation

For every integer $Q\ge1$ and every starting cut $N\ge0$ there is an
$n\ge N$ with

$$
  \forall q\in\{1,\ldots,Q\},\quad
  \|q b^n x\|\ge 1/D,\qquad D=(b+1)Q,
$$

where the norm is distance to the nearest integer. In fact equality
is impossible for irrational $x$.

Suppose every cut from $N$ onward fails. At each such cut choose
$1\le q\le Q$ and an integer $a$ with $|qy-a|<1/D$ for $y=b^n x$.
At the next cut use $r,c$ with $|rby-c|<1/D$. Then

$$
 |bra-qc|=|q(rby-c)-br(qy-a)|<(q+br)/D\le1.
$$

The integer vanishes. This uses the actual two denominators, without
reduction or any requirement that centers be distinct. The lifts give
$c/r=b(a/q)$ even when the fractional parts wrap through zero.
Thus the signed error $y-a/q$ multiplies by $b$ at each step.
Its absolute value stays below $1/D$, so its initial value must vanish
(otherwise some power of $b$ exceeds its reciprocal). This gives
$x=a/(q b^N)$ at the initial cut, a contradiction.

For $Q=1$ nothing changes. Strict failure matters in the determinant
argument. At $b=2,Q=1,y=1/3$ the centers 0 and 1 are both at distance
$1/3$ at their respective cuts and are not exact successors.
Conversely $x=0$ never has a good cut, and in binary all its multiples
avoid 1, contradicting the proposed count for $M>1$ without irrationality.

## C2. Finite injection and the two exceptional sets

Let $S$ be the counted set. Use the maximum of its finitely many
thresholds (zero for the empty set) as $N$ in C1 with $Q=M$.
For $m>l$ in $S$, put $u_m=\{m b^n x\}$. Then

$$
 |u_m-u_l|\ge\|u_m-u_l\|=\|(m-l)b^n x\|\ge 1/D.
$$

The equality discards an integer. It accounts for the short arc across
zero, and only $1\le m-l\le M-1$ matters, even for $H=10^{100}$.
This also proves the variant with $Q=M-1$ when positive.
For $M=1$ there are no pairs. Two points with the same code at length
$k$ lie in one half-open interval of width $b^{-k}\le1/D$, hence have
strictly smaller separation. The codes are therefore distinct.
A forbidden subword starting at offset $i$ inside a code would occur
at cut $n+i\ge N$ of that multiple. All codes are allowed, proving
the claim. Words longer than $k$ impose no internal test. If all are
longer, or the list is empty, $A_F(k)=b^k$ and the displayed bound
is trivial. For the empty list $E_F=M$.

For failure of simultaneous recurrence, **at least one** listed word
occurs only finitely often. This is a union of singleton exceptional
sets, of size at most $\min(M,\sum_{w\in F_{\mathrm{distinct}}} A_{\{w\}}(k))$ (zero for
the empty list), where $F_{\mathrm{distinct}}$ deduplicates $F$ so the bound is invariant under repetitions. For example in base three the factorial construction
below with $m=1$ misses 2 but repeats 1, distinguishing the two tests
for the list of digits 1 and 2.

## C3. A sharp digit exponent

For one digit $a$ and $b\ge3$, put $\alpha=\log_b(b-1)$. Then

$$
 E_{\{a\}}(I,x)\le(b-1)^k
 \le (b-1)(b+1)^\alpha M^\alpha .
$$

For $b=2$ the count is zero. Avoiding either digit eventually would
give a constant tail and a rational multiple, impossible for $m>0$.

Fix $b\ge2$ and put $z=\sum_{j\ge3} b^{-j!}$. Its expansion has
infinitely many ones with unbounded intervening zero runs, so cannot
be eventually periodic. Rational expansions are eventually periodic
by repetition of long-division remainders. For each **fixed** $m>0$
take any $h$ with $m<b^h$. Choose $J>3$ so that $j!-(j-1)!>h$
for all $j\ge J$. The part of $mz$ before summand $J$ is an integer
multiple of $b^{-(J-1)!}$. Each remaining summand contributes the
width-$h$ block of $m$ ending at digit $j!$, on disjoint positions
strictly after that grid cut. The digits so assigned, with zeros
elsewhere, sum to strictly less than one grid unit by comparison with
the all-$(b-1)$ tail. There is no carry into the prefix or between
copies, and infinitely many gaps ensure this is the canonical expansion.

Consequently, for $b\ge3$, every $h\ge1$ and $a\ne0$, the exact count on
$[1,b^h-1]$ for $z$ is $(b-1)^h-1$. Each padded string avoiding $a$
works except the all-zero multiplier, and a digit present in the
string recurs in every late copy. For $a=0$ use $x=1-z$ instead.
Since $\{m(1-z)\}=1-\{mz\}$, subtracting digitwise from the all-$(b-1)$
expansion of one complements the digits without ambiguity by
irrationality. The missing digit on the original side is $b-1$,
giving the same count. For $z$ itself zero always recurs.
The ratio to $(b^h-1)^\alpha$ tends to one, excluding any smaller
uniform exponent or a uniform little-oh bound at this exponent.

For a nonempty list of maximum length $L$, the exact test for $mz$
is avoidance inside $0^L\,s\,0^L$ where $s$ is the padded string of
$m$. Eventually gaps exceed $2L$, so every late window is either
entirely zero or meets a single copy, and every pattern in this
padded test repeats. In particular when every forbidden word begins
and ends in a nonzero digit the exact count is $A_F(h)-1$.
In contrast, binary 11 avoids 01 internally while 001100 contains
it. Indeed binary strings avoiding 01 are precisely $1^i0^{k-i}$
for $0\le i\le k$, yet every infinite avoiding tail is eventually
constant. Thus $A(k)=k+1$ can coexist with $E=0$ for all irrational
inputs. There is no general matching lower bound of order $A(k)$.

## C4. Growth and uniform density

Fix $b,F$ and abbreviate $A=A_F$. If $A(t)=0$ for some $t$, then
$E=0$ for every interval since no infinite avoiding tail exists.
Otherwise let $\rho=\inf_{t\ge1} A(t)^{1/t}\ge1$. Splitting into
prefix and suffix gives $A(u+v)\le A(u)A(v)$. In particular for
$k=jt+r$, $0\le r<t$, one has $A(k)\le A(t)^j b^r$.
Taking upper limits of $k$th roots and then the infimum proves
$A(k)^{1/k}\to\rho$. For nonempty $F$ any member of length $L$
gives $\rho\le(b^L-1)^{1/L}<b$. Hence uniformly in $x,H$,

$$
 E\le A(k)= M^{\log_b\rho+o(1)}\qquad(M\to\infty).
$$

More explicitly, with $R=A(t)^{1/t}$ for any fixed $t\ge1$,
$E\le b^{t-1} R (b+1)^{\log_b R} M^{\log_b R}$ by the same split.
For empty $F$ use $\rho=b$. A pure power at the limiting exponent
for $A$ need not hold, as 01 shows.

Here is also a polynomial correction for a finite list in the non-extinct case ($A(t)>0$ for all $t$, so $\rho\ge1$). Let
$d=\max(\{1\}\cup\{|w|:w\in F\})$. Use all allowed strings of
length at most $d-1$ as states, starting empty. Append a digit,
reject if a forbidden suffix appears, then retain the last at most
$d-1$ digits. Every newly completed occurrence is tested. With $s$
states and transition matrix $T$ counting digit choices, the formal
generating series is $e_{\emptyset}^T(I-zT)^{-1}\mathbf1$ by summing
paths. By the adjugate formula its reduced denominator has degree
at most $s$. Factor over the complex numbers with constant term one
as $\prod_{i=1}^p(1-\lambda_i z)$, counting repetitions.
Here $p\ge1$ since all counts are positive. Each $|\lambda_i|\le\rho$,
since the series converges absolutely for $|z|<1/\rho$ by the root
limit, and multiplication by the denominator there gives the numerator,
precluding a reduced pole. Expanding the geometric factors bounds
the reciprocal denominator coefficient at $k$ by
$\binom{k+p-1}{p-1}\rho^k$ by weak compositions. Multiplying by the
fixed numerator costs at most the sum of absolute coefficients since
$\rho\ge1$. Thus $E=O_{b,F}((1+\log M)^{s-1} M^{\log_b\rho})$.

The singleton union bound now gives density one for simultaneous
recurrence of all words of each **fixed** length $L\ge1$, uniformly
over translated intervals and irrational inputs. For aligned starts
$n\equiv0\bmod L$, apply C3 and the union bound in base $B=b^L$,
where each digit corresponds to one padded block. For $B\ge3$ the
exceptional count is at most $B(B-1)(B+1)^\beta M^\beta$ with
$\beta=\log_B(B-1)$, and for $B=2$ it vanishes. No claim selects
$m=1$, gives normality, or provides one multiplier for every length.

## Scope and sources

* **External input for comparison only.** Noga Alon and Yuval Peres,
  [Uniform dilations, GAFA 2 (1992), Corollary 7.2 and remark, pp. 26–27](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Uniform%20dilations.pdf#page=26)
  give Mahler's existence conclusion for all digits and state density
  one in the remark. Their hypotheses apply to irrational $x$ and
  integer base $b^L>1$, giving aligned recurrence as in
  [Phase 55 §5](../../phase55/w1-q-allbase-priority-astra.md).
  C1–C4 prove a finite count in every translate without using that theorem.
  The prime and square remarks are separate from our interval argument.
* **Kernel-verified prior result.** [GF-505, part 1](../../../docs/results.md#gf-505),
  [exists_mul_word_recurrent_farey_sharp](../../../NormalityChecker/Phase56ClassicalRecurrence.lean#L827),
  gives for each prescribed length-$L$ word and irrational input a recurrent
  witness $1\le m\le b^{L+1}-b-1$ for all $b\ge2,L\ge1$.
  The exact-successor contradiction follows the method immediately
  preceding that theorem. Here the determinant estimate supplies a
  simultaneous cut for all small differences, followed by counting.
  The count does not recover that small witness cap in general.
  See [Phase 57 §§1–2](../../phase57/w1-e1-farey-lit-audit-sonnet.md)
  for the separate lower construction and priority qualifications.
  Historical priority remains open. Cross-model review is not independent
  human peer review.

## Wave 3 interfaces

Proposed Lean statements, uncompiled. The universal integer formulation
avoids a nearest-integer selector in the injection. Use
[the existing wordAt](../../../NormalityChecker/SimpleNormalityKernel.lean#L65).
The last statement abstracts allowed codes as a finite set. Take it to
be the codes of allowed strings and use C2's offset argument to discharge
eventual membership.

~~~lean
import NormalityChecker.Phase56ClassicalRecurrence
open Filter
namespace NormalityChecker.Phase78Multipliers
open SimpleNormalityKernel

theorem common_cut {b Q : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    {x : ℝ} (hx : Irrational x) (N : ℕ) :
    ∃ n : ℕ, N ≤ n ∧ ∀ q : ℕ, 0 < q → q ≤ Q → ∀ a : ℤ,
      1 ≤ (((b : ℝ) + 1) * Q) * |(q : ℝ) * ((b : ℝ)^n * x) - a|

theorem cut_card {b Q k n : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    (hk : (b + 1) * Q ≤ b^k) {x : ℝ}
    (hcut : ∀ q : ℕ, 0 < q → q ≤ Q → ∀ a : ℤ,
      1 ≤ (((b : ℝ) + 1) * Q) * |(q : ℝ) * ((b : ℝ)^n * x) - a|)
    (S A : Finset ℕ)
    (hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q)
    (hmem : ∀ m ∈ S, wordAt b k ((m : ℝ) * x) n ∈ A) :
    S.card ≤ A.card

theorem eventual_card {b Q k : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    (hk : (b + 1) * Q ≤ b^k) {x : ℝ} (hx : Irrational x)
    (S A : Finset ℕ)
    (hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q)
    (hmem : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop,
      wordAt b k ((m : ℝ) * x) n ∈ A) :
    S.card ≤ A.card

end NormalityChecker.Phase78Multipliers
~~~

In cut_card choose the integer difference of floors of the two lifted
points and use Finset.card_le_card_of_injOn. Test $Q=1$ and $b^k$
just above the threshold first. Formalization including the subword
bridge remains open.

## Finite certificate

[check.py](check.py) contains all inputs. Run from the repository root
(PowerShell, local and Hail respectively).

~~~powershell
python -I -B notes/phase78/Multipliers/check.py
python -I -B -O notes/phase78/Multipliers/check.py
Get-Content -Raw notes/phase78/Multipliers/check.py | ssh hail "python3 -I -B -"
Get-Content -Raw notes/phase78/Multipliers/check.py | ssh hail "python3 -I -B -O -"
~~~

All four exited 0 with the same output.

~~~text
successor pairs 197536 separated cuts 118636
finite copy tests 5617
~~~

The rational grid uses $2\le b\le5$, $1\le M\le7$, $1\le d\le80$,
$-d\le t\le d$ for lifts $t/d$. It checks the determinant and signed
error transport, compares modular differences to point gaps, and
independently counts occupied cylinders far above $M$. Long division
checks two factorial copies for bases 3 through 5 and widths 1 through 5.
The finite complement uses the all-maximal 24-digit string, not a
canonical expansion of a complemented rational. These checks establish
no infinite-tail property of any input.
