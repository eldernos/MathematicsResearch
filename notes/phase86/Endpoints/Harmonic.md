# A separate harmonic window for the rational allocation

**New paper proof, awaiting review.** The [E review](../../../reviews/phase86/E-review.md)
correctly leaves (R) conditional at its pins. The following argument
postdates it. It uses [D §§3–6](../Mixed/README.md) and
[the selector proof](../Mixed/Selector.md) at `e18137d9`.
Neither D review covers this extension. Cross-model review is not
independent human peer review.

**Claim.** In the [notation of E §§1–4](README.md), almost surely on the
cube-root law, simultaneously for all finite lists of label sets, all
integer bases and all integer characters of any mix of the three
allocations, a nonconstant restriction has vanishing Weyl average.
Use the product of the three original affine factors and two further
factors for *U*₁ and *U*₂, always sharing *L*(*S*) = *U*₀(*S*).
A separate deterministic stream defined below has this same property.
In particular each proper nonempty set gives **seven** jointly absolutely
normal coordinates, the five of E1-TA followed by *P*ʳ and *Z*ʳ.
Indeed a constant row on ℝ⁵ must drop both new directions by their
nonzero diagonal coefficients, then E1-TA's polynomial calculation applies.
The same works with seven separately chosen proper nonempty sets,
by varying the two new factors in turn on the corresponding membership
components and then using the different-sets proof of E1-TA.
This implies the (R) premise of §4.3, including the orbit and per-set
conclusions. The proof needs only linear dependence on the two new inputs.
It does not assert the original polynomial D86-H or cover the unmodified
EqualRate86 for those inputs.

## 1. Reduce the row before choosing a clock

Combine membership coefficients of each *U*ⱼ, *j* = 1, 2, over labels,
including the multiplier 12 or 8/7. Each resulting scalar column takes
finitely many rational values. If constant, replace it throughout by its
value times the corresponding total, which belongs to ℚ(*L*,*D*,*T*) by
E0. Include it in the true intercept. If both disappear, D applies directly
on the random event. For the new selector §4 below retains D's tests.

Otherwise let *d* be the largest surviving harmonic index. The phase before
scaling is a polynomial in the ordinary inputs over ℚ(*L*,*D*,*T*) plus
the remaining linear harmonic terms. Its top harmonic column has two
distinct values. No nonvanishing derivative assumption about the ordinary
inputs is needed. This covers any restriction involving an active harmonic
direction, even where all ordinary derivatives vanish.

Fix the data, base *b* and integer *M* ≥ 1. Use D's schedule, retained
starts, upper and lower cuts and history with the following shift. Write
*W* = *MK* for the window parameter to distinguish it from harmonic
numbers, and $R=H_N=\sum_{a=1}^N 1/a$.
Explicitly,

~~~math
\alpha=\log_2 b,\quad N=3^r\le x=\alpha n<3N,\quad
h=\lfloor\log_2(N/R^d)\rfloor,\quad \beta=2^h R^d/N\in(1/2,1],
~~~
~~~math
B=2\lfloor(x-h)/2\rfloor,\quad \theta=x-h-B,\quad
l=B-2W,\quad u=B+W,\quad v=x/N.
~~~

Keep *l* ≥ *N*, *u* < 3*N*−2*t* for ordered tail length *t*. Eventually
0 ≤ *h* = *O*(log *N*). Thus D's edge loss is *o*(*N*) and the same
*M* fresh complete blocks fit in (*l*,*B*]. Use the exact head through
*l*. A block straddling *l* is already known, and its slots after *l*
contribute to the increment as known terms.
The upper cut includes every odd slot through *u*.

## 2. Freeze the whole polynomial in the harmonic number

The unscaled tail after any cut *y* in the shell is
*O*(2⁻ʸ *R*ᵈ/*N*) by *H*_{y+k} ≤ *H*ᵧ + *k* and geometric summation.
Thus the scaled tail at *u* is *O*(2⁻ᵂ), and the scaled increment after
*l* is *O*(2^(2*W*)). All partial inputs lie in a fixed compact box.
Linearize the polynomial increments using its gradient at the head
through *N*−1, retaining the phase at *l* exactly. Bounded second
derivatives give turn error *O*(2^(2*W*−*N*) *R*ᵈ/*N*) = *o*(1)
by the same tail estimate. Orders two and three in the ordinary
**increments** can be discarded at cost *O*(2^(2*W*)/*N*), since
their unscaled tails are *O*(2⁻ˡ/*N*²). All these bounds hold for
every completion and for subsets of the increment slots.

Choose a modal label type below *w* using the entire combined column,
including all ordinary indicators. Its multiplicity is at least *w*
divided by the fixed alphabet size. Choose one of two fixed witness
labels differing in the top harmonic coefficient so that its difference
from the mode is at least half their gap in absolute value. Both are
eventually available. Fix these choices for the shell. For the witness
minus mode the retained prefactor difference is

~~~math
G(m)=\frac{P(H_m)}m+\frac{P(H_{m+1})}{2(m+1)},\qquad
P(z)=\sum_{j=0}^d a_j z^j .
~~~

The constant term is the frozen ordinary order-one difference. The
coefficients can depend on the history and shell but are bounded, and
|$a_d$| (the leading coefficient in absolute value) is bounded below
uniformly. Put

~~~math
C_N(v)=\frac{P(R+\log v)}{a_d R^d},\qquad
T(v)=\beta 2^{\theta(v)}C_N(v)/v .
~~~

Here log is natural. On [1,3], $C_N$ = 1 + *O*(1/*R*) in the norm
including two derivatives, by expanding the polynomial of degree ≤ 2.
In particular it is positive eventually. **Keep it inside the phase.**
Replacing it by one before multiplication could cost 2^(2*W*)/*R*,
which grows without bound.

For *m* = *B*−1−2*i*, 0 ≤ *i* < *W*, integral comparison gives
|*H*ₘ−*R*−log(*m*/*N*)| ≤ 1/*N*. Both *m* and *m*+1 are within
*h*+2*W*+2 of *x*. Replacing their harmonic numbers by *R*+log *v*
therefore costs *O*((1+*h*+*W*)/*N*) each, and replacing their scaled
reciprocals *N*/*m*, *N*/(*m*+1) by 1/*v* costs the same. Since
*P* and its derivative there are *O*(*R*ᵈ) and *O*(*R*^(*d*−1)),
respectively, the turn difference satisfies

~~~math
b^n 2^{-m}G(m)
=2^{1+2i}\frac32 a_d T(v)
+O\left(2^{1+2i}\frac{1+h+W}{N}\right).
~~~

At samples take θ(*v*) = θ. Even summed in absolute value over the
window the error tends to zero since 2^(2*W*) = *N*^o(1). Retaining
the lower log powers is essential also for opposite signs, for example
*P*(*z*) = *z*² − *z*.

**Finite control.** With *N* = 3⁷, *W* = 3 (a toy window),
*P*(*z*) = *z*ᵈ − *z*^(*d*−1) and *b* = 2, the shifts for
*d* = 1, 2 are 8 and 4. At each of the nine slots per degree in
[the replay](HailReplay.md#harmonic-freezing-control), the absolute
turn error is bounded by 10·2^(1+2*i*)(1+*h*+*W*)/*N*.
This finite example does not bound the asymptotic implied constant.

## 3. The mesh, sampling and simultaneous quantifiers

Use [D §4](../Mixed/README.md#4-mesh-and-sampling) with *q* = 2,
period one. On each of its arithmetic progressions θ(*v*) is an affine
function of slope *A* reduced modulo two, with sample spacing Δ satisfying
Δ(1+|*A*|) ≤ (α+4)/√*N*. On smooth pieces

~~~math
(\log T)'=A\log 2-1/v+O(1/R),\qquad
(\log T)''=1/v^2+O(1/R)\ge 1/18
~~~

eventually. The first derivative is the same function of *v* across
all resets, since resets change the logarithm by a constant. The range
of *T* lies in [1/12,8] eventually. These estimates are uniform in
the allowed coefficients for this fixed row.

For clarity, for a fixed interval of indices in [0,*W*) put
*Q*(*z*) = ∑ᵢ e(2^(1+2*i*)*z*). Its square modulus integrates to at
most *W* over one period by orthogonality. With $\xi=3a_d/2$ separated
from zero and bounded, the integral of |*Q*(ξ*y*)|² over the range
is *O*(*W*). For sufficiently large |*A*| substitute *y* = *T* on each of
*O*(1+|*A*|) pieces with Jacobian bounded below by a constant times
|*A*|. For bounded |*A*| charge *W*² on the set where the absolute
logarithmic derivative is at most *W*^(−1/2), of length at most
36*W*^(−1/2). Substitution elsewhere on boundedly many monotone pieces
costs *O*(*W*^(3/2)). The discretization error for the Δ-weighted sum
is *O*(Δ(1+|*A*|)(*W*²+*W*·2^(2*W*))) = *o*(1) by bounding jumps
and integrating the absolute derivative. Thus summing progressions
as in D costs *O*(*NW*^(3/2)) for a fixed interval square. Round the
two varying block ends on D's grid of ⌈*W*^(1/8)⌉ divisions. Summing
the fixed squares over *O*(*W*^(1/4)) possibilities, applying
Cauchy–Schwarz and dividing by *Nw* gives *O*(*W*^(−1/8)) including
rounding, since *w* is comparable to *W* for fixed *M*.

As in D, expose all positions except the witness and modal copies in
a fresh block. Given the remaining positions the witness is uniform.
Their subset mean has expected absolute value at most the full block
mean modulus plus *O*(1/√*w*) by D's second moment formula. Thus even
one chosen block suffices here. The other independent factors and
the known phase have modulus at most one. The conditional means of
the phases truncated at *u* have absolute values summing to *o*(*N*)
on retained starts. This argument estimates finite averages with the
pattern held fixed. It does not condition the random law on the pattern.

The centered proof of [D §5](../Mixed/README.md#5-one-event-for-all-patterns)
uses only the deterministic cuts, their stride and the bounded phases.
Here stride ⌈(3*W*+2)/α⌉ still separates the histories, and a fixed
alphabet of size *D*₁ gives at most *D*₁ʷ label restrictions. Hence
the same summable bound holds with *W* in place of its window parameter.
Use countably many bases, dimensions, polynomial descriptions over
ℚ(*L*,*D*,*T*), rational harmonic coefficients and clocks. Intersect
with D's event, then insert any chosen restrictions. Restoring the
conditional means, tails and edges gives *o*(*N*) for all shell prefixes.
Geometric summation proves the claim on this one event.

## 4. A separate deterministic selector

Define **Harmonic86** by these changes to [EqualRate86](../Mixed/Selector.md).
Keep the same first *r* strings, natural-number codes, rejection rules,
prefix lengths, rational surrogate, permutation order and least-score
tie rule. Change only the following parts.

1. Prefix each description with a bit. Zero means the entire remaining
   string is an unmodified D description. One means a D description with
   *q* = 2, *u*₀ = *d* ∈ {1,2}, *v*₀ = 1, using the shift of §1.
   Compare integer powers to $N/H_N^d$ by exact
   rational arithmetic, allowing negative shifts. Use the same cut
   formulas even in early shells.
2. In the one branch allow also input source tag 2 after radix 2,
   period 1 and residue 0, followed by a natural *j* ∈ {1,2}. Pay
   the paired *U*ⱼ weight exactly. Keep D's endpoint grammar.
   Compute harmonic numbers by rational summation. Include **both**
   branches' test-prefix components in one potential at every step.

The zero branch still eventually covers every fixed D description.
In the one branch every required row after constant removal is encodable
by ordinary packet and harmonic inputs, individual indicator assignments,
and endpoint variables *L*, *D*, *T*. Clear coefficient denominators
and choose D's splice below the nonzero denominator at the totals.
Its value and input derivatives then agree with the polynomial there.
Every fixed string and pattern height is eventually included. No
coefficient comparison or choice of an active direction is made by
the program.

In D's surrogate argument the added inputs through *u* are exact,
and the endpoint errors remain *O*(2^(−*N*²)). Thus fixed-test phase
errors are still *o*(1), uniformly over completions. Both clocks have
the same bound on starts affected by one exposure, since *h* is fixed
throughout the shell. With *M* ≤ *K*, at most 1+3*W*/(2*w*) block
starts enter a completion. The combined component count is still at
most *r*(*r*+1)(2*K*+1)^(*w*⌊log₂*r*⌋). Thus [D selector §3](../Mixed/Selector.md#3-selection-and-proof)
bounds each centered grid sum by *O*(*K*²log(*r*+1)) times the square
root of the product of *N* and that count, which is *o*(*N*). The grid gap
*O*(*N*/*r*) and surrogate errors give every required true prefix.
This proves the needed centering for §3 and for D on the same history.

Factorial denominators through 3*N* have *O*(*N* log *N*) bits and
only fixed powers enter each new slot. Therefore [D selector §4](../Mixed/Selector.md#4-cost-from-a-cold-start)
still gives *N*^(2+o(1)) phase visits per shell with polynomial bit
cost per visit, and polynomial cold bit time and space in the numerical
query index. This is a mathematical algorithm. No implementation or
stream equality is claimed. For **EqualRate86 itself** the missing step
is a centered prefix estimate for these new tests on its actual history.
At all labels the top gap disappears on every stream. Neither this
argument nor the finite floors in [the checker](checker.py) control the
unchanged digit laws.
