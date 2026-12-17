# Phase 64 Addendum A3 · Vojta's truncated inequality at shifted quadratic norms

**Team A3 (Claude Opus 5.5). Audit of Section 3 of the December 12 addendum.**

**Evidence labels.** The deduction is a `Paper proof` that uses `External input`. There are two external inputs:

1. **Theorem A**, the truncated Vojta inequality in bounded degree, at OpenAI commit `0a7d702ba75db81ba09de7600adeefcd637588c1`. Its Lean form is `OAI.NumberTheory.Vojta.truncated_height_inequality` in `lean/OAI/NumberTheory/Vojta/Main.lean`, and its paper form is the headline theorem `thm:vojta` in `preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex`. This input is **unrefereed**. The catalogue lists formalization review as unchecked. Andrew Sutherland's independent checks cover the four *abc* challenges (ClassicalABC, EffectiveABC and SharpHigherABC pass; MinimalFourTermException fails Comparator), so **they do not cover the Vojta solution**. We did not rebuild OpenAI's Lean tree or inspect the modules that `Main.lean` imports.
2. **The classical p-adic Subspace Theorem** of Schlickewei, as stated in Evertse's May 2011 text, Theorem 1.1, case r = n. This is the same input as Phase 59 §2.

The finite certificate `scripts/phase64_add3_vojta_shifted_norm_opus.py` is a set of finite measurements only and establishes no limit. This audit is a cross-model review. **Cross-model review is not independent human peer review.** No benchmark status changes.

## 0. Verdict

| Item | Verdict |
|---|---|
| Boundary geometry (SNC, degree 5, \(K+D=2H\)) | **Confirmed.** Exact discriminant checks are in the script. The case \(c=0\) fails and is correctly excluded. |
| Normalization against the actual Lean statement and Theorem A | **Confirmed, and slightly sharper than stated.** The truncated count is *per place*. A prime that divides both \(P\) and \(D+c\) counts once. Hence \(N^{(1)}=\log\operatorname{rad}_{S_0}\lvert P(D+c)\rvert\le\log\operatorname{rad}\lvert P(D+c)\rvert\), exactly the brief's inequality. |
| Height, primitivity, field of definition | **Confirmed.** \(Z=1\) makes \((q,P,1)\) primitive. \(h=\log q+O(1)\), \(d(F)=0\), \(r=1\). |
| All-base avoidance of the exceptional set | **Confirmed**, with one case made explicit: \(k=0\), where an exact root is hit. One \(Z_\varepsilon\) per fixed \(\varepsilon\) suffices. The result is **ineffective**. |
| Conclusion \(\operatorname{rad}\lvert P(D+c)\rvert=q^{2+o(1)}\), both individual radicals \(q^{1+o(1)}\), and \(s^2\mid D+c\Rightarrow s=q^{o(1)}\) | **Survives every attack below. No step refuted.** Status: Paper proof + External input (unrefereed Theorem A). |
| Bonus: \(\lvert P\rvert\,\lvert D+c\rvert/\operatorname{rad}\lvert P(D+c)\rvert=q^{o(1)}\), and \(\operatorname{rad}(\lfloor q\varphi\rfloor)=q^{1+o(1)}\) via the conic \(X^2+XY-Y^2+kZ^2\) | Same status (§5). |
| Ternary digit omission (`OB-02`), reflected long carry gaps | **Untouched. Remain Open.** |

## 1. What the pinned external statement actually says

`Main.lean` at `0a7d702b` proves the challenge statement in `lean/ComparatorChallenges/TruncatedVojta.lean`, which ends in `sorry` in the challenge file. The statement is:

```
∀ K [NumberField K] (X : Scheme) (π : X ⟶ Spec K) [Smooth π] [IsProper π] [IsIntegral X]
  (D : X.IdealSheafData) (_ : HasNormalCrossings D) (A : X.Modules) (_ : IsLine A) (_ : Big π A)
  (M : CountingModel π) (r : ℕ) (_ : 1 ≤ r) (ε : ℝ) (_ : 0 < ε),
  ∃ Z : Set X, IsClosed Z ∧ Z ≠ univ ∧ D.support ⊆ Z ∧
    ∀ h_KD h_A, Weil (logCanonicalBundle π D) h_KD → Weil A h_A →
      ∃ C, ∀ x P, supp x.val ∉ Z → finrank K P.F ≤ r →
        h_KD x ≤ normalizedLogDiscriminant P.F + count M D.support P.desc + ε * h_A x + C
```

These are the challenge file's definitions, checked line by line:

- **`count M D x`** \(=\frac{1}{[F:\mathbb Q]}\sum_w \mathbf 1[\mathrm{Hit}\,M\,D\,x\,w]\log N(w)\). The sum runs over the finite primes \(w\) of \(F\), so each place contributes **at most once**. Here `Hit` means that \(w\) is not above \(S_0\) (`Good`) and that the extension of \(x\) to \(\operatorname{Spec}\mathcal O_w\) in the model sends the closed point into the closure of \(j(D)\). The count is taken against the **set** `D.support`, not component by component. The preprint says the same in words after its definition of \(N^{(1)}_S\): *"Each w counts at most once, even at a crossing."*
- **`CountingModel`**: a finite set \(S_0\) of primes of \(K\) and a proper scheme \(Y\) over the \(S_0\)-integers with generic fibre \(X\). We choose it. Theorem A puts **no good-reduction condition** on \((Y,\overline D)\).
- **`Weil L h`**: the bounded-error class of \(-\sum_v\log\lVert a\rVert_v/[F:\mathbb Q]\) for a proper \(\mathcal O_K\)-model with a continuous Hermitian metric. The sign checks out: `IsOrder` gives \(\mathrm{val}(a/\mathrm{gen})=\exp(-n)\), so the finite part is \(+\log N(w)\cdot\operatorname{ord}_w(a/\mathrm{gen})=-\log\lVert a\rVert_w\). So this is the standard absolute logarithmic Weil height.
- **`logCanonicalBundle π D`** is `Classical.epsilon` of `IsLogCanonicalBundle`: some \(L\cong K\otimes B\) where \(K\) is the top exterior power of the differentials and \(B\) has a section cutting out \(D\). On \(\mathbb P^2\), any witness is \(\cong\mathcal O(-3)\otimes\mathcal O(5)=\mathcal O(2)\). `Main.lean` discharges existence through `represents_logCanonicalBundle`, which we did not inspect.
- **`normalizedLogDiscriminant F`** \(=\log\lvert\operatorname{disc}F\rvert/[F:\mathbb Q]\), which is 0 for \(F=\mathbb Q\).
- **Effectivity.** The preprint's headline claims that \(Z\) and \(C\) are *computable*. The Lean statement is **purely existential** and asserts no effectivity.

## 2. Instantiation, step by step

Fix \(b\ge2\), a positive nonsquare \(d\) and a nonzero integer \(c\). Put \(q=b^n\), \(P=\lfloor\sqrt d\,q\rfloor\), \(D=dq^2-P^2\) and \(e=P-\sqrt d\,q\in(-1,0)\). Exactly, \(0<D\le 2P\), and the script checks this.

**Geometry.** Take \(K=\mathbb Q\), \(X=\mathbb P^2_{\mathbb Q}\) (smooth, proper, integral) and
\[
F=XYZ\,Q,\qquad Q=dX^2-Y^2+cZ^2,
\]
with \(D\) the reduced ideal of \(F\).

- \(Q\) is a diagonal form with coefficients \((d,-1,c)\), all nonzero. It is therefore nondegenerate: a smooth, geometrically irreducible conic.
- \(Q\) takes the values \(d,-1,c\) at the three vertices, so it misses all of them.
- The restrictions of \(Q\) to the lines \(X=0\), \(Y=0\), \(Z=0\) are \(-Y^2+cZ^2\), \(dX^2+cZ^2\) and \(dX^2-Y^2\). Their discriminants are \(4c\), \(-4dc\) and \(4d\), all nonzero. So each line meets the conic in two distinct points over \(\overline{\mathbb Q}\), with no tangency.
- Two coordinate lines meet only at a vertex, so at most two components pass through any point, and they meet transversally.

Hence \(D\) has simple normal crossings, which is stronger than the étale-local `HasNormalCrossings`. The degrees are \(\deg D=3+2=5\) and \(\deg(K+D)=-3+5=2\). Take \(A=\mathcal O(1)\). It is a line bundle and big: `Big` holds with \(C=2\), since \(h^0(\mathcal O(n))=\binom{n+2}2\ge n^2/2\).

For \(c=0\) the conic splits into \(Y=\pm\sqrt d X\) through \([0{:}0{:}1]\). Four boundary lines then meet in one point and SNC fails, so the hypothesis \(c\ne0\) is essential. The script checks this for every \(d\).

**Counting model.** Take \(S_0=\{p\mid 2bdc\}\) and \(Y=\mathbb P^2_{\mathbb Z[1/2bdc]}\). Since \(\gcd(d,1,c)=1\), \(F\) is primitive. By Gauss's lemma \(\mathbb Z_{S_0}[X,Y,Z]/(F)\) is torsion-free, so \(V(F)\) is the flat closure of \(D\).

The point \(x=[q:P:1]\) is rational, so \(F=\mathbb Q\) and \(r=1\). The vector \((q,P,1)\) is **always primitive because \(Z=1\)**: \(\gcd(q,P)\) can exceed 1, but that is irrelevant. At \(p\notin S_0\), the reduction is \([q:P:1]\bmod p\), and it lies in \(V(F)\) iff \(p\mid q\cdot P\cdot 1\cdot(D+c)\). Since \(p\nmid q\),
\[
\mathrm{count}=\sum_{p\mid P(D+c),\ p\notin S_0}\log p=\log\operatorname{rad}_{S_0}\lvert P(D+c)\rvert\le\log\operatorname{rad}\lvert P(D+c)\rvert .
\]
Here \(\operatorname{rad}_{S_0}\) is the radical with the primes of \(S_0\) removed.

**The double-contact question.** A moving prime \(p\mid\gcd(P,D+c)=\gcd(P,dq^2+c)\) is a crossing point of \(\{Y=0\}\) and the conic. It is counted **once**. So the per-place count is the *smaller* of the two candidates, and the inequality with \(\operatorname{rad}\lvert P(D+c)\rvert\) is the strongest form. The weaker forms follow from
\[
\operatorname{rad}P\cdot\operatorname{rad}\lvert D+c\rvert=\operatorname{rad}\lvert P(D+c)\rvert\cdot\operatorname{rad}\gcd .
\]
The script checks this identity exactly at every sample.

Changing \(S_0\) changes the count by \(O(1)\). With \(S_0=\varnothing\), the primes of \(q\) would also be hit, adding at most \(\log\operatorname{rad}(b)\).

**Heights.** Since \(d\ge2\), we have \(q\le P\le\sqrt d\,q\) (strictly \(q<P\) eventually; at the small endpoint \(b=d=2,n=1\) one has \(P=q=2\)), so the projective height is \(\log\max(q,P,1)=\log q+\tfrac12\log d+o(1)\). This gives \(h_{\mathcal O(2)}(x)=2\log q+O(1)\) and \(h_A(x)=\log q+O(1)\). (The count identity above presupposes \(D+c\ne0\), as verified for all large \(n\) in §3.)

**Outcome.** Theorem A yields, for \(x\notin Z_\varepsilon\),
\[
(2-\varepsilon)\log q\le\log\operatorname{rad}\lvert P(D+c)\rvert+O_\varepsilon(1).
\]
This is the brief's inequality, verbatim.

## 3. Avoiding the exceptional set in every base (ineffective)

This generalizes Phase 59 §2, which was written for \(q=3^m\), by replacing 3 with the primes of \(b\).

**Step A.** For each real algebraic \(\beta\) and each \(\delta>0\), \(\lvert e-\beta\rvert>q^{-\delta}\) for all large \(n\).

Take the primitive vector \((q,P,1)\) and the following forms:

- at \(\infty\): \(Y-\alpha X-\beta Z\), \(X\), \(Z\) with \(\alpha=\sqrt d\). These are independent; the determinant is \(-1\).
- at each \(p\mid b\): the coordinate forms.

The product is \(\lvert e-\beta\rvert\cdot q\cdot\prod_{p\mid b}\lvert q\rvert_p\lvert P\rvert_p\le\lvert e-\beta\rvert\le q^{-\delta}<H^{-\delta/2}\), where \(H=P\asymp q\). By the Subspace Theorem, infinitely many such points lie in one rational plane \(a_1q+a_2P+a_3=0\). Divide by \(q\) and let \(n\to\infty\): \(a_1+a_2\alpha=0\) forces \(a_1=a_2=0\), and then \(a_3=0\), a contradiction. A nonreal \(\beta\) stays at distance \(\lvert\operatorname{Im}\beta\rvert\) from the real number \(e\).

**Step B.** Fix \(\varepsilon\). A proper closed set \(Z_\varepsilon\subset\mathbb P^2\) lies in \(V(G)\) for a nonzero homogeneous \(G\in\mathbb Q[X,Y,Z]\). If \(x\in Z_\varepsilon\), then \(g(q,P)=0\), where \(g=G(\cdot,\cdot,1)\ne0\).

Write \(g(x,\alpha x+E)=\sum_{r\le k}x^r g_r(E)\) with \(g_k\ne0\) and coefficients in \(\mathbb Q(\alpha)\). At a zero, \(\lvert g_k(e)\rvert\le kM/q\), since \(e\in[-1,0]\).

- If \(k=0\), then \(g_0(e)=0\) **exactly**. Infinitely many such \(n\) would make \(e\) equal one fixed algebraic root on a subsequence, contradicting Step A. The brief's "\(O(q^{-1})\)" covers this case only implicitly.
- If \(g_k\) is a nonzero constant, we have a contradiction for large \(q\).
- Otherwise \(\prod_i\lvert e-\beta_i\rvert=O(1/q)\). Some fixed root then satisfies \(\lvert e-\beta_i\rvert=O(q^{-1/m})\) on a subsequence. Nonreal roots are impossible, and real roots contradict Step A.

So only finitely many \(n\) put \(x\) in \(Z_\varepsilon\). **One \(Z_\varepsilon\) for each fixed \(\varepsilon\)** is all the argument needs. In Lean, \(Z\) is chosen after \(M\), \(r\) and \(\varepsilon\) and before the heights.

**Zeros of \(D+c\)** lie on the conic, which is contained in \(D\) and hence in \(Z\). They are excluded by Step B, or directly by Step A with \(\beta=0\), since \(D=\lvert e\rvert(\sqrt d\,q+P)\) gives \(\lvert e\rvert=\lvert c\rvert/(\sqrt d\,q+P)=O(1/q)\) there. The script shows that such zeros really occur at small \(n\): \(D+c=0\) at \(n=1\) for \((b,d,c)=(2,2,-4),(2,5,-4),(10,2,-4)\) and for golden \(b=2\), \(c=-4\) (and similarly \(N+k=0\) at \(b=2,n=1,k=-1\) for the direct golden prefix of §5). This is why \(D\subseteq Z\) matters.

**Fixed shifts and the golden ratio.**

- \(P+t\) for fixed \(t\): \(e\) moves by \(t\), and every step above survives.
- Golden ratio: \(Y=2\lfloor q\varphi\rfloor-q\) satisfies \(Y^2\le5q^2<(Y+2)^2\), checked exactly. So \(e\in[-2,0]\) with \(\alpha=\sqrt5\). The identity \(5q^2-Y^2=4N\) holds with \(N=q^2+pq-p^2>0\), so the conic \(5X^2-Y^2+4kZ^2\) controls \(N+k\).

**Ineffectivity.** There are two sources:

1. the Subspace Theorem gives no bound on the heights of the exceptional planes;
2. the Lean statement is existential.

The preprint's computable \(Z\) does not repair source 1, because Step A would need an effective lower bound for \(\lVert b^n\sqrt d-\beta\rVert\), which is unknown. A possible route through the preprint's effective three-marks corollary, with an Elkies/Bombieri-type reduction, was **not examined**, so that route is **Open**.

## 4. Conclusions, with upper bounds

The ingredients are:

- \(P\le\sqrt d\,q\) and \(\lvert D+c\rvert\le 2\sqrt d\,q+\lvert c\rvert\);
- \(\operatorname{rad}\lvert P(D+c)\rvert\le\operatorname{rad}P\cdot\operatorname{rad}\lvert D+c\rvert\);
- §2–§3, applied for every \(\varepsilon\).

Together they give the following. All are **Paper proof + External input**.

1. \(\operatorname{rad}\lvert P(D+c)\rvert=q^{2+o(1)}\).
2. \(\operatorname{rad}P=q^{1+o(1)}\) and \(\operatorname{rad}\lvert D+c\rvert=q^{1+o(1)}\). In particular \(\operatorname{rad}\lvert D+4\rvert=q^{1+o(1)}\). For the additive shift, this is exactly what Phase 59 §4 showed rational abc cannot deliver.
3. If \(s^2\mid D+c\), then \(s\le\lvert D+c\rvert/\operatorname{rad}\lvert D+c\rvert=q^{o(1)}\). The script checks the inequality \(s\cdot\operatorname{rad}(N)\le N\) exactly.
4. Bonus: \(P\lvert D+c\rvert/\operatorname{rad}\lvert P(D+c)\rvert=q^{o(1)}\). The square parts of both factors *and* their shared radical are simultaneously subpower. The gcd part alone, \(\gcd(P,dq^2+c)=q^{o(1)}\), is **already unconditional** by Phase 59 §3 (3) with \(F=X\), \(G=dY^2-X^2+c\), after the same base-\(b\) generalization. So the gcd part needs no Vojta input.

## 5. Extension: radical of the golden-ratio prefix itself

`Phase59AbcRadicals.lean` notes that a radical limit for \(p=\lfloor q\varphi\rfloor\) "would require a separate argument". Theorem A supplies one.

Use \([q:p:1]\) with the conic \(X^2+XY-Y^2+kZ^2\), \(k\ne0\):

- four times its Gram determinant is \(-5k\ne0\);
- its vertex values are \(1,-1,k\);
- its restrictions to the coordinate lines have discriminants \(4k\), \(-4k\) and \(5\), all nonzero.

So the boundary is SNC. Avoidance holds with \(\alpha=\varphi\) and \(e=p-\varphi q\in(-1,0)\). Hence \(\operatorname{rad}\lvert p(N+k)\rvert=q^{2+o(1)}\), which gives \(\operatorname{rad}(p)=q^{1+o(1)}\) and \(\operatorname{rad}\lvert N+k\rvert=q^{1+o(1)}\). The status is the same. For \(k=0\) the conic degenerates, as the script checks.

## 6. Adversarial attempts (none succeeded)

1. **Count per component versus per place.** It is per place (§1). The weaker per-component forms would also suffice.
2. **\(\gcd(q,P)>1\) or hidden contact at primes of \(q\).** \(Z=1\) gives primitivity. The primes of \(q\) lie in \(S_0\), and including them costs \(O(1)\).
3. **Bad reduction of the boundary at \(p\mid 2dc\).** Theorem A requires none. Those primes are excluded anyway, at a cost of \(O(1)\).
4. **Wrong height constant or wrong coordinate dominating the height.** The largest coordinate is \(P\) with \(\log P=\log q+O(1)\), so there is no effect.
5. **The degree, discriminant and \(r\) bookkeeping.** \(F=\mathbb Q\), so \(d(F)=0\) and \(r=1\).
6. **`Big` versus ample, and normal crossings at non-rational intersection points.** Both hold (§2). The intersection points are defined over \(\mathbb Q(\sqrt c)\), \(\mathbb Q(\sqrt{-dc})\) and \(\mathbb Q(\sqrt d)\). `Crossing` is local at each scheme point and holds at each of them.
7. **Exceptional curves through infinitely many cuts.** These are excluded by §3, including the exact-root case \(k=0\). The constant \(C\) and the threshold \(n_0(\varepsilon)\) are ineffective.
8. **Lean-to-paper transfer obligations.** These remain unproved and unformalized. We would need \(\mathbb P^2\) as a `Scheme`, the reduced ideal sheaf and its `HasNormalCrossings`, the identification of `logCanonicalBundle` with \(\mathcal O(2)\), `Weil` witnesses for the projective heights, and `count` over the intermediate field \(\bot\cong\mathbb Q\). There is no Lean composition in our tree.

## 7. Limit of scope

This argument does **not** show that omitting the middle ternary digit forces a large square factor at a genuine cut. It does not address reflected long carry gaps. It gives no effective cutoff. `OB-02`, Paper P's carry-gap target and every benchmark status are unchanged. Possible publication use is a remark or conditional section labelled "Paper proof using the unrefereed external Theorem A (OpenAI, Dec 11 2026, commit `0a7d702b`)". It must not be promoted to Kernel-verified or Lean-supported, and it must keep the Phase 59 abc-conditional theorems as separately labelled results.

## 8. Finite certificate

`python -I -B scripts/phase64_add3_vojta_shifted_norm_opus.py` and the same command with `-O` both exit 0 with empty stderr. Their stdout is byte-identical, 129 lines, sha256 `f9b9f446…5882`. The script uses only exact integer arithmetic: deterministic Miller–Rabin below \(3.3\times10^{24}\), deterministic Pollard–Brent, and every factorization multiplied back. It covers:

- \(b\in\{2,3,10\}\) with \(n\le60,38,18\);
- \(d\in\{2,3,5,6,8,12\}\) with \(c\in\{\pm4,\pm1,3\}\);
- golden \(Y\) with \(c\in\{\pm4,\pm8\}\);
- the golden prefix with \(k\in\{\pm1,\pm2\}\).

At every sample it verifies:

- the SNC data;
- that the per-place count equals \(\operatorname{rad}_{S_0}\lvert P(D+c)\rvert\);
- \(\gcd(P,D+c)=\gcd(P,dq^2+c)\);
- the radical-gcd identity;
- the square-part bound.

Over the upper half of each range (\(n\ge\lfloor n_{\max}/2\rfloor\)), the ranges of the **row minima** across the 114 displayed rows (not upper bounds on individual observations, where squarefree values can exceed \(q^2\)) are:

- row minima of \(\log\operatorname{rad}\lvert P(D+c)\rvert/\log q\): from 1.630 to 1.983;
- row minima of individual radicals: from 0.801 to 0.972 for \(P\) and from 0.592 to 1.000 for \(D+c\);
- maximum displayed square-root exponent of \(D+c\): 0.318 (rounded down to thousandths);
- maximum displayed shared-radical exponent: 0.240 (rounded down to thousandths).

These are finite measurements and are consistent with, but say nothing about, the asymptotic claims.
