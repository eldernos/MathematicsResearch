# Review: power lower bound for finite-state prediction of √2 in odd bases

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

Reviewer: Claude Opus 5.5 (cross-model review). **This is not independent human peer review.**
Baseline read: `notes/phase65/w1-q2-ternary-quad-astra.md` at 2637db3b (read-only).

## Verdict

**The claim holds as stated (paper proof, reconstructed in full below).** I found no gap that breaks it. Four points need repair or explicit statement before it is registered:

1. Define the predictor model, which the claim leaves implicit.
2. Make the U-mass bound "through N" handle the dense tail beyond N. That tail contributes only O(1).
3. State the coefficient bound that survives the halvings.
4. The odd-M step does **not** need the Phase 65 triple-counting refinement. A three-line counting argument gives the same exponent 1/3 for any odd b and any bounded integer coefficients. Use that version and cite Phase 65 only for constants.

I did not improve the exponent. §6 explains why the squaring loss looks inherent to this method. I found two scope extensions (§5): one is free and the other covers all of ℚ(√D) for D ≡ 2 mod 4. Two cases are **not** covered: even b, and √D for odd D.

## 1. Model (must be stated)

A deterministic S-state predictor is a finite set Q with |Q| = S, a fixed initial state, a transition map δ : Q × {0,…,b−1} → Q and an output map π : Q → {0,…,b−1}. Before digit n it outputs π(q), reads the true digit d_n, and moves to δ(q, d_n). The error count e(N) counts the positions n ≤ N where the prediction π(q) ≠ d_n.

Randomized predictors, predictors that use position counters, and predictors with unbounded memory are excluded. All implied constants depend on b and S, and they are effective but of size e^{O(S)} (see §4).

## 2. Reconstruction

**Step 0: few errors give a sparse representation.** On an error-free stretch the machine is fed its own outputs, so q ↦ δ(q, π(q)) is autonomous. Its transient τ and period p satisfy τ + p ≤ S, so p divides L = lcm(1,…,S). Inside a stretch, d_{n+L} = d_n except within τ + L positions of the start or end. Put M = b^L − 1. Then

```math
M\sqrt2 = c_0 + \sum_{n\ge1} c_n b^{-n},\qquad c_n = d_{n+L}-d_n\ (n\ge1),\qquad c_0=\lfloor b^L\sqrt2\rfloor-1 .
```

We have |c_n| ≤ b − 1. The support of X(z) = Σ c_n zⁿ in [1, N − L] has size E ≤ (e(N) + 1)(S + L).

**Step 1: carry series.** Let U = (2M² − X²)/(1 − bz). It has integer coefficients as a formal series. U_k depends only on c_0,…,c_k. Because X(1/b) = M√2, the tail form is

```math
U_k=\sum_{h\ge1} b^{-h}\,[X^2]_{k+h}.
```

*Mass through N.* A pair (i, j) with i + j = m contributes to the indices k < N with total weight at most 1/(b − 1), and at most b^{−(m−N)} when m ≥ N. There are two kinds of pairs.

- Pairs with both indices in the support below N: there are O(E²) of them.
- Pairs with an index ≥ N, where the coefficients may be dense: such a pair has m ≥ N, and at most 2(m − N + 1) pairs have a given sum m. Against the geometric weight their total is O(1).

So Σ_{k<N} |U_k| = O_{b,S}(E² + 1), and #{k < N : U_k ≠ 0} is bounded by the same quantity. **The claim's "by tail" argument needs this second bullet written out.**

**Step 2: parity (any M, b odd).** We have 1 − bz ≡ 1 − z and X² ≡ X(z²) mod 2, and 2M² is even. Let t_k ∈ {0, 1} be the parity of c_0 + … + c_k, and let T(z) = Σ t_k z^k. Then

```math
U_k \equiv t_{\lfloor k/2\rfloor} \pmod 2 .
```

So #{k < N/2 : t_k = 1} ≤ ½ · #{n < N : U_n odd} = O(E² + 1).

**Step 3: halving (M even).** Let V = (X − (1 − bz)T)/2. It has integer coefficients, because (1 − bz)T ≡ (1 − z)T ≡ X mod 2 when b is odd. Its value is V(1/b) = (M/2)√2 exactly. The support of V in [0, N/2) lies in supp X ∪ {t_k = 1} ∪ {t_{k−1} = 1}, so it has size O(E²).

Coefficient bound: |V_k| ≤ (C + 1 + b)/2. Hence the bound C* = max(b − 1, b + 1) = b + 1 is preserved for k ≥ 1, while V_0 = (c_0 − t_0)/2 shrinks. This must be stated so that the constants do not drift. After a = v₂(M) steps there is a representation of M′√2 with M′ odd, support O(E^{2^a}) through N/2^a, and bounded coefficients.

**Step 4: odd M′, short proof.** The following formal identity holds for every odd b and every integer series X, with δ_i = t_i − t_{i−1} and l = ⌊k/2⌋:

```math
U_k \equiv 2 - 2J_k - \varepsilon_k\, t_l \pmod 4,\qquad J_k=\sum_{k/2<i\le k}\delta_i\,t_{k-i},
```

Here ε_k = (−1)^k if b ≡ 3 mod 4 and ε_k = 1 if b ≡ 1 mod 4. The b ≡ 1 case differs from Phase 65 only through 1/(1 − z) replacing 1/(1 + z), and the difference is invisible to the conclusion.

Suppose U_k = 0. Then t_l = 0 and J_k is odd. So some i ∈ (k/2, k] has c_i odd and t_{k−i} = 1, and then U_{2(k−i)} is odd. Charging each such k to the pair (i, 2(k − i)) gives

```math
N' \le Z\,(1+E'),\qquad Z=\#\{n<N' : U_n\ne0\}=O(E'^2+1),
```

so N′ = O(E′³). With N′ = N/2^a and E′ = O(E^{2^a}), this gives E ≫ N^{1/(3·2^a)} and hence e(N) = Ω_{b,S}(N^{1/(3·2^a)}). ∎

## 3. Checks run (finite computations, not proofs)

- **Mod-2 and mod-4 identities and the witness lemma.** I tested 3000 random sparse integer series with b ∈ {3, 5, 7, 9, 11, 13}, odd M up to 21, and c_0 ∈ [−30, 30]. I also tested 1000 cases with even M for the mod-2 identity. There were 0 failures.
- **Exact descent on the true digits of √2.** Digits were computed by isqrt for N = 400, with (b, L) ∈ {(3,1), (5,1), (3,2), (7,1), (9,1), (5,2)}, covering a = 1…3. Every halving gave integer V, and the next carry series stayed bounded, with max |U| between 19 and 140 and no exponential blow-up. This confirms V(1/b) = (M/2)√2 numerically. Coefficients stayed within b − 1, and the support roughly halved at each step, because the digits are dense here.

## 4. Scope and size of a

By lifting the exponent: a = v₂(b − 1) for S = 1. For S ≥ 2, L is even and

```math
a = v_2(b^2-1) + \lfloor \log_2 S\rfloor - 1,\qquad\text{so}\qquad 2^a \le S\cdot 2^{\,v_2(b^2-1)-1}.
```

So the exponent is at least 1/(3S · 2^{v₂(b²−1)−1}). Worked values:

- b = 3: S = 1 gives 1/6, and S = 2 gives 1/24.
- b = 5: S = 1 gives 1/12.

**Sharpening:** L may be replaced by the lcm of the cycle lengths the machine actually enters, so only the largest v₂ among them matters. An odd-cycle machine has a = v₂(b − 1).

The constants contain b^L (through c_0) and S + L per error, which is e^{O(S)}. They are effective.

## 5. Scope extensions and exclusions

- **Free:** the whole field ℚ(√2) ∖ ℚ. Write α = (u + v√2)/w. Then wMα − Mu = Mv√2. The integer Mu changes only c_0, and multiplying by w scales the coefficient bound. The cost is that a becomes v₂(M) + v₂(v).
- **Free:** ℚ(√D) for squarefree D ≡ 2 mod 4. Steps 2–4 use only DM² ≡ 0 mod 2 when M is even, and DM² ≡ 2 mod 4 when M is odd.
- **Not covered: odd D** (for example √3, φ, √5). When M′ is odd, U_k ≡ 1 + t_l mod 2, so U_k = 0 forces t_l = 1 instead of 0, and the Step 4 witness argument does not apply. The descent itself still works.
- **Not covered: even b.** For k ≥ 1 the constant 2M²·b^k is 0 mod 4, so the mod-4 obstruction disappears. Here M = b^L − 1 is odd, so no descent is needed, but Step 4 fails. The restriction to odd b in the statement is necessary for this method.

## 6. Can the 2^a loss be reduced?

Not with this method, as far as I can see. Each halving pays for the total length of the runs of odd partial sums T, and that length is bounded only by #{U ≠ 0} ≍ (number of pairs) ≍ E². A run of t = 1 forces V_k = (b − 1)/2 + c_k/2 ≠ 0 on its interior, because b ≥ 3. Re-choosing the lift with T_k ∈ ℤ forces T_k = bT_{k−1} + c_k, which grows exponentially. Multiplying X by a polynomial cannot make M odd either, since periodic blocks have denominator b^p − 1, which is even.

Two refinements change only constants:

- the witnesses in Step 4 need only the *odd* coefficients;
- Phase 65's triple averaging improves the constant in N′ = O(E′³).

A genuine improvement would need a direct analysis modulo 2^{a+2}. That remains **Open**.

## 7. Prior art (must be cited and compared before registration)

- **Constant predictor, S = 1.** For d = 0 the error count is the number of nonzero digits. For d = b − 1 the same applies to 1 − {√2}. Bailey–Borwein–Crandall–Pomerance (2004) and Adamczewski–Faverjon (base b, 2012) give ≫ N^{1/2} for quadratic numbers in these cases, which is **stronger** than N^{1/6}. Their arguments need nonnegative digits, so they do not cover 0 < d < b − 1. The new theorem is a contribution there and for all S ≥ 2.
- **Digit changes.** The "repeat the last digit" predictor is the case S = b. Bugeaud introduced digit-change counts. The bounds of Bugeaud–Evertse ([Leiden PDF](https://math.leidenuniv.nl/~evertsejh/BuEv2.pdf)) are of size about log N · (log N)^δ. Kaneko improved them in binary ([J. Aust. Math. Soc. 2010](https://www.math.tsukuba.ac.jp/~kanekoha/J_Aust_2010.pdf); [Cambridge record](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/on-the-binary-digits-of-algebraic-numbers/F8E0A1D687B54F0FB1F306249CD9F268)), including an example for 1/√3, and has a base-b note ([PDF](https://www.math.tsukuba.ac.jp/~kanekoha/b-aryexpansion(revised).pdf)).

  **I did not read these papers in full.** Before claiming novelty for digit changes, check whether Kaneko already gives a power bound for quadratic numbers in base b. If he does, the predictor theorem still generalizes it, but the S = b corollary is not new.
- **Qualitative and ineffective.** Adamczewski–Bugeaud (Annals, 2007) uses the Subspace Theorem and rules out error-free stretches of length ≥ εN infinitely often. That gives only e(N) → ∞, with no rate. The present result is effective and has a power rate.
- **Context.** Finite-state predictability (Feder–Merhav–Gutman) and Schnorr–Stimm: normality of √2 would give linear e(N). That remains **Open**.

## 8. Requested wording for registration

**Paper proof** (cross-model reviewed, not human peer reviewed). Fix b odd, b ≥ 3, and S ≥ 1. Let L = lcm(1..S) and a = v₂(b^L − 1). Every deterministic S-state next-digit predictor for the base-b digits of √2 makes at least c(b, S) · N^{1/(3·2^a)} errors among the first N digits, for every N ≥ N₀(b, S). The same holds for every α ∈ ℚ(√2) ∖ ℚ, with a increased by v₂(v). **No benchmark status changes**: BC-01 concerns normality, and this is a quantitative non-predictability bound.
