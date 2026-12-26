# Failure controls and prior work

**Paper proof · D2.** The [criterion](README.md) concerns decorrelation
at a uniform cut. It includes more than invertibility or having many
states.

## Identity and signs

* An identity transducer copies every bit. The putative parameters
  $(a,c)=(1,0)$ would divide an odd integer by two, outside the
  2-adics. The actual identity **coding** at $(c_0,m)=(0,1)$ uses
  $(a,c)=(1,-1)$, the ordinary right shift. A fair input gives a fair
  output but the pair 01 is absent. Attaching an unused state, even a
  unit updated by multiplication by 3 on every input one, repairs
  nothing. Its stationary law with independent Haar initial unit and
  fair future has $r-1$ bits of conditional unit entropy. The recomputed
  output after a flip has zero entropy given the original pair, so the
  recovery condition fails.
* For $a=1$ the inverse formula gives $d(E)=-(c_0+m d(B))/c$,
  with $d$ denoting the infinite low-first sum. At $c=1$ and default
  state $(0,1)$ the code is negation. It copies zeros through the first
  one (copying that one) and complements subsequent bits, by binary
  subtraction. Here the coding is an involution.
* For $a=-1,c=1$ the odd-step slope multiplier is an involution.
  The map $T$ itself is not, since $4\mapsto2\mapsto1$.
  Nor is the default parity coding an involution. Its low-first
  integer values send $3$ to $7$ and $7$ to $11$.
  For either sign and arbitrary fixed integer parameters,
  $M_i\in\{m,-m\}$ and
  $|C_i|\le\max(|c_0|,|m|+|c|)$ by the update. Thus the machine
  has finitely many states, also when decoding. For example at $c=1$
  and default state the all-zero input stays zero for both signs.
  All ones give $10^\infty$ for $a=1$ and $110^\infty$ for $a=-1$,
  starting from 2-adic input $-1$.

For a synchronous deterministic machine with $S$ states, at width $r$
each input word has at most $S$ possible partners. Choose $2^r>S$.
For any input, an input word of upper frequency at least $2^{-r}$
has a missing partner, contradicting the product limit. Equivalently,
for every long finite word some joint error is at least $4^{-r}$.
This refutes the uniform theorem even for fair sampled bits, in either
direction for the sign examples. Separately, for a source of zeros
edited in $o(N)$ places, windows with any input one have density zero.
At most $S$ output words over the all-zero window cannot cover the
alphabet. Even marginal normality by such edits is impossible.

For a deterministic **autonomous** finite-state transducer with fixed
initial state, one input per step and a fixed finite output word for
each state and input, constant input makes the state eventually
periodic by repetition. Concatenated output is finite if the cycle
emits nothing, otherwise eventually periodic. This allows variable
word lengths. A clock supplying site-dependent output can give a
one-state machine the indicator of powers of two, a nonperiodic row
with unbounded gaps. Fresh random bits can give fair output, and a
copying machine on a nonconstant normal input gives normal output.
None follows from a constant input to the autonomous model.

## What the unit and sampling assumptions buy

At $(c_0,m)=(0,2)$ the parity record is a zero followed by the
$(0,1)$ record. The prefix bijection fails. For a fixed delay $k$
with $m=2^k u$, $u$ odd, the first $k$ parities depend only on $c_0$.
The state after these steps on $c_0+2^k u x$ is
$T^k(c_0)+a^J u x$ where $J$ counts those odd steps. Thus forward
word laws survive. For joint tests use width $\ell+k$ of the unit
conversion, restricting the partner to its first $\ell$ positions
and the input to its last $\ell$, summing over extensions. At most
$k$ endpoint starts are lost. At $c_0=0$ either $m=0$ or $m=2^n$
forces $n$ initial zeros for every input. Uniformity over arbitrary
delays is impossible.

With no randomness the zero state offset and zero input yield zero
parities even for $a=5$. Choosing $c_0=-mX_n$ after the word forces
the same failure on fair words. Past-only bounds also fail. Draw
the *partner* i.i.d. with one-probability $1/3$ and invert to get
the sampled row. Each sampled bit given its past has one-probability
$1/3$ or $2/3$ by causal bijectivity, while the partner remains biased.

## Comparison and attribution

**External input** for historical context only. [Lagarias's annotated
bibliography](https://arxiv.org/pdf/math/0309224) describes the stopping
time work of Terras (entries 164–165), the residue-class affine maps
and Markov approach of Matthews and Watts (123–124), Wirsching's
predecessor analysis (183–186), and Bernstein and Lagarias on the
conjugacy map (23). These problems concern, among other things,
iteration statistics and inverse trees. Here the object tested is the
aligned empirical distribution of **two rows** over a block, uniformly
in a prescribed cut.

The parity vector and inverse for 3 are classical (Lagarias, Bernstein,
Bernstein–Lagarias). [Edgington, §§1–2](https://arxiv.org/pdf/1206.0553)
already gives the odd-parameter map, shift conjugacy, generalized
inverse and the special linear formula for multiplier 1. The arbitrary
unit scaling symmetry in [Editing](Editing.md) also follows immediately
from that inverse. No novelty is attributed to these formulas.

For the analytic mechanism see [B1 provenance, §§2–3](../Collatz/Core/Provenance.md),
especially the pinned plasma-ai/collatz joint_digits.tex at e501190a,
lines 151–188, 366–372, 613–630 and 705–804. We use B1's reconstruction
of its slope, flip, random-cut and concentration arguments. The same
audit records rStation collatz_301 v2 Proposition 7 on odd positive
multipliers at least 5 with order growth, for marginal parity normality
under biased independent input, and collatz_393 v1 on parity-prescribed
laws. Here the hypotheses involve two-sided conditional probabilities
in either direction and the conclusion includes observed-row product
tests. The bounded-valuation uniformity, negative signs and editing
applications above follow from the proofs here and [B2](../Collatz/Edits/README.md).
No priority claim or dependence on an unproved working-paper result
is intended.
