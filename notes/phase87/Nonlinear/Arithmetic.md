# Freezing the derivative on a shell

[Selector comparison](README.md) · [Estimates and transfer](../../../NormalityChecker/Phase87Nonlinear.lean) · [Polynomial cases](../../../NormalityChecker/Phase87NonlinearExamples.lean) · [Blocks](../../../NormalityChecker/Phase87NonlinearBlocks.lean)

**Kernel-verified estimates.** Fix a label function λ on the positive odd integers,
a finite dimension *d*, and integer columns *c*(*i*) with every
coordinate in [−*H*, *H*]. No probability law or algorithm is required.
Write *X* for the full sum and *X*ᵤ for the inclusive truncation

~~~math
 X_u=\sum_{1\le m\le u,\ m\ \mathrm{odd}}
       \frac{2c(\lambda(m))}{m3^m}.
~~~

Use the sup norm and its induced operator norm. Let *f* have derivative
*g* on the closed box of radius *H* about zero. Suppose ‖*g*‖ ≤ *G*
there and *g* is Lipschitz with constant *T*. A second derivative
bounded by *T* suffices by the mean value inequality
(`of_second_derivative`). No lower bound on a derivative is needed.

Fix an integer *b* ≥ 2 and a signed integer *h*. Use the
[common cuts](README.md#common-schedule) with radix 3, shift *r*
and *W* = *K*. Equivalently take *a* = ⌊log₃(*bⁿ*)⌋,
*B* = 2⌊(*a* − *r*)/2⌋, *l* = *B* − 2*K* and *u* = *B* + *K*.
On starts with *N* ≤ *a* < 3*N*, *l* ≥ *N*, *u* < *E*, set

~~~math
 R=X_{N-1},\quad L=X_l,\quad U=X_u,\quad D=U-L,
 \qquad A=f(L)+g(R)D .
~~~

The slope uses only earlier shells. The intercept uses the **whole**
lower history. The main estimate in turns is

~~~math
 |h b^n (f(U)-A)|\le
 36 |h| T H^2\,3^{2K-(N-1)} .
~~~

For *r* ≥ 12 let *S* be any subset of shell starts. At each retained
*n* choose *Y*ₙ equal to *U* or *X*. Even the label function may vary
with *n*, provided all quantities for a start use the same labels.
With *e*(*z*) = exp(2πi*z*) we have

~~~math
 \frac1N\sum_{n\in S,\ n\ \mathrm{retained}}
 |e(hb^n f(Y_n))-e(hb^n A_n)|
 \le 10\pi |h|(9GH+36TH^2)3^{-K}.
~~~

This tends to zero uniformly, including empty, incomplete and complete
prefixes.

**Paper deduction.** The sum of **absolute** errors also controls finite averages
over any completions by the triangle inequality. Subtracting such a mean
at each start costs at most a second copy of the bound.

## Estimates

The [Phase 85 tail lemma](../../../NormalityChecker/Phase85Deterministic.lean)
gives ‖*X* − *X*ᵥ‖ ≤ *H*/((*v* + 1)3ᵛ) coordinatewise. Apply it at
zero to bound *X*. For finite sums majorize by the nonnegative constant
row *H* and apply the same argument to its full sum. Thus all points
belong to the box. Both *L* and *U* lie within
δ = 2*H*/3<sup>*N* − 1</sup> of *R*, by subtracting their tails from the tail at
*N* − 1. The intersection of this ball with the box is convex.

Whenever *v* ≥ *N* and *a* + *k* ≤ *v* + *r* + 1 + *j*,

~~~math
 b^n 3^k \le 3^{a+1+k}\le 9(v+1)3^{v+j}.
~~~

Here the extra factor 9 pays for both integer roundings. For the
upper cut use (*j*, *k*) = (0, *K*) and for both cuts use
(2*K*, 0). Hence *bⁿ*‖*X* − *U*‖ ≤ 9*H*/3ᴷ and
*bⁿ*‖*D*‖ ≤ 18*H* 3²ᴷ. Apply the mean value inequality to
*f* − *g*(*R*) on the intersection above, where *g*(*R*) denotes the
linear map. Its derivative norm is at most *T*δ. Multiplication by
|*h*|*bⁿ* proves the turn estimate. For *X* add the truncation error
using *G*. From 4*K* ≤ *r* < *N* we have 2*K* − (*N* − 1) ≤ −*K*.
The character is 2π-Lipschitz. There are at most 5*N* starts, since
log₃ *b* ≥ 1/2. This proves the normalized estimate.

The nearest prior argument is [LS-44 §5](../../phase85/Efficient/README.md#5-restoring-the-true-means).
Here we use a coarser shell bound without the 1/*N* saving. The
sup norm keeps dimension out of the tail constant. The derivative
bounds must use that same norm. The [linear formalization](../../../NormalityChecker/Phase85Deterministic.lean)
alone controls truncation of a linear phase.

## Polynomial checks

For the indicator of label *i* take *H* = 1 and *f*(*x*) = *x*².
The derivative is 2*x*, so *G* = *T* = 2. The exact remainder is
(*U* − *L*)((*U* − *R*) + (*L* − *R*)). For λ(1) = *i*, the first
term alone contributes 2/3 to every truncation through at least 1,
so the frozen slope is at least 4/3 from shell 1. No such bound
holds for a class absent from the history.

For *f*(*x*, *y*, *z*) = *x*² + *xy* + *z*, the derivative row is
(2*x* + *y*, *x*, 1). Take *G* = 4*H* + 1 and *T* = 4.
Writing coordinates with subscripts, direct expansion gives

~~~math
 f(U)-A =
 D_x (U_x-R_x+L_x-R_x+L_y-R_y)
 +(U_x-R_x)D_y.
~~~

The last coordinate contributes no error. Repeated rows, zero rows,
signed frequencies and vanishing directional derivatives all satisfy
the estimates. In contrast, replacing *f*(*L*) by *f*(*R*) even when
*D* = 0 leaves the difference of the squares for the scalar test.
For example take *R* = 0 and *L* = *U* = 1 in the algebraic identity.
This checks the formula only, without claiming that those are actual
series values.

## History and products

Use zero-based blocks, with first slot *m*ⱼ = *N* + 2*wj*. Read a
permutation by its inverse as in Bin. The history through a cut fixes
all blocks with *m*ⱼ at most the cut. For block *j* let *D*ⱼ be its
contribution to *D*, summing only slots with *l* < *m* ≤ *u*.
Every such slot has a complete block because *u* < *E*.
The block index is ⌊⌊(*m* − *N*)/2⌋/*w*⌋, so these slices partition
the increment. Earlier slots use the supplied past unchanged.
Put *P*ⱼ = *e*(*hbⁿg*(*R*)*D*ⱼ). Then

~~~math
 e(hb^n A)=
 \left(e(hb^n f(L))\prod_{m_j\le l}P_j\right)
 \prod_{l<m_j\le u}P_j .
~~~

The parenthesis has norm one and is fixed by the lower history.
In particular a lower straddler contributes its remaining slots
**inside** that factor. An upper straddler supplies a full permutation
but only its visible slots enter the slice. Blocks beginning after
*u* give zero slices. The Phase 86 pivot fits completely between the
cuts and is fresh. These facts hold before taking any averages.

For example, `straddler_control` takes *r* = 729, base 3 and
*n* = *N* + 750. Then *K* = 9, *w* = 3, *l* = *N* + 3 and
*u* = *N* + 30. Block 0 contributes its last slot *N* + 4 to the
known increment. Block 5 starts at the upper cut and its next slot
*N* + 32 is invisible.

**Resampling one fresh permutation.** Hold every block except one
fresh block *j* fixed. The known factor stays fixed by `known_agrees`.
The other fresh factors stay fixed because their slices use only their
own permutations and the common past. All those factors have modulus
one. Thus the modulus of the uniform permutation average of the
frozen phase equals that of *P*ⱼ alone (`resample`). For a full block,
`slice_full` identifies every coordinate with the Phase 86 block sum.
For the actual truncated nonlinear phase, `resample_error` gives the
same upper bound plus the single-start cost
2π|*h*|(9*GH* + 36*TH*²)3⁻ᴷ for *r* ≥ 12. This is a reduction to
a real-frequency average. It gives no cancellation estimate for that
average by itself.

## What the reduction leaves

**Conditional.** For a single history and fixed base,
`normal_of_frozen` needs *o*(*N*) sums of the **uncentered** frozen
characters on every retained shell prefix, for each fixed *h* ≠ 0.
The estimate above transfers this to the true characters. The
[discarded starts and shell assembly](../../../NormalityChecker/Phase85Deterministic.lean)
give vanishing Fourier means and hence normality. The premise
requires cancellation in addition to small approximation errors.
In particular neither linear normality nor an estimate for a centered
quantity on another selector supplies it. The missing inputs for a
selector are its own centered prefix theorem and restoration of its
conditional means at the actual frozen frequencies. Nothing here
identifies the four label streams.

Base `fb8d7fbefbe091c517bdfbc01f02783171a3085d`, tree
`3aa2a08fc1ebbdc80e0b34c1a493110d9ae51f19`.
Cross-model review is not independent human peer review.


## Lean evidence and replay

The namespace is `NormalityChecker.Phase87Nonlinear`.
The main module uses the Phase 85 tail and shell estimates and imports
[Phase86DetNormal](../../../NormalityChecker/Phase86DetNormal.lean).
The two companion modules depend only on the main module and its
imports. No prior theorem type changes.

| Module | Public definitions and structure | Public theorems |
| --- | --- | --- |
| Phase87Nonlinear | `BoxVec`, `partialVec`, `fullVec`, `lower`, `Bounds`, `frozen`, `cost` | `tail`, `in_box`, `cut_bounds`, `of_second_derivative`, `scaled_remainder`, `phase_error`, `cost_tendsto`, `prefix_bound`, `prefix_vanish`, `normal_of_frozen` |
| Phase87NonlinearExamples | `pr`, `square`, `squareD`, `mixed`, `quadD`, `mixedD`, `oneClass` | `squareD_apply`, `square_bounds`, `mixedD_apply`, `mixed_bounds`, `square_expansion`, `mixed_expansion`, `oneClass_bound`, `first_term`, `square_vanish`, `mixed_vanish`, `intercept_control` |
| Phase87NonlinearBlocks | `blockNo`, `agrees`, `slice`, `factorAt`, `known` | `visible`, `earlier`, `split_window`, `slice_hidden`, `known_norm`, `known_agrees`, `factor_frozen`, `fresh_pivot`, `slice_full`, `resample`, `resample_error`, `straddler_control` |

On Hail with Lean 4.36.0 and prebuilt unchanged dependencies,
all three modules passed compilation with fatal warnings and standalone
kernel replay. The audit printed 52 types and axiom reports, including
33 explicitly named theorems. It checked all 125 module declarations
(47 main, 45 blocks, 33 examples), including generated and private
names, against the allowlist `propext`, `Classical.choice`, `Quot.sound`.
This is a module audit. The combined standard output and error of the
replay below had SHA-256
`a1a7f64f5ee6cd81431ac129180e6c940af5c5f02494577a32c46fdfd0dcd283`.
Run the following in an isolated checkout
with those dependencies built. The driver reuses the declaration
traversal from the [Bin audit](../../phase86/Deterministic/audit.lean.txt).

~~~bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
mods=(Phase87Nonlinear Phase87NonlinearExamples Phase87NonlinearBlocks)
for m in "${mods[@]}"; do
  f="NormalityChecker/$m"
  sha256sum "$f.lean"
  lake env lean -j2 -DwarningAsError=true -o ".lake/build/lib/lean/$f.olean" "$f.lean"
done
python3 - <<'PY' > Audit87Arithmetic.lean
from pathlib import Path
import re
files = [Path("NormalityChecker") / ("Phase87Nonlinear" + x + ".lean")
         for x in ("", "Blocks", "Examples")]
names = ["NormalityChecker." + p.stem for p in files]
for name in names:
    print("import", name)
s = Path("notes/phase86/Deterministic/audit.lean.txt").read_text()
s = s[s.index("import Lean."):s.index("open NormalityChecker.")]
print(s[:s.index("for m in")] + "for m in [" +
      ", ".join(chr(96) + n for n in names) + "] do\n" +
      s[s.index("    let some i"):])
print("open NormalityChecker.Phase87Nonlinear")
for p in files:
    for k in re.findall(r"^(?:abbrev|def|structure|theorem) (\w+)", p.read_text(), re.M):
        print("#check NormalityChecker.Phase87Nonlinear." + k)
        print("#print axioms NormalityChecker.Phase87Nonlinear." + k)
PY
lake env lean -j2 -DwarningAsError=true --stdin < Audit87Arithmetic.lean
for m in "${mods[@]}"; do
  lake env leanchecker -v "NormalityChecker.$m"
done
~~~
