# Evidence and replay

Dispatch 17e083832c2c20e5dfa7fa2a28b810eeb9a65f41,
tree d2fc5f89bde019bede0769082a802c6ec604016c. The Phase 85
receipt 5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f is an ancestor
with tree 83fe7f25810982413cf88dd1470a807611fa74b1. The
[interface](Interface.md) was pinned in 93991bc1f8f3a5b1a1dee5ca1908abdb62748fa6,
the [Lean file](../../../NormalityChecker/Phase86EqualRate.lean)
in 8a8a46beb4b799e81244cacd2474e088ce0a2e50 and the
[paper argument](README.md) and [selector](Selector.md) first in
23b7840b033724f1917cd2b542a08792df87d4ee.

## Finite comparison in Lean

**Kernel-verified finite lemmas.** The standalone file elaborated
on Hail with Lean 4.36.0 using an isolated copy of the existing
build. From the repository root in a prepared Hail copy run

~~~sh
export PATH="$HOME/.elan/bin:$PATH"
lake env lean NormalityChecker/Phase86EqualRate.lean
cp NormalityChecker/Phase86EqualRate.lean D86Audit.lean
echo "#print axioms NormalityChecker.Phase86EqualRate.freeze_prefactor" >> D86Audit.lean
echo "#print axioms NormalityChecker.Phase86EqualRate.opposite_pair" >> D86Audit.lean
lake env lean D86Audit.lean
~~~

Both reports contained exactly propext, Classical.choice and Quot.sound.
The first lemma, using unit_power_gap and inverse_power_gap, proves for
integer $s\ge0$, $0<N\le m\le x$ and $|m^sR-c|\le D/N$ that

~~~math
|N^s R-c(N/x)^s|\le D/N+|c|s(x-m)/N .
~~~

The second identifies the order-two residual of the opposing pair.
These are local comparisons. The expansion hypothesis, summation,
mesh, almost-sure theorem and selector correctness are paper arguments.
No claim of an integrated build or verification receipt is made here.

## Finite certificate

Run on Hail from this directory with Bash. Python 3.14.4 passed both
commands byte for byte against the [saved output](expected_output.txt).
The [checker](checker.py) uses explicit exceptions in both modes.

~~~sh
set -o pipefail
python3 -B checker.py | diff -u expected_output.txt -
python3 -B -O checker.py | diff -u expected_output.txt -
sha256sum checker.py expected_output.txt
~~~

~~~text
43cba5fd89eed9c6871bd45cd675f19989fd03c278c76a317a37b521cbbb727d  checker.py
5d2693aed9253174d665a36b91a761c06a7d079db7f56d8a2d329dccde6ffd5f  expected_output.txt
~~~

* With $N=81$ and **artificial** $K=6,w=2$, 4,168 retained
  observations cover $(q,b)=(2,2),(2,3),(5,2)$, orders
  $1,2,3,1/2$ and $M=1,2$. Check parity, block containment and
  exposure. With the actual $r=216$, $q=b=2$, $s=2$ and
  $M=6$, $n=2N+684$ has 27 block starts in $(l,u]$.
* At five shell sizes and six offsets, 180 exact comparisons check
  the freezing bound for packets, pure powers and the opposing pair.
  For $R=1/m-1/(m+1)$ the test verifies both $mR=1/(m+1)$ and
  $m^2R-1=-1/(m+1)$. Thus simply retaining the old first-order
  frequency gap would fail.
* A separate small tree uses the same artificial widths with all
  labels before 81 zero, identity permutations through the block at
  137, and both permutations at each of 141, 145, 149, 153 and 157.
  On this tree the two order-two observations at $n=163,167$ have
  cuts $(138,156),(142,160)$, so the first block is known at the
  second lower cut. Use the tag 0 rational weights
  $2^{-m}/(m(m+1)),2^{-m}A_3(m),3^{-m}/m$ for $x,y,z$
  respectively, with columns $v,1-v,v$, taking $v=(0,1),(1,0),(1,1)$.
  Test $x+y^2+z$. For the two nonconstant patterns the error in
  turns after retaining the full intercept and only the first
  increment is bounded by

~~~math
2^n\left(\frac{6}{2^l(l+1)^3}+\frac1{2\cdot3^l(l+1)}\right).
~~~

Indeed $0\le y\le3/2$, the cubic-order tail is at most
$(3/2)2^{-l}/(l+1)^3$, and the radix-three bound sums all integers.
Omitting the intercept fails this **unwrapped** error test in every
enumerated case. The all-label control is constant across completions.
The actual rational phase rule at grid denominator 256 uses Taylor
degree 24. For both nonempty prefixes and all three patterns the
local centered forecasts coincide with full-leaf grouping at all
63 nodes, giving 378 comparisons. The greedy decisions are
$0,0,1,0,1$ with 0 denoting the identity. This tree selects only the
specified tests and observations. It neither computes a production
label nor tests the whole enumeration, and it supplies no asymptotic
digit evidence. Cross-model review is not independent human peer review.
