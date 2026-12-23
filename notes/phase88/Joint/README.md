# One stream for a value, its square and its cube

**Kernel-verified.** The terminating [selector](../../../NormalityChecker/Phase88JointBin.lean) `jointLabels` gives a function λ on positive odd indices. Let $S$ be the positive odd indices $m$ with $\lambda(m)=0$. Define

$$
X=\sum_{m\in S}\frac{2}{m3^m},
\qquad E(t)=\exp(2\pi i t).
$$

We have $X\ge 2/3$. For **every** integer base $b\ge2$ and every nonzero integer triple $(c,d,e)$,

$$
\lim_{M\to\infty}\frac1M\sum_{n=0}^{M-1}
 E\left(b^n(cX+dX^2+eX^3)\right)=0.
$$

In particular this includes the pair $(X,X^2)$ and both its axes. Each nontrivial integer combination of the three coordinates is absolutely normal. For example $X^2-X$ has every overlapping binary word of length $k$ with frequency $2^{-k}$. The same history supplies all coefficients, bases and degrees. The [assembly](../../../NormalityChecker/Phase88JointNormal.lean) gives these exact types in `NormalityChecker.Phase88Joint`.

~~~lean
theorem joint_fourier (b : ℕ) (hb : 2 ≤ b) (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ((c : ℝ)*X + (d : ℝ)*X^2)))) atTop (𝓝 0)

theorem triple_fourier (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ((c : ℝ)*X + (d : ℝ)*X^2 + (e : ℝ)*X^3))))
      atTop (𝓝 0)

theorem cubic_normal (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
    NormalIn b ((c : ℝ)*X + (d : ℝ)*X^2 + (e : ℝ)*X^3)
~~~

**Scope of the conversion.** The three modules here prove the mixed Fourier limits and the one-dimensional word laws, including `linear_normal`, `square_normal` and `cube_normal`. The separate multidimensional Weyl implication takes vanishing averages for all nonzero integer vectors to limiting volume for every half-open box of fractional parts. Applied to the pair or triple, the character is unchanged by taking fractional parts. For simultaneous words with lengths $k_i$ and values $v_i$, use the product of intervals $[v_i/b^{k_i},(v_i+1)/b^{k_i})$, giving frequency $b^{-\sum_i k_i}$. The [assembly](Assembly.md) verifies this deduction in Lean. Before shell 216 the label menu is a singleton. Thus all odd slots below $3^{216}$ go into the sum and the omitted tail is at most $9/(4\cdot3^{216}3^{3^{216}})$. See the [type review](../../../reviews/phase88/AE-types.md). An extremely long shared prefix with ln 2 cannot transfer the limiting frequencies.

[LS-44](../../phase85/Efficient/README.md) already gives stronger rational-image conclusions on paper for a different program. [Phase 85 Mixed](../../phase85/Mixed/README.md) uses shared labels across several sources. [Bin](../../phase86/Deterministic/README.md) and [SquareBin](../../phase87/Nonlinear/Square.md) formally handle linear patterns and a square respectively. This proof adapts SquareBin's score, history and prefix argument to a single cubic menu. No equality with any earlier selector is assumed. No claim follows for the full logarithm, any unchanged benchmark or polynomial running time.

## Exact choices and prefix budget

In shell $r\ge0$ let $N=3^r$, $K=\max(3,\lfloor\sqrt[3]r\rfloor)$, $w=\lfloor K/3\rfloor$, $q=\lfloor N/w\rfloor$ and $R=3N-2(N\bmod w)$. Write each odd slot as $m=N+2(wj+t)$, $0\le t<w$. For $j<q$ a permutation of labels onto slots gives λ by its inverse. At the remainder use $t$. Start with the zero function, preserve all $m<N$ and take identity permutations at width one. The label for $m$ uses the state after shell $\lfloor\log_3 m\rfloor$. Later states preserve it by `jointStable`. The [series identity and first term](../../../NormalityChecker/Phase88JointResidual.lean) use `X_series` and `X_lower`. The absolute tail after index $u$ is bounded by $1/((u+1)3^u)$ from [value_tail](../../../NormalityChecker/Phase85Deterministic.lean), so rational partial sums also compute $X$.

Every shell scores $2\le b\le K+1$, $-K\le c,d,e\le K$, grid endpoints $M=j(1+\lfloor N/K\rfloor)$ with $0\le j\le6K$, and bins $0\le i<K$. Use $s=\lfloor\log_3(b^n)\rfloor$ by integer arithmetic, $B=2\lfloor(s-r)/2\rfloor$, $L=B-2K$, $u=B+K$. Retain $0\le n<M$ with $N\le s<3N$, $L\ge N$ and $u<R$. For $\kappa=\lfloor(B-N)/2\rfloor$ take the pivot $p=\lfloor(\kappa+w-K)/w\rfloor$. Its whole block lies in $(L,B]$ by [geometry](../../../NormalityChecker/Phase86DetBin.lean).

Let $U_y$ sum the class-zero terms through $u$ inclusive on path $y$, including all earlier shells. Put $P(z)=cz+dz^2+ez^3$. For each start, $f_i(y)$ indicates $\lfloor K\{b^nP(U_y)\}\rfloor=i$, including for negative turns. The rational score sums

$$
f_i(y)-\frac1{w!}\sum_a f_i(y[p\gets a])
$$

over the retained starts. A replacement keeps even the later blocks fixed. The all-zero triple contributes zero by `zero_score`. Its actual character has mean tending to **one** by `zero_pair`, so it is excluded from the conclusion.

The [tree](../../../NormalityChecker/Phase86DetTree.lean) reveals blocks in increasing order. Each child has potential equal to the sum over tests of squares of the uniform completion averages of their scores. Minimize it, breaking ties by the lexicographically first inverse list. The tree recurses on the number of hidden blocks and the state on the shell number. The first disclosure at width above one entails $(w!)^{q-1}$ completions per child per test in the direct algorithm. All grid multiplicities count, even when retained sets coincide. The test count is $T=K^2(2K+1)^3(6K+1)$. For $K\ge20$, $w\ge3$ and comparison with [Bin's budget](../../../NormalityChecker/Phase86DetGrid.lean) gives $T(16K)^2 K^4\le N$.

While the pivot is hidden the forecast of that start is zero by averaging. Once the pivot is exposed, a block beginning beyond $u$ has no effect. Thus a disclosure at first slot $m$ affects only starts with $L<m\le u$, at most $8K$ by Bin's incidence estimate. The upper straddler uses a full permutation with only visible slots read. Each forecast for one start lies in $[-1,1]$, so the total forecast changes by at most $16K$. The average child square adds at most $(16K)^2$ to the parent square. From zero root potential, minimization bounds each selected score square by $qT(16K)^2$, hence its modulus by $N/K^2$. Weight bins by $E(i/K)$ to obtain $g(y)$ with error at most $2\pi/K$ per turn. The centered sum of $g$ at each tested endpoint has modulus at most $N/K$ by `jointSynthesis`.

## Why the mean is small

Write $x$ for the chosen path, $y=x[p\gets a]$ for any pivot replacement, and $V$ for the common sum through $L$. The selected labels through $u$ already agree with the final stream. Since $s+K\le u+r+1$ and $u\ge N$, the [tail estimates](../../../NormalityChecker/Phase88JointResidual.lean) give

$$
b^n|X-U_x|\le 9/3^K,\qquad
|U_y-V|\le 2/3^L,\qquad |U_y-X|\le3/3^L.
$$

For the middle bound, compare both truncations to the same infinite extension of the replacement. The last bound adds the actual tail after $L$. These estimates require no control of unresolved future choices. For $r\ge12$, $4K\le r$ and $L\ge3^r\ge2r+1$ give $s+1+K\le2L$. Hence $b^n(U_y-X)^2\le9/3^K$.

For the quadratic row $e=0$, `lower_remainder` independently verifies the lower-cut tangent $P(V)+(c+2dV)(U_y-V)$ with scaled error at most $9|d|/3^K$. Also `lower_separated` gives eventual $|c+2dV|\ge |c+2dX|/2$ over all retained starts once nonvanishing is proved below. Pointwise separation alone would still leave a varying frequency in the mesh sum.

Instead use one fixed real derivative $D=c+2dX+3eX^2$ in the proof, common to every start and replacement. No real input enters the selector. The tangent phase is

$$
F(y)=E\left(b^n(-dX^2-2eX^3+D U_y)\right).
$$

The remainder in $P(U_y)$ is exactly $(d+e(U_y+2X))(U_y-X)^2$. Its coefficient has modulus at most $A=|d|+|e|(3+3|X|)$. With $C(t)=18\pi|t|/3^K$, comparison at $x$ with the true character costs $C(D)$, and comparison of $F$ with $g$ at each replacement costs $C(A)+2\pi/K$. This includes $x$ itself. The true character therefore differs from the centered bin approximation by at most

$$
M_n+\ell_r,\qquad \ell_r=C(D)+2(C(A)+2\pi/K),
$$

where $M_n$ bounds the modulus of the replacement mean of $F$. Simply dropping this mean would invalidate the proof.

Set $\alpha=\log_3 b$. On $N\le\alpha n<3N$ charge one when $\alpha n<N+r+2K+1$. Otherwise take

$$
M_n=\left|\frac1w\sum_{t<w} E\left(\frac{2D b^n}{m_t3^{m_t}}\right)\right|,
\qquad m_t=N+2(wp+t).
$$

Indeed the [tangent mean](../../../NormalityChecker/Phase87SquareMean.lean) factors out the full fixed part, leaving just the uniform slot of label zero. The [real mesh estimate](../../../NormalityChecker/Phase87SquareMesh.lean) `real_total_le` applies whenever $1\le |D|$ and $|D|9^K\le\sqrt N$. It bounds the sum of $M_n$ by

$$
(7000+5\sqrt{45(1700+450\alpha)/\alpha})N K^{-1/8}
 +(r+2K+1)/\alpha+1.
$$

For fixed $b$ this is $o(N)$ uniformly on every fixed $1\le|D|\le H$, since the upper condition holds eventually throughout. At most $5N$ starts contribute. Rounding down any endpoint through $6N$ to the grid adds at most $2N/K$ for true unit characters. Thus the retained sum has modulus at most $\sum_n M_n+(5\ell_r+3/K)N$. [Discarded starts](../../../NormalityChecker/Phase85Deterministic.lean) add $o(N)$ and $\alpha\ge1/2$ covers every shell prefix. The [shell assembly](../../../NormalityChecker/Phase83ShellAssembly.lean) gives the full Cesàro limit, first for $|D|\ge1$.

## Removing the derivative hypothesis

1. For $(c,0,0)$ with $c\ne0$ the bound holds immediately. [Weyl sufficiency](../../../NormalityChecker/Correlations.lean) yields normality of $X$ in every base, hence [irrationality](../../../NormalityChecker/Phase76Adversary.lean). A zero quadratic slope with $d\ne0$ would give $X=-c/(2d)$.
2. Even a tiny nonzero derivative suffices. On $\delta\le |D|\le H$ choose one $k$ with $b^k\delta\ge1$. Multiply **all** coefficients by $b^k$. These integer rows are eventually tested and their slopes lie in the absolute range $[1,b^kH]$. The scaled character at $n$ is the original character at $n+k$. The boundary sums change the average by at most $2k/M$ for $M>0$, as in [Dilation](../../../NormalityChecker/Dilation.lean). The bound is uniform for the mesh on this stratum. Inclusion and the other error bounds are asserted for each fixed row, with no uniformity over unbounded coefficients.
3. This proves `joint_fourier`. Apply it also to every nonzero integer multiple of each nonzero pair. Weyl gives absolute normality and hence irrationality of $cX+dX^2$. If $e\ne0$, a zero cubic derivative would give $(2d)X+(3e)X^2=-c$, contradicting this stronger conclusion. Irrationality of $X$ alone would be insufficient. The same shift argument gives `triple_fourier` and integer multiples give `cubic_normal`.

There is no external arithmetic hypothesis. A pair of equal coordinates can have normal marginals while the character $(1,-1)$ stays identically one. Thus marginal control cannot replace the mixed rows. This is a counterexample to the inference and says nothing adverse about a particular earlier selector. The next test for degree four would add fourth powers to the menu and bound the quartic remainder by a constant times the squared displacement for every pivot replacement on the new stream. The present menu stops at degree three.

## Finite controls and replay

**Finite certificate.** The [checker](checker.py) compares integer residues with independent fraction arithmetic and inverse permutations. It reproduces production width-one starts and a signed bin. To exercise genuine choices it separately uses $r=2$, $N=9$, **overrides** $K=4,w=2$ and keeps all other formulas. It evaluates all 291,600 tests on all 16 paths. Nine starts across bases cut a block after its first slot. The two axes alone choose $(0,0,1,1)$ while the pair and full menus both choose $(0,0,0,1)$, where one denotes a swap. At the third disclosure the pair costs are $4882$ and $19891/4$, versus $3339/4$ and $3109/4$ for the axes. Uniform duplication doubles the potential without changing its minimizer. Dropping earlier terms changes 216 of 288 path/start bins for $(1,-1,0)$. The negative run deliberately omits those terms and must fail the inclusive-sum comparison. Other controls cover inverse-list ties at width three, diagonal versus product grids, and the vanishing derivative of $-4z+3z^2$ at $2/3$ with both nearby signs. These measurements establish no limiting or production path claim. Cross-model review is not independent human peer review.

On Hail, from the checkout root, compare [expected bytes](expected_output.txt) with both modes. Each normal run exited 0 and each deliberately broken run exited 1.

~~~bash
set -euo pipefail
src=$PWD/notes/phase88/Joint
cd "$(mktemp -d)"
for mode in normal optimized; do
  flags=(-I -B)
  if [[ $mode == optimized ]]; then flags+=(-O); fi
  python3 "${flags[@]}" "$src/checker.py" > "$mode"
  cmp "$mode" "$src/expected_output.txt"
  if python3 "${flags[@]}" "$src/checker.py" --omit-history > "$mode.bad" 2>&1; then
    exit 1
  else
    test "$?" = 1
  fi
  grep -Fx 'ValueError: inclusive sum or inverse slots' "$mode.bad"
done
sha256sum "$src/checker.py" "$src/expected_output.txt" normal optimized
~~~

SHA-256 with LF endings is `7ca93e11dda8333cca6285910271a4da5d0a2cb4082e0cf7b840a513488c7d9c` for the checker and `a374d500fa0fb31823eb33c29d459bb398ecadec28353ea528ced77bcdbfcb83` for both outputs.

**Kernel replay.** The isolated Hail checkout used dispatch `bfd69d2580c3eaf79b5a867c2144812a8d22ba29` with a private copy of built dependencies and Lean 4.36.0. Run the following from the root with those dependencies available.

~~~bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=2
for m in Bin Residual Normal; do
  f=NormalityChecker/Phase88Joint$m
  sha256sum "$f.lean"
  lake env lean -j2 -DwarningAsError=true -o ".lake/build/lib/lean/$f.olean" "$f.lean"
done
lake env lean -j2 -DwarningAsError=true --stdin <<'LEAN'
import NormalityChecker.Phase88JointNormal
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase88JointBin,
            `NormalityChecker.Phase88JointResidual,
            `NormalityChecker.Phase88JointNormal] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase88Joint
#check X_series
#check X_pos
#check linear_fourier
#check X_irrational
#check lower_separated
#check joint_fourier
#check quadratic_irrational
#check triple_fourier
#check cubic_normal
#print axioms jointLabels
#print axioms joint_fourier
#print axioms triple_fourier
#print axioms cubic_normal
#eval (jointLabels 1, jointLabels 3, jointLabels 7)
#eval Phase86Det.starts 2 3 28 |>.sort (· ≤ ·)
#eval jointTurn 0 3 0 (-1) 1 0 jointLabels
#eval Phase86Det.bin 2 (jointTurn 2 3 20 (-1) 1 (-1) jointLabels)
#eval jointTotal 2 3 28 (-1) 1 (-1) (jointState 2) 0 (path 2)
LEAN
for m in Bin Residual Normal; do
  lake env leanchecker -v "NormalityChecker.Phase88Joint$m"
done
~~~

The replay exited 0 with fatal warnings, 120 declarations checked including generated names and three successful independent module replays. The combined output below has SHA-256 `266f67de27688c50e3942e3cb51f371ab32c2381f3496b4b463158e5153dd901` with LF endings.

~~~text
51f99df4150213b8c683def98f3ca6421c3117d1a8c1a7f1be6c528856af778f  NormalityChecker/Phase88JointBin.lean
0bf441330e5c3ccfff41b7d49301c25eb431192f82e1b10d17af8b4833c2adf1  NormalityChecker/Phase88JointResidual.lean
66fd283c0fbbdf5a8c3eb08aca69f7f530fd4a2010c1f66ca83ec89bf9291404  NormalityChecker/Phase88JointNormal.lean
Checked 63 declarations in NormalityChecker.Phase88JointBin.
Checked 30 declarations in NormalityChecker.Phase88JointResidual.
Checked 27 declarations in NormalityChecker.Phase88JointNormal.
NormalityChecker.Phase88Joint.X_series : X = ∑' (m : ℕ), if m % 2 = 1 ∧ jointLabels m = 0 then 2 / (↑m * 3 ^ m) else 0
NormalityChecker.Phase88Joint.X_pos : 0 < X
NormalityChecker.Phase88Joint.linear_fourier (b : ℕ) (hb : 2 ≤ b) (c : ℤ) (hc : c ≠ 0) :
  Filter.Tendsto (mean (full b c 0 0)) Filter.atTop (nhds 0)
NormalityChecker.Phase88Joint.X_irrational : Irrational X
NormalityChecker.Phase88Joint.lower_separated (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
  ∀ᶠ (r : ℕ) in Filter.atTop,
    ∀ (b M n : ℕ), n ∈ Phase86Det.starts r b M → |Phase88Joint.slope c d 0| / 2 ≤ |↑c + 2 * ↑d * headSum r b n|
NormalityChecker.Phase88Joint.joint_fourier (b : ℕ) (hb : 2 ≤ b) (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
  Filter.Tendsto (mean fun n => phase (↑b ^ n * (↑c * X + ↑d * X ^ 2))) Filter.atTop (nhds 0)
NormalityChecker.Phase88Joint.quadratic_irrational (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) : Irrational (↑c * X + ↑d * X ^ 2)
NormalityChecker.Phase88Joint.triple_fourier (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
  Filter.Tendsto (mean fun n => phase (↑b ^ n * (↑c * X + ↑d * X ^ 2 + ↑e * X ^ 3))) Filter.atTop (nhds 0)
NormalityChecker.Phase88Joint.cubic_normal (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
  NormalIn b (↑c * X + ↑d * X ^ 2 + ↑e * X ^ 3)
'NormalityChecker.Phase88Joint.jointLabels' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.joint_fourier' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.triple_fourier' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.cubic_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
(0, 0, 0)
[18, 19, 20, 21, 22, 23, 24, 25]
-1400 / 6561
2
0
replaying NormalityChecker.Phase88JointBin
replaying NormalityChecker.Phase88JointResidual
replaying NormalityChecker.Phase88JointNormal
~~~
