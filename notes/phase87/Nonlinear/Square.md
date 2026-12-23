# A deterministic square on one stream

**Kernel-verified.** The algorithm SquareBin below computes a function λ on the positive odd integers. Let *X* be the class-zero sum

$$
X=\sum_{m\ge1,\ m\ {\rm odd},\ \lambda(m)=0}\frac{2}{m3^m}.
$$

Then **the square of X is absolutely normal**. For each integer *b* ≥ 2, each length *k* ≥ 1 and each word of that length in base *b*, its overlapping frequency in *X*² tends to $b^{-k}$. All bases use the same λ. Absolute convergence and computability of *X* follow from the tail bound below. The [Lean source](../../../NormalityChecker/Phase87SquareNormal.lean) proves the following exact type in `NormalityChecker.Phase87Square`, with a separate specialization `ternary_square`.

```lean
theorem square_normal (b : ℕ) (hb : 2 ≤ b) :
    NormalIn b ((value sqLabels (singleLabel 0)) ^ 2)
```

The [Phase 85 efficient selector](../../phase85/Efficient/README.md) already treats nonlinear functions on paper. [Phase 86 Bin](../../phase86/Deterministic/README.md) verifies linear tests in Lean. SquareBin reuses Bin's schedule and finite tree but changes the test family and recomputes the entire history. There is no claim that these selectors coincide. The proof never uses normality of *X* to infer normality of its square.

## The algorithm and its score

At shell *r* ≥ 0 put $N=3^r$, $K=\max(3,\lfloor\sqrt[3]r\rfloor)$, $w=\lfloor K/3\rfloor$, $q=\lfloor N/w\rfloor$ and $E=3N-2(N\bmod w)$. At $m=N+2k$, $0\le k<N$, divide *k* by *w* to get block *j* and slot *t*. Each full block has a permutation sending labels to slots. Read its inverse at *t*. For the unfinished last block use *t* itself. Preserve all indices below *N* and take the identity path when *w* = 1. State zero is identically zero. The recursion through shell $\lfloor\log_3 m\rfloor$ defines `sqLabels`, and `sqStable` proves that all further steps preserve this value. In particular λ(1) = 0. **Paper proof.** Every fixed label occurs infinitely often, since eventually the first complete block in each shell exists and its width exceeds that label. Indeed $w\to\infty$ and eventually $w\le r<N$. Thus class zero and its complement are both infinite.

For every $2\le b\le K+1$, integer $-K\le h\le K$, $0\le j\le6K$ and $0\le i<K$, score the following test. Use $s=\lfloor\log_3(b^n)\rfloor$ by integer arithmetic, $B=2\lfloor(s-r)/2\rfloor$ on the shell and $L=B-2K$, $u=B+K$. Retain starts

$$
0\le n<j(1+\lfloor N/K\rfloor),\qquad
N\le s<3N,\qquad N\le L,\qquad u<E.
$$

Let $U_y$ sum the class-zero terms **through u inclusive** on path *y*, with earlier labels included. Score the indicator $f_i(y)$ that $h b^n U_y^2$ falls in bin *i*, taking the floor of *K* times its fractional part. This is exact rational arithmetic including for negative *h*. For $\kappa=\lfloor(B-N)/2\rfloor$ take the pivot $p=\lfloor(\kappa+w-K)/w\rfloor$. Its complete block lies in $(L,B]$ by Bin's `geometry`. The score is the sum over retained *n* of

$$
f_i(y)-\frac1{w!}\sum_a f_i(y[p\gets a]).
$$

Resample only the pivot, holding even the later blocks fixed. Reveal blocks in order, minimizing the sum of squares of the uniform completion averages of the scores at each child. Take the first minimizing inverse-permutation list in lexicographic order. [Bin's tree](../../../NormalityChecker/Phase86DetTree.lean) implements the recursion and tie rule. The call decreases the number of hidden blocks. The history recursion decreases the number of shells. No estimate on real numbers enters a choice.

**Cost and inclusion.** The test count is $T=K^2(2K+1)(6K+1)$. Every fixed signed frequency and base is included for all sufficiently large *r*, uniformly over bins and grid points. In the direct tree, evaluating a candidate for the first disclosure averages over $(w!)^{q-1}$ completions for each test when $q\ge1$ and $w>1$. This is a terminating construction without a polynomial time claim. The finite energy budget uses only $T(16K)^2 K^4\le N$ for $K\ge20$, by comparison with the larger Bin family.

**Centered bound.** Finite averaging makes each start’s forecast zero while its pivot is hidden. A block beginning beyond *u* changes neither observation in the subtraction. Thus a disclosure with first slot *m* can affect only starts with $L<m\le u$. Bin's incidence lemma bounds the number of such starts by $8K$ including repeated clock ticks. Lower straddlers stay fixed during pivot resampling. Upper straddlers use a full permutation, with only visible slots read. Each forecast for a start is in $[-1,1]$, so a score forecast changes by at most $16K$. Averaging its square over children adds at most $(16K)^2$ to the parent square. The minimizing child does at least as well for the sum of squares, and the root is zero. Each final score therefore has square at most $qT(16K)^2$, giving absolute value at most $N/K^2$.

Write $e(t)=\exp(2\pi i t)$. Weight bin *i* by $e(i/K)$ and write $g(y)$ for the resulting approximation at one start. Its error from $e(hb^nU_y^2)$ is at most $2\pi/K$. For $K\ge20$ the sum of $g(y)-\mathbb E_a g(y[p\gets a])$ on the chosen path has modulus at most $N/K$ at every tested grid point by summing the score bounds.

## Restoring the mean without a derivative oracle

Fix a base *b* ≥ 2 and a nonzero integer *h*. In each shell write *x* for the selected path. In the proof alone, set $D=2hX$. The first term is $2/3$ and all others are nonnegative, so $|D|\ge4/3$. Use this **one real frequency** throughout, even at the resampled paths. For $y=x[p\gets a]$ put

$$
F(y)=e(-h b^n X^2+D b^n U_y).
$$

The stream is defined independently of this comparison. No approximation of the final value is an input to the algorithm.

1. For any labelling the absolute tail after *v* is at most $1/((v+1)3^v)$ by the geometric series. The selected labels agree with the final labels through *u*. Since $s+K\le u+r+1$ and $u\ge N$, we have $b^n|X-U_x|\le 9/3^K$.
2. Every replacement agrees with the final stream through *L*. Compare $U_y$ with its own infinite sum (using the path view beyond the cut), then with its sum through *L*, then with *X*. The three tails give $|U_y-X|\le3/3^L$. For $r\ge12$, $4K\le r$, $L\ge3^r\ge2r+1$ and $s+1+K\le2L$. Hence $b^n(U_y-X)^2\le9/3^K$. This includes *x* itself. The difference of the two phase arguments is exactly $h b^n(U_y-X)^2$.
3. Define $C(d)=18\pi |d|/3^K$. Then $|e(hb^n X^2)-F(x)|\le C(D)$ and $|F(y)-g(y)|\le C(h)+2\pi/K$. These inequalities hold before summing over any prefix.

At a pivot, λ = 0 occurs in exactly one slot. Subtracting two path sums cancels everything outside the block, including the past and both straddlers. If $m_t=N+2(wp+t)$, then the only variable summand is $2/(m_{a(0)}3^{m_{a(0)}})$. The image of zero is uniform, since composing with a transposition interchanges any two input positions. Thus the modulus of the replacement mean of *F* is

$$
\left|\frac1w\sum_{t<w}e\left(\frac{2D b^n}{m_t3^{m_t}}\right)\right|.
$$

Put $\alpha=\log_3 b$. On shell starts $N\le\alpha n<3N$ use this quantity as $M_n$ when $\alpha n\ge N+r+2K+1$, and use 1 otherwise. Bin's slot reversal begins at $\kappa+1-(wp+w)$ and ends before *K*. The exact clock identity $3^{\alpha n}=b^n$ identifies the safe sum with the [Phase 83 block mean](../../../NormalityChecker/Phase83ShellAssembly.lean). Its moving-window and denominator estimates already take real frequencies. The new shell proof replaces the use of integrality by $|D|\ge1$ in both numerical bounds. For fixed *D*, eventually $|D|9^K\le\sqrt N$ since $6K\le r$ and $|D|\le3^K$. With $K\le5w$ the result is

$$
\sum_n M_n\le
\left(7000+5\sqrt{45(1700+450\alpha)/\alpha}\right)N K^{-1/8}
+(r+2K+1)/\alpha+1=o(N).
$$

There is no uniform limit over growing frequencies here. At each retained start the distance between the full character and the centered bin approximation is at most

$$
M_n+\ell_r,\qquad \ell_r=C(D)+2(C(h)+2\pi/K).
$$

Indeed the comparison at *x* and the one inside the average each cost one approximation error. Dropping the mean solely because the **centered** sum is small would leave the $M_n$ term uncontrolled. At zero frequency the slot mean is exactly one.

## From every prefix to the digit law

There are at most $5N$ shell starts. Every raw endpoint up to $6N$ can be rounded down to a grid endpoint with at most $2N/K$ extra starts for $K\ge20$. Use the true characters of modulus one there. The resulting retained sum on **every** such prefix is bounded by

$$
\sum_n M_n+(5\ell_r+3/K)N=o(N).
$$

All shell endpoints are covered since $\alpha\ge1/2$. The [Phase 85 discard estimate](../../../NormalityChecker/Phase85Deterministic.lean) adds $o(N)$ uniformly for the unretained starts. The shell prefix lemma now gives the full Cesàro limit zero at each nonzero *h*. [Weyl sufficiency](../../../NormalityChecker/Correlations.lean) gives the asserted digit frequencies. The simultaneous conclusion uses one algorithm independent of *b* and *h*.

## Proof dependencies and scope

* [SquareBin](../../../NormalityChecker/Phase87SquareBin.lean) imports Phase86DetNormal and proves `sqStable`, `sqSelected_energy`, `sqGrid_total` and `sqSynthesis` for the new score.
* [Mesh](../../../NormalityChecker/Phase87SquareMesh.lean) imports Phase86DetNormal and extends the Phase 83 assembly through `real_mesh_small`. [Mean](../../../NormalityChecker/Phase87SquareMean.lean) uses Mesh and `change_block` to prove `uniform_slot` and `tangent_mean`.
* [Tail](../../../NormalityChecker/Phase87SquareTail.lean) uses SquareBin to prove `first_term`, `separated`, `scaled_tail` and `scaled_square`. [Residual](../../../NormalityChecker/Phase87SquareResidual.lean) combines Tail and Mean in `residual_bound`.
* [Normal](../../../NormalityChecker/Phase87SquareNormal.lean) uses Residual and the mesh limit for `all_retained`, `every_prefix`, `square_fourier` and `square_normal`.

The theorem has no additional cancellation or derivative premise. The score is for one square. For original Bin the first missing estimate is a centered square sum bound on **its** chosen path. For a later singleton the lower bound $|D|\ge1$ need not hold. For a mixed function the one-slot formula can fail. No assertion about these paths, LS-44's exact labels, unchanged logarithms or any benchmark follows. Cross-model review is not independent human peer review.

## Replay on Hail

Base `fb8d7fbefbe091c517bdfbc01f02783171a3085d`, tree `3aa2a08fc1ebbdc80e0b34c1a493110d9ae51f19`. The first three modules are pinned at `10b55817d8a24f051382d9d998cec8cc4ed750ca` and all six at `b507e52937ef6ff79652dce5aa9f29cd02b8c22d`. The isolated archive used a private copy of the built Phase 86 dependencies. With those dependencies available in `.lake`, run from the checkout root on Lean 4.36.0.

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=2
modules=(Mesh Bin Mean Tail Residual Normal)
for suffix in "${modules[@]}"; do
  f=NormalityChecker/Phase87Square$suffix
  git hash-object --no-filters "$f.lean"
  lake env lean -j2 -DwarningAsError=true -o ".lake/build/lib/lean/$f.olean" "$f.lean"
  echo "$suffix compiled"
done
lake env lean -j2 -DwarningAsError=true --stdin <<'AUDIT'
import NormalityChecker.Phase87SquareNormal
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut total := 0
  for m in [`NormalityChecker.Phase87SquareMesh,
            `NormalityChecker.Phase87SquareBin,
            `NormalityChecker.Phase87SquareMean,
            `NormalityChecker.Phase87SquareTail,
            `NormalityChecker.Phase87SquareResidual,
            `NormalityChecker.Phase87SquareNormal] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."
    total := total + names.size
  logInfo m!"Total {total}"

open NormalityChecker.Phase87Square
#check square_fourier
#check square_normal
#check ternary_square
#print axioms square_normal
#print axioms ternary_square
#eval (sqLabels 1, sqLabels 3, sqLabels 7)
#eval partialQ sqLabels 1
#eval sqTurn 0 3 0 (-1) sqLabels
AUDIT
for suffix in "${modules[@]}"; do
  lake env leanchecker -v "NormalityChecker.Phase87Square$suffix"
done
```

### Verification transcript

The replay exited 0. All six compiler invocations and the audit used fatal warnings. The audit covered 136 declarations including generated names, and all six independent kernel replays passed. The three executable controls check the early labels, the first term, and a signed turn with cut 3. That last input tests arithmetic outside the retained set. Its partial sum is $2/3+2/81=56/81$. None of these evaluations substitutes for the limiting argument. The following is the complete output, SHA-256 `c763980342b0ef5ae286d898e21a9aba07d289cf4f88d96831b8a3c29afc3393` with LF line endings.

```text
c6b2ac955db0d03bb5c9ef3b482be13a96cc342f
Mesh compiled
ebe4f5de3fa9a8ca197b21a3460d0a4c485a23b6
Bin compiled
4a3e6c06fe4f86d0e2db7553091ade1f783c0f5a
Mean compiled
aa1a5897ceca4da364dc8247bc0f2492bbbb25b0
Tail compiled
9b840a2570c0e3797c4892b0ac97bbe2d2a26b38
Residual compiled
116678c35af07be0be70c2d67ea2d2c755e85f89
Normal compiled
Checked 30 declarations in NormalityChecker.Phase87SquareMesh.
Checked 58 declarations in NormalityChecker.Phase87SquareBin.
Checked 6 declarations in NormalityChecker.Phase87SquareMean.
Checked 17 declarations in NormalityChecker.Phase87SquareTail.
Checked 15 declarations in NormalityChecker.Phase87SquareResidual.
Checked 10 declarations in NormalityChecker.Phase87SquareNormal.
Total 136
NormalityChecker.Phase87Square.square_fourier (B : NormalityChecker.Phase85Mesh.Mesh) (hb : 2 ≤ B.b) (h : ℤ)
  (hh : h ≠ 0) : Filter.Tendsto (NormalityChecker.mean (full B.b h)) Filter.atTop (nhds 0)
NormalityChecker.Phase87Square.square_normal (b : ℕ) (hb : 2 ≤ b) :
  NormalityChecker.NormalIn b
    (NormalityChecker.Phase85Deterministic.value sqLabels (NormalityChecker.Phase85Patterns.singleLabel 0) ^ 2)
NormalityChecker.Phase87Square.ternary_square :
  NormalityChecker.NormalIn 3
    (NormalityChecker.Phase85Deterministic.value sqLabels (NormalityChecker.Phase85Patterns.singleLabel 0) ^ 2)
'NormalityChecker.Phase87Square.square_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase87Square.ternary_square' depends on axioms: [propext, Classical.choice, Quot.sound]
(0, 0, 0)
2 / 3
-3136 / 6561
replaying NormalityChecker.Phase87SquareMesh
replaying NormalityChecker.Phase87SquareBin
replaying NormalityChecker.Phase87SquareMean
replaying NormalityChecker.Phase87SquareTail
replaying NormalityChecker.Phase87SquareResidual
replaying NormalityChecker.Phase87SquareNormal
```
