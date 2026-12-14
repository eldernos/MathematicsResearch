# Review: ramified-prime support bound (C/Inert.md)

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Claude Opus 5.5, single cross-model review, read-only against baseline `2637db3b`. This is not independent human peer review. No repo edits.

## Verdict

- **Main inequality (1): correct.** I rebuilt it independently. Every step holds, including the sumset counts and the index ranges.
- **Carry bound and u_N = O((s_N+1)²): correct.**
- **General theorem N ≪ (s_N+1)^{p+1}: correct.** This is for a bounded integer series Y with Y(1/b)² = D, p ∤ b and v_p(D) = 1. I could not break it. The proof uses no positivity and no evaluation except in the ℓ¹ carry bound.
- **Constant 12^{1/6} for φ and for 2φ: correct**, including the index-0 bookkeeping.
- **Extension to p | M: correct**, with exponent 1/(p^k(p+1)) when v_p(M) = k and v_p(D) = 1. For 2√2 in base 3 this gives s_N ≫ N^{1/6}.
- **Novelty: plausible, not established.** The closest prior work is Kaneko (2010), and the note must cite it (see the Novelty section).

**Label:** Paper proof, reviewed once. No external theorem is needed. The finite checks below are measurements only.

## 1. Reconstruction of (1)

Fix a prime p ∤ b with v_p(D) = 1. Let Y be any integer series and put U = (Y² − D)/(1−bz). U is an integer series for every Y, because 1/(1−bz) is. So (1) is purely formal, as the note says. The root condition enters only in §2.

Work in (ℤ/p²)[[z]]. Because b is a unit mod p², the substitution z ↦ z/b keeps every support. Write A = Y(z/b), V = U(z/b) and d = 1 − z. Then A² − D = dV holds exactly.

**Step (2).** Since p | D we have A² ≡ dV mod p. Hence A^{p−2}V ≡ A^p/d ≡ A(z^p)/(1−z) mod p, by Frobenius on 𝔽_p[[z]]. The coefficient of A(z^p)/(1−z) at n is the partial sum t_{⌊n/p⌋}.

- If t_j ≢ 0, positions pj through pj+p−1 are all nonzero. For j ≤ m these positions are at most p(m+1) − 1 ≤ N, because p(m+1) = p⌊(N+1)/p⌋ ≤ N+1.
- Every nonzero coefficient of A^{p−2}V at n ≤ N comes from a multiset of p−2 support indices together with one index of V ≢ 0 mod p.

This gives p·h_m ≤ C(s_N+p−3, p−2)·u_N. Here u_N, which counts residues nonzero mod p², bounds the count mod p from above, so (2) is valid as stated.

- For p = 2 the left side is V itself and the binomial factor equals 1, as the note says.
- For p = 3 the factor is s_N.

**Step (3).** Let H_j be the canonical lift of t_j. Then (dH)_j = H_j − H_{j−1} = 0 whenever p | A_j, so supp(dH) ⊆ supp(Y) and A = dH + pE.

- Squaring gives A² ≡ dH(2A − dH) mod p², and hence D/d ≡ (2A−dH)H − V mod p².
- Every coefficient of D/d equals D ≢ 0 mod p².
- supp(2A − dH) ⊆ supp(Y) modulo p².

Therefore m+1 ≤ s_m·h_m + u_m. Combining this with (2) gives (1). ✔

The remark "rescale before lifting" is essential, and correct. If the unscaled series is lifted, (1−bz)V has carries off supp(Y).

**Edge cases.**

- m ≥ 0 needs N ≥ p−1.
- p(m+1) ≥ N − p + 2. The constant needs this, and it costs only O(1).
- If s_N = 0, then (3) forces u_m ≥ m+1, and (1) still holds.

## 2. Carry bound

U_j − bU_{j−1} = [z^j]Y² for j ≥ 1, and U_n = −Σ_{h≥1} b^{−h}[z^{n+h}]Y².

**Size of U_n.** Split the pairs (i, n+h−i) by i ≤ n (at most B·L_n in total) or i ∈ {n+1, …, n+h} (h choices, each at most B²). This gives

```math
|U_n| \le \frac{B L_n}{b-1} + \frac{B^2 b}{(b-1)^2}.
```

✔

**Sum of |U_j|.** Telescoping b|U_{j−1}| ≤ |U_j| + |[z^j]Y²| and using Σ_{j≤n}|[z^j]Y²| ≤ L_n² gives

```math
(b-1)\sum_{j<n} |U_j| \le L_n^2 + |U_n|.
```

✔

**Count.** A counted U_j has |U_j| ≥ 1, so u_N ≤ (L_N² + |U_N|)/(b−1) + 1 = O_{b,B}((s_N+1)²). ✔

This is exactly the point where BBCP's positive-digit proof gets u_N = N+1 for free: with nonnegative digits, every U_n is nonzero and of one sign. The note replaces positivity with the ramified congruence (3). That substitution is the real content of the note.

## 3. Constants: φ, 2φ, balanced ternary (b = 3, p = 5)

**Corrections are in {−1, 0, 1}.** With e_j = 3^jφ − N_j ∈ (−1/2, 1/2) (strict because φ is irrational), w_j = 3e_{j−1} − e_j ∈ (−2, 2). Hence |w_j| ≤ 1. ✔

**φ.** N_0 = 2, Y = 2X − 1, Y_0 = 3, Y_j = 2w_j and Y(1/3) = √5.

- U = 4(X² − X − 1)/(1−3z), so a counted U_j has |U_j| ≥ 4.
- L_N = 2W + 3, which gives u_N ≤ (L_N² + O(W))/8 + 1 = W²/2 + O(W+1).

**2φ.** N_0 = 3, Y = X − 1, Y_0 = 2, L_N = W + 2 and |U_j| ≥ 1. This gives the same bound u_N ≤ W²/2 + O(W+1).

**Both cases.** We have s_N = W + 1 and C(W+3, 3) = W³/6 + O(W²). So (1) gives

```math
N - 3 \le 5(m+1) \le \frac{W^6}{12} + O\big((W+1)^5\big).
```

Since N ≤ poly(W), W tends to infinity. Hence

```math
\liminf_{N\to\infty} \frac{W}{N^{1/6}} \ge 12^{1/6}.
```

✔

**General X with X(1/b) = φ and 5 ∤ b.** s_N(Y) ≤ S(N) + 1, so the liminf is positive. ✔

## 4. Extension to p | M

**Setting.** Y(1/b) = M√D with p | M, p ∤ b and v_p(D) = 1. Put E = M²D, so p² | E.

**Sparse H.** Step (2) needs only A² ≡ dV mod p, which holds because p | E. So H = (A/d mod p) satisfies p·h_m ≤ C(s_N+p−3, p−2)·#{j ≤ N : U_j ≢ 0 mod p}. The count is at most Σ|U_j| = O(L_N²), so h_m = O((s_N+1)^p) on indices up to m ≈ N/p. ✔

**Unscaling.** Let V_n be the representative in {0, …, p−1} of b^n·t_n mod p, with V_{−1} = 0. From H_n − H_{n−1} ≡ b^{−n}Y_n, multiplying by b^n gives V_n − bV_{n−1} ≡ Y_n mod p. So Y′ = (Y − (1−bz)V)/p has integer coefficients with

```math
|Y'_n| \le \frac{B + (b+1)(p-1)}{p}.
```

Y′ is bounded, and its bound does not blow up under iteration (the fixed point is b+1). Since 1 − bz vanishes at 1/b and V is bounded, Y′(1/b) = (M/p)√D. ✔

**Support.** supp_{≤n}(Y′) ≤ s_n + 2h_n, because H_j ≠ 0 exactly when V_j ≠ 0. So Y′ has O(s_N^p) support through m. ✔

The unscaled lift does not keep supp((1−bz)V) inside supp(Y): when p | Y_n, V_n − bV_{n−1} = −p⌊bV_{n−1}/p⌋. That is harmless here, because only the size O(s^p) is used.

**Conclusion.** Apply §1–§2 to Y′ at scale m: then m ≪ (s_N^p)^{p+1}, so s_N ≫ N^{1/(p(p+1))}. Iterating gives s_N ≫ N^{1/(p^k(p+1))} for v_p(E) = 2k+1.

**Hypothesis.** v_p(D) = 1 must hold, that is, v_p(E) must be odd. If p ∤ D, descent ends at v_p = 0 and gives nothing.

## 5. Attempts to disprove

**Exact integer checks, finite measurements only.** Script: an unpublished scratch script, J = 1500.

- φ and 2φ (p = 5) and √2 (p = 2), all in balanced ternary: identity (3) holds at every index, and (1) and (2) hold at all sampled N.
- 2√2: the descended Y′ has coefficients |Y′_n| ≤ 2. Its carry stays bounded by O(L) (max |U′| = 209, not ~3^n), which confirms Y′(1/3)² = 2.
- Support through J/2: h = 358 and supp Y′ = 503, against s_J = 1016.

**Structural attacks.**

- Inequality (1) is formal, so any counterexample would have to violate the ℓ¹ carry bound, which is elementary.
- Signs cannot help: the sumset bounds count supports, not values.
- I found no gap.

The exponent p+1 is probably far from the truth. I found no construction of a bounded signed series with Y(1/b)² = D and support o(N^{1/2}).

A variant via A^{p−1} = (dV)^{(p−1)/2} gives the same h ≪ s^p, so the loss is in the sumset s·h, not in the choice of power.

## 6. Novelty against the polynomial digit-bound literature

**Bailey, Borwein, Crandall and Pomerance (BBCP), J. Théor. Nombres Bordeaux 16 (2004).** Binary, digits in {0,1}: #1s ≥ cN^{1/d}. Their quadratic case is the positivity version of §2, where every carry is nonzero. It does not reach signed digits.

**Adamczewski and Faverjon, C. R. Acad. Sci. Paris 350 (2012) 1–4.** Base b, digits in {0, …, b−1}: P(x, b, N) > C·N^{1/d}, effective, via Liouville. The proof explicitly uses positivity ("puisque α_{1,p_k} > 0 et α_{d−1,R_i} > 0, on a α_{d,R_i+p_k} > 0"). So it does not cover signed or balanced digits.

**Kaneko, On the binary digits of algebraic numbers, J. Aust. Math. Soc. (2010).** This is the nearest prior work, and the note must cite it.

- **Theorem 1.1.** Let x be algebraic, and let an odd prime p divide A_D, …, A_1 but not A_0. Then the number of binary digit changes of x satisfies ν(x, N) ≥ (1−ε)p^{1/D}r^{−1/D}A_D^{−1/D}N^{1/D}, where r is the order of 2 mod p.
- **Method.** Digit changes amount to signed binary weight. The proof uses the submultiplicative signed weight λ(n) and a p-adic input: λ(⌊2^N A_0/p⌋) ≥ N/(pr) − 3, from the periodic expansion of A_0/p. So this is already a polynomial lower bound on signed-digit support from a prime-divisibility hypothesis.
- **Why it misses φ, 2φ and √5.** The hypothesis forces every root to have negative p-adic valuation, since otherwise v(Σ_{h≥1} A_h x^h) > 0 = v(A_0). Every element of ℤ[1/b][φ] is p-integral, including aφ + c, √5 and 2φ. So Kaneko's hypothesis cannot apply to any number whose sparse representation comes from X.
- **Different mechanisms.** The note handles positive valuation (v_p(√D) = 1/2) through the congruence D/(1−z) ≢ 0 mod p², Frobenius and a sumset count. Kaneko uses negative valuation through periodic expansions. As far as I checked, they are different.

**Reviewer's sketch, unverified in the literature.** Kaneko's argument appears to carry over to base b with bounded signed digits and p ∤ b. In a sparse signed sum, all base-b digits outside O(log B) positions next to each term lie in runs of 0 or b−1, so a periodic non-constant expansion has linear weight. For numbers like 1/√5 = √5/5 this would give N^{1/2}, much stronger than the note's corollary for them. So the note must not present itself as the first polynomial bound for signed or balanced digits. Its claim is the ramified, positive-valuation case, which covers φ, 2φ, √D and 2√2.

**Not checked.**

- Kaneko's later work, for example on digit changes in base b (Unif. Distrib. Theory, about 2012) and on β-expansions (Rend. Sem. Mat. Univ. Padova, 2016).
- Bugeaud's 2012 monograph.

Any of these might contain a base-b or signed generalization, or a ramified case. A citation search is required before any novelty wording. The note's line "No independent human review or priority claim" is appropriate and should stay.

## Requested edits to Inert.md

1. In Scope and provenance, cite BBCP 2004, Adamczewski–Faverjon 2012 and Kaneko 2010. State the distinction: positivity forces every carry to be nonzero, Kaneko's hypothesis needs negative p-adic valuation, and this note covers the ramified case with positive valuation.
2. State N ≥ p−1 and the estimate p(m+1) ≥ N − p + 2 where the constant is derived.
3. Note that (2) needs only V mod p, so the descent applies with p² | E.
4. Optionally add the p | M corollary: exponent 1/(p^k(p+1)) for v_p(M) = k, with s_N ≫ N^{1/6} for 2√2 in base 3. Require v_p(D) = 1, that is, odd v_p(E).
5. Keep the statement that no digit is proved recurrent and that bases divisible by p are excluded. Both are accurate.
