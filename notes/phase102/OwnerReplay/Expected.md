# Independent expected propositions before source comparison

These are mathematical types from the assignment, dispatch and previous consumer.
Names, binder order, number domains where unspecified and packaging are provisional.
Let μ be a probability measure on ℝ, I = I(1/2), and T range over persistent extreme,
ordinary extreme, persistent star and ordinary star trial indices at tolerance 1/2.
Write R(T,x) = (log T(x,N)/N) indexed by N in the extended reals.
Use positive trial numbers j through floor(exp(qN)). Define

* E(μ,L) := ∀ q : ℚ, 0 < q < I → ∑ N μ{ x | ∃ j in prefix, extreme(L j,x,N) > 1/2 } < ∞.
* S(μ,L) := ∀ q : ℚ, I < q → ∑ N μ{ x | ∀ j in prefix, star(L j,x,N) ≤ 1/2 } < ∞.

1. ∀ μ L, E(μ,L) → ∀ᵐ x ∂μ, ⋀ T, I ≤ liminf R(T,x).
2. ∀ μ L, admissible L → E(μ,L) → S(μ,L) → ∀ᵐ x ∂μ, ⋀ T, R(T,x) → I.
3. ∀ μ, E(μ,j ↦ j+1) → S(μ,j ↦ j+1) → ∀ᵐ x ∂μ, ⋀ T, R(T,x) → I for consecutive base endpoints.
4. ∀ B : Finset ℕ, ∀ H K N : ℕ, H ≥ 4K+2 → (∀ b ∈ B, H ≤ b) →
   #{(b,c) ∈ B² | ∃ two nonzero integer rows with coefficients bounded by K,
   times below N and maximum time d ≥ 2, |row₁(b)+row₂(c)| < H^(d−1)}
   ≤ 2(1+32K)K²N² #B.
5. ∀ n : ℕ, Odd n → [Y⁰](h(Y)h(Y⁻¹))^n = 0 over F₇, h = 1+2Y+2Y²−2Y³+Y⁴.
6. ∀ r : ℤ, ∀ f g : F₇[Y,Y⁻¹], Λᵣ(f g⁷) = Λᵣ(f) g, [Yⁱ]Λᵣ(f) = [Y^(7i+r)]f.
7. ∀ N d B L increments, 1 ≤ d ≤ N → LB ≤ √N →
   (∀ j < L, increment j ≤ d ∧ increment j ≤ N/2^j+B) →
   10d + ∑ j<L increment j ≤ 15√(Nd).
8. ∀ finite product layers with Fourier bound C exp(−100√log |k|),
   separation |k| ≥ exp(Nd/16) off zero and expansion cost ≤ 30√(Nd),
   |integral − zero coefficient| ≤ C exp(−4√(Nd)) times reference mass.

The last two types need concrete layer and cost interfaces. No claim about a law at 13.
