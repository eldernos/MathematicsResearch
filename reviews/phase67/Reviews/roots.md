# Review: ternary windows [n+1, 2n] for √2 and φ

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

Reviewer: Claude Opus 5.5 (cross-model review sub-agent). This is a cross-model review, not independent human peer review.
Scope: the claim, the proposed proof, an independent rederivation, finite checks, stronger margins, other bases, and a comparison with earlier repository results. No repository files were edited.

## Verdict

**The claim and its proof are correct.** For x ∈ {√2, φ} and every n ≥ 2, the ternary fractional digits at positions n+1, …, 2n are not all equal. I rederived every step independently (details below), and none needs changing beyond wording. The threshold n ≥ 2 is sharp only for a trivial reason: at n = 1 the window has a single digit.

I also prove a strengthening by one position: for n ≥ 3, positions n+1, …, 2n−1 already contain a change, for both constants. That proof uses two finite modular certificates, described below.

Suggested label: **Paper proof**, which could become **Kernel-verified**; see the Lean notes. This result does not change any benchmark status, including `BC-01` and `BC-04`, and it does not affect `OB-02` (see "Comparison").

## Independent rederivation

Put q = 3ⁿ. Let x′ be the conjugate, so |x − x′| = 2√2 for √2 and √5 for φ. If positions n+1..2n all equal d, then the fractional part {qx} is d(1 − 1/q)/2 + t/q with t ∈ (0, 1). The interval is open because x is irrational.

- **Outer digits (d = 0 or 2).** Here |qx − P| < 1/q with P the nearest integer. The norm N = q²·f(P/q) satisfies |N| = |P − qx|·|P − qx′| < |x − x′| + 1/q². That gives |N| ≤ 2 for both constants, and N ≠ 0.
  - **φ.** N = P² − Pq − q² and 4N = (2P − q)² − 5q². Modulo 5, 4N must be a square, which rules out ±2. Modulo 3 we have N ≡ P², and 3 ∤ P because 3 | P would force 9 | N. So N = +1. Then (2P − q − 2)(2P − q + 2) = 5q² = 5·9ⁿ. The two factors are odd and differ by 4, so they are coprime. That leaves the splittings {1, 5·9ⁿ}, {5, 9ⁿ} and their negatives, so n ≤ 1. ✓
  - **√2.** N = P² − 2q². Modulo 3, N ≡ 1, so N ∈ {1, −2}. Modulo 8, q² ≡ 1, so N ≡ P² − 2 ∈ {2, 6, 7}, which excludes N = 1. For N = −2, P = 2v and q² − 2v² = 1. Write a = (q − 1)/2. Then v² = 2a(a + 1), so v is even and a(a + 1) = 2w′². Of the coprime pair a, a + 1, one is a square and the other twice a square. Modulo 3 we have (q + 1)/2 ≡ 2, which is not a square, so q + 1 = 4w² and q − 1 = 2u². Then 3ⁿ = (2w − 1)(2w + 1) with both factors powers of 3 differing by 2, so q = 3 and u = 1. ✓
- **Middle digit (d = 1).** Here |2qx − P| < 1/q with P odd. Put Q = 2q. Then |N| < 2|x − x′| + 4/Q², so |N| ≤ 5 for √2 and |N| ≤ 4 for φ. ✓
  - **√2.** N = P² − 8q² ≡ 1 (mod 8), so N = 1. Then ((P − 1)/2)·((P + 1)/2) = 2·9ⁿ is a product of consecutive coprime integers, which is impossible for n ≥ 1. ✓
  - **φ.** N is odd, and modulo 3 we get N = 1. Write 2P − Q = 2s, where s = P − q is even. Then (s − 1)(s + 1) = 5·9ⁿ with coprime odd factors differing by 2, which has no solution for any n ≥ 0. Equivalently, 2·3ⁿ would have to be a Fibonacci number, and the only such value is 2. ✓

Two minor points of wording:

- The middle case gives a non-strict bound ≤ 1/q if it is taken from the Lean lemma; see below. Every norm bound still survives, since 2√2 + 1/9 < 3 and the other cases have the same slack.
- "Outer constant" should state explicitly that P is ⌊qx⌋ for d = 0 and ⌊qx⌋ + 1 for d = 2.

## Finite checks (Finite certificate; finite measurement only)

I used exact integer arithmetic (isqrt) to 8000 ternary digits and examined n < 3900. Let r(n) be the length of the constant run that starts at position n+1.

| constant | n with a constant window [n+1, 2n] | largest r(n) | n with r(n) > n − 2 |
|---|---|---|---|
| √2 = 1.1020112212220012… | only n = 1 | 9 (n = 3633) | {1, 2} |
| φ = 1.1212001122021210… | only n = 1 | 7 (n = 815, 1044, 3206) | {1, 2} |

Margin k means that positions n+1..2n−k contain a change. For each k ≤ 7, the least n₀ with that property for all n₀ ≤ n < 3900 is at most k + 3. For k ≥ 2, any larger window lag comes from n = 4, where r(4) = 2 for both constants. Finite data do not establish any of these margins.

## Extension: margin k = 1 (Paper proof + Finite certificate)

**Claim.** For x ∈ {√2, φ} and n ≥ 3, positions n+1..2n−1 are not constant.

Now the window has length n − 1, so the bounds pick up a factor 3: |qx − P| < 3/q in the outer case, and |2qx − P| < 3/q with P odd in the middle case. For n ≥ 2:

- **√2, outer.** |N| ≤ 8. Combining 3 ∤ P (otherwise 9 | N), so N ≡ 1 (mod 3), with N mod 8 ∈ {2, 6, 7} leaves N ∈ {7, −2}. The case N = −2 is the one above, giving n ≤ 1. The case N = 7 has real solutions at n = 0, 1, 2 (P = 3, 5, 13; at n = 2, |9√2 − 13| = 0.272 < 1/3).
  - Every solution has the form P + 3ⁿ√2 = ±(3 ± √2)(3 + 2√2)ᵏ with k ∈ ℤ, because 7 splits and only units of norm +1 are allowed.
  - For n ≥ 3 we need 27 | y and y mod 73 ∈ ⟨3⟩, where ord₇₃(3) = 12.
  - Over one full period of the (purely periodic) recurrence modulo 27·73, neither class and neither sign has a survivor. As a control, modulus 9·73 does produce survivors, namely y = 9.
  - So n ≤ 2.
- **√2, middle.** |N| ≤ 17 and N ≡ 1 (mod 8). Modulo 3 this leaves N ∈ {1, 9}. N = 9 forces P = 3P′ with P′² − 8·9ⁿ⁻¹ = 1. Both cases give n ≤ 1 by the consecutive-factor argument.
- **φ, outer.** |N| ≤ 6, and N is odd because q is odd. Modulo 3 this leaves N ∈ {1, −5}. N = 1 gives n ≤ 1. N = −5 gives 2P − q = 5t and q² − 5t² = 4, so q = ±L_m with m even (Lucas numbers). For n ≥ 3 we need 27 | q and q mod 61 ∈ ⟨3⟩, where ord₆₁(3) = 10. A full Lucas period modulo 27·61 has no survivor. As a control, modulus 3·61 finds L₂ = 3. So n ≤ 2, and in fact n ≤ 1.
  - Alternatively, write q − 2 = a² and q + 2 = 5b², which reduces this case to the classical a² + 2 = 3ⁿ (n ∈ {1, 3}). That route would need External input, so the sieve is preferable.
- **φ, middle.** |N| ≤ 13 and N = s² − 5q² with s even, so N ≡ 3 or 7 (mod 8). Together with the conditions mod 3 and mod 5 this leaves N ∈ {−5, −9}.
  - N = −9 gives 3 | s and s′² = 5·9ⁿ⁻¹ − 1, which forces n = 1.
  - N = −5 gives q² − 5t² = 1. The halves satisfy (q − 1)/2 = a² and (q + 1)/2 = 5b², with the order fixed mod 3. Then 3ⁿ ≡ 9 (mod 10), so n ≡ 2 (mod 4) and q = m². Then m² − 2a² = 1 with m a power of 3, so m = 3 by the √2 outer argument, and n = 2. This is a genuine solution: P = 29, Q = 18, |18φ − 29| = 0.125 < 1/3.

So the margin-1 statement holds for n ≥ 3. At n = 2 the window has a single digit, so the statement is trivially false there.

The sieve is a complete argument because each sequence is purely periodic modulo M. This is the core script I used (sympy, exact):

```python
def pell_y(x0,y0,M):            # y of (x0+y0√2)(3+2√2)^k, one full period
    x,y=x0%M,y0%M; s=(x,y); out=[]
    while True:
        out.append(y); x,y=(3*x+4*y)%M,(2*x+3*y)%M
        if (x,y)==s: return out
# √2, N=7: no y in ±pell_y((3,±1), 27*73) with y≡0 (27) and y mod 73 in {3^j mod 73}
# φ, N=−5: no even m with ±L_m ≡ 0 (27) and ±L_m mod 61 in {3^j mod 61}
```

The pattern extends: each fixed k ≥ 2 reduces to finitely many Pell classes with y = 3ⁿ, closable by the same sieve whenever no 3-adic near-solution exists. A uniform statement r(n) = o(n) is Ridout's theorem, which is ineffective. Under that theorem, the fixed-margin results are the effective substitutes.

## Other bases (paper sketch + finite check)

The outer case needs |N| < |x − x′|. In a middle case with base b, the bound grows to about (b − 1)²|x − x′|.

- **Base 2, √2.** N = P² − 2·4ⁿ ∈ {±1, ±2}. Modulo 8, an odd P forces N = 1, so (P − 1)(P + 1) = 2^(2n+1) and n = 1. An even P gives 4 | N, so N cannot be ±2. The claim therefore holds for n ≥ 2. ✓
- **Base 2, φ.** N is odd, so N = ±1 and q = 2ⁿ is a Fibonacci number in {1, 2, 8}. The claim holds for n ≥ 4, and n = 3 is a genuine exception: φ = 1.10011110…₂ has positions 4..6 equal to 111. ✓ This matches the finite check, whose only exceptions are n ∈ {1, 3}.
- **Finite check, bases 4, 5, 6 and 10, n ≤ 4000.** The only constant windows are at n = 1, plus n = 2 for √2 in base 4. Proofs in these bases need larger norm sets and more sieves. Not attempted.

## Comparison with earlier repository results

- **GF-482 (`euler_ternary_window_has_transition`).** This is the same window statement for e, but only eventually (∀ᶠ), through the smooth-23 floor. The √2/φ result is uniform for n ≥ 2 and elementary. The private lemma `ComplementaryRadixBounds.repeated_ternary_distance` already proves exactly the outer and middle distance reduction (≤ 1/3ⁿ, factor 2 when d = 1). Make it public, or move it to a shared module, and reuse it rather than duplicating it.
- **GF-461 (`BC-01`, `BC-04`).** Ridout (External input) already gives an ineffective r(n) = o(n), and Bugeaud–Evertse gives a stronger growth rate for the number of digit changes. The new result does not supersede either; its contribution is that it is effective, explicit and uses zero external inputs.
  - Consequence: there are at least ⌊log₂ N⌋ − 1 ternary digit changes among the first N digits, because the windows [2ʲ + 1, 2ʲ⁺¹] are disjoint. State it as weaker than Bugeaud–Evertse in growth but explicit.
- **`OB-02` (ternary digit 1 recurrence for √2 and φ) stays open.** A change in every window can be a 0↔2 change. Phase 56 `ternary_full_alphabet_*_iff` reduces the full alphabet to digit-1 recurrence for √2 and √8 (respectively φ and √5), and this result says nothing about that. Avoid any wording that suggests progress on OB-02.
- Phase 56/57 (`TernaryRecurs`, `ternaryDoubleCarry_sqrt_two_zero`) is consistent with the d = 1 case running through 2x, that is √8 and √5 + 1.

## Lean notes

The proof is finite integer arithmetic once the distance lemma is in place:

- the norm bound via nlinarith with |x − x′|;
- `decide` / `Int.emod` case splits for mod 3, 5 and 8;
- factorisation of powers of 3 via `Nat.dvd_prime_pow`.

The margin-1 extension additionally needs the two periodic sieves, which are feasible with `decide` over a period, after checking period lengths. A kernel proof would justify the label **Kernel-verified** for k = 0 and **Lean-supported paper proof** until the sieves are formalised.
