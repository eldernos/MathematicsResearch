# Sparse binary windows and dyadic approximation

The local argument has a kernel-verified form. At a dyadic lattice scale
$w=2^kq$, the windows centered at grid indices $(4n+1)2^k$ and
$(4n+2)2^k$ agree at every equal displacement of absolute value less than
$w$, except at their centers. Those two bits differ. The blind reconstruction
used a first mismatch followed by a common zero. Both alignments use the
same parity mechanism and propagate one approximation with the same multiplier.
[Phase 89 dispatch](../../../docs/phase89-dispatch.md) · [Blind reconstruction](../../../reviews/phase89/B-blind.md)

## Verified statements

- `valuation_add_of_abs_lt` treats both signs of a nonzero displacement
  shorter than the dyadic step. Its valuation is below the exponent
  of the step, so adding a multiple of the step preserves that valuation.
  `center_valuations` gives $k$ and $k+1$ at the centers.
  `gridBit_eq_iff` handles off-grid zeros and lattice points and gives
  agreement exactly when the displacement is nonzero.
  [Parity module](../../../NormalityChecker/Phase89SparseParity.lean)
- `binary_window_error` uses the terminating binary expansion at dyadic
  rationals. For a window of $\ell+w-1$ digits with its sole mismatch at
  digit $\ell$, the absolute difference of the fractional parts is
  $2^{-\ell}$ up to an error of at most $2^{-(\ell+w-1)}$. The proof
  uses the fractional-part recurrence and the full range of the two
  unobserved tails. With $\ell=\lceil\log_2 D\rceil+2$ and $w\ge3$, the
  main term multiplied by $D$ lies between $1/8$ and $1/4$. Its relative
  error is at most $1/4$, so the absolute scaled difference lies in
  $[3/32,5/16]$. `distance_of_binary_window` gives strict distance greater
  than $1/16$ from every integer. [Distance module](../../../NormalityChecker/Phase89SparseDistance.lean)
- `propagate_near` takes an integer witness at shift $v$ with error at
  most $2^{-T}$. At an advance $a$ with $2a\le T$, it gives an integer
  witness for $D$ times the fractional part at shift $v+a$, with error at
  most $2^{-T/2}$. For two such advances and $T\ge10$, the triangle
  inequality puts the scaled difference within $1/16$ of the difference
  of the witnesses. `not_near_of_binary_window` excludes the initial
  approximation, including equality at its threshold.
  `not_near_of_sparse_window` feeds the single-shell digit rule into
  the same argument. [Distance module](../../../NormalityChecker/Phase89SparseDistance.lean)

## Premises for the sparse construction

The shell theorem takes a real $x$, a positive integer $D$, $T\ge10$
and a shift $v$. The shell has positions $(O,O+S]$ and grid step $q>0$.
Choose a dyadic multiple $w=2^kq$ with $w\ge3$ and $\ell\le w$. The
paired shifts are $v+a$ and $v+a+w$ with $2(a+w)\le T$. The first
center satisfies

~~~math
v+a+\ell=O+(4n+1)w .
~~~

The two windows fit inside the shell when $O\le v+a$ and
$v+a+w+\ell+w-1\le O+S$. For each position $p$ in this shell the caller
supplies equality of the canonical binary digit at $p$ and
`gridBit q (p - O)`. Under these hypotheses
`not_near_of_sparse_window` excludes every integer witness at shift $v$
with error at most $2^{-T}$.

To instantiate the theorem globally, the paper argument constructs the real
with the prescribed digits, sets $T=v/d$, obtains the single-shell piece,
verifies its mesh and window bounds, and inverts the mesh threshold. In B2,
once a piece of length $L\ge T/6$ with $q\le T/512$ is available, the maximal
$w=2^kq\le L/8$ satisfies $w>L/16\ge T/96$. The multiplier cutoff gives
$T\ge1024$ and $\ell\le T/1024+2\le3T/1024<w$. If the piece has left
endpoint $A$, the first center $C$ in the class $O+w$ modulo $4w$ strictly
above $A+w$ satisfies $C\le A+5w$. The first shift $C-\ell$ is above $A$,
and the second window ends at $C+2w-1\le A+L$. When the piece lies inside the
first half of the propagation range, both shifts satisfy its advance bound.
The shell selection, mesh estimates, construction of the real, cutoff
inversion and digit statistics remain paper steps.
[B2 contract](../../../docs/phase89-dispatch.md) · [Blind reconstruction and cutoff](../../../reviews/phase89/B-blind.md)

## Comparison with Phase 88

The paper cutoff $\log_2 v<2^{27}d^2\log_2^2(2d)$ bounds the length of a
chain with successive ratios at least $R>1$ by the ceiling of
$2^{27}d^2\log_2^2(2d)/\log_2 R$. The first index is at least one and
each successive ratio contributes at least $\log_2 R$. Taking $R=d$ gives
a chain bound of order $d^2\log d$. The Phase 88 spread proof gives
$m=O(d^2\log d)$, $\log R_d=O(\log d)$, and $\log U_d=O(d\log d)$ for its
common-fibre inputs. Its parameters use $R=2m(m+2)/(\sigma\theta)$ and
$U_d=10R(1+w_0+v_0+K)t_0^{-10}$ with the rounding margins in that proof.
These orders leave leading constants and exact cutoffs to be compared.
The sparse estimate comes from a global index ceiling for one constructed
binary orbit. The common-fibre proof uses an exponential identity of the
unchanged constants and an interpolation argument for tuples. GF-626 packs
a chain exclusion into a bound on logarithmic waiting costs and its
sharpness control varies the orbit with the parameters.
[Phase 88 spread](../../phase88/Interpolation/Spread.md) · [GF-626 packing](../../phase88/Interpolation/Packing.md) · [Common fibre](../../phase88/Radices/SharedFibre.md)

## Controls and replay

The Lean controls cover the unit dyadic step, a negative lattice
displacement, a further mismatch at the excluded endpoint of the open
window, and an application of the full shell theorem at $x=1/8$.
Removing the parity defect gives the periodic orbit of $1/7$. Its
windows at lag 3 agree at every offset, and multiplier 7 gives an exact
integer witness at every shift. [Controls module](../../../NormalityChecker/Phase89SparseControls.lean)

The detached Hail checkout used source base
`e9815ea1e84d1c702a351189ddd61b9458d14767`, tree
`5af37d5c4fe490bc7d1a331a036c770182f43085`, and a private
`cp -a --reflink=auto` copy of the Phase 88 cache at
`dee9ec83eaf8a94b8ee0ffadf6d4b7f05d3ee9cb`. The dependency files and prior
Lean sources match at these pins. The toolchain was Lean 4.36.0 at
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and mathlib at
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Run from an isolated Hail checkout with those dependencies and all three
sources.

~~~sh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
modules=(Phase89SparseParity Phase89SparseDistance Phase89SparseControls)
for m in "${modules[@]}"; do
  lake env lean -DwarningAsError=true \
    -o ".lake/build/lib/lean/NormalityChecker/$m.olean" "NormalityChecker/$m.lean"
done
{
  printf '%s\n' 'import NormalityChecker.Phase89SparseControls' \
    'open NormalityChecker.Phase89Sparse' '#check @gridBit' '#check @binaryDigit'
  for m in "${modules[@]}"; do
    sed -nE 's/^theorem ([A-Za-z0-9_]+).*/#check @\1\n#print axioms \1/p' \
      "NormalityChecker/$m.lean"
  done
} > Types.lean
lake env lean -DwarningAsError=true Types.lean > Types.log
for m in "${modules[@]}"; do
  lake env leanchecker -v "NormalityChecker.$m"
done
sha256sum Types.log NormalityChecker/Phase89Sparse*.lean
~~~

All three modules compiled with fatal warnings and replayed with
`leanchecker -v`. The type audit printed 14 types and checked the 12
public theorems, including the four controls. The only axioms reported
were `propext`, `Classical.choice` and `Quot.sound`. Peak resident memory
was under 1.9 GB per compilation and 3.2 GB per kernel replay. The type
audit SHA-256 was
`914acfbc8ad679238ea31e021dda8c438886140f0673a91870706492f01240d3`.

| Lean source | SHA-256 |
| --- | --- |
| Parity | `a0dde16099011c71719538b00816d6ed0be77ab95b1e37d32fcb8ed641d8ee5a` |
| Distance | `8d16ef16a0c6a41c2e162ab8f65f8b8d4ec6f40ac10fdfbdc6c21e6f8102ca92` |
| Controls | `7fa60f6eaed93c6dd1b64f37155aba7783aa8d2831738d007d996c028735f628` |

On Hail, Python 3.14.4 replayed the supplied sparse checker and the
repository's exact finite certificate checker in separate clean scratch
directories. For each checker, `python3 -I -B` and `python3 -I -B -O`
both exited successfully and produced byte-identical copies of the
expected output. Their output hashes were respectively
`330e56abde9a710620acfafd011a74888dad1ae7d6f64fa934fceb49d33b1a8d` and
`9b1bbfec053cc0775801c90ac7e4bc0386b52fbe96e3cb1d49480eb68044eefb`.
The exact certificate replay also checked the expected rejection reasons
for corrupted inputs. [Supplied fixture record](../Results.md) · [Repository checker](../Certificates/checker.py)
