# Phase 52 W1-T — A ternary digit in a named quadratic orbit: the digit 1 in φ (√2 secondary)

- **Lane:** W1-T (Opus 5.5), Campaign II. **Base commit:** `8b257de`. **Date:** 2026-12-05.
- **Owned files:** this note and [`scripts/phase52_t_ternary_phi_opus.py`](../../scripts/phase52_t_ternary_phi_opus.py). No Lean file, registry entry, README, benchmark status or Hail run was touched; nothing was committed.
- **Evidence labels** follow `AGENTS.md`: `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. Existing repository results are cited by identifier with their registered status. Finite digit statistics below are finite measurements only. Cross-model review, if any follows, is not independent human peer review.
- **Bottom line.** The target (infinitely many ternary 1s in φ, the `BC-04` analogue of `OB-02`/`EOP-13`) is **not** proved and remains `Open`. Kept results: an exact sixth-band/Gray-code form of the `GF-470` triple (Theorem G), a two-of-three theorem (Theorem T), an exact level-drop law for the Zeckendorf expansions of 3ⁿ that separates φ from √2 (Theorem Z), a quantitative exclusion of every periodic `BA-232` countermodel on the actual orbit (Theorem S), and a conditional description of a hypothetical avoider (Corollary C).

## 0. Opening block

**(a) Desired conclusion.** The ternary expansion of φ = (1+√5)/2 contains the digit 1 infinitely often. Secondary target: the same for √2 (`BC-01`, `OB-02`).

**(b) Strongest established input.**
- `GF-470` (Lean-supported; F2.1 kernel-verified): C₁(N; φ) + C₁(N; φ + 1/2) + C₁(N; √5) = N for every N ≥ 0.
- `GF-473` (Paper proof): the Ostrowski readouts and carry formula of [W1-B](../phase51/w1-b-ostrowski-automata-sonnet.md), the forcing prefix `101`, and the harmonic inequality 8C₁(N; φ) ≥ N − 4L₁(N) + 3L₂(N) + cos 2πΦ₀ − cos 2πΦ_N.
- [W2-Exchange](../phase51/w2-exchange-quadratics-degree-d-astra.md) §4 (Paper proof, registered under `GF-470`): each pair of the triple that omits φ or √5 has liminf (pair count)/√N > √B, B = 110369/100000.
- Ridout 1957, Bugeaud–Evertse 2008, Adamczewski–Bugeaud 2007 (External input).

**(c) First missing implication.** From "the orbit is the true orbit (3ⁿλ mod 1)" to "the phase Φₙ returns infinitely often to [−2/3, −1/3) ∪ [1/3, 2/3)". By Theorem G this is equivalent to: the nonzero balanced-ternary digits of φ do **not** eventually alternate in sign. Every input in (b) is satisfied by some sequence whose nonzero balanced digits do eventually alternate in sign. Ridout, Liouville and complexity bounds also hold along such sequences, so none of these inputs separates the true orbit from an alternating one.

**(d) Proposed new arithmetic input.** The input that would close (c) is an *anti-alternation* statement for the signed (balanced) digits of a quadratic algebraic integer, for which Theorem G gives an exact equivalent. `GF-62` Thm 4.3 shows that mod-q polynomial forcing, the mechanism behind every √N bound in (b), can never act on signed digits of an algebraic integer (Proposition A). A proof must therefore use structure that forcing cannot see. The natural candidate is a two-place (real and 3-adic) Subspace-type estimate (Schlickewei) strong enough to control *sign patterns*, not just runs. A concrete intermediate input, still `Open`, is a lower bound ≫ √N for the nonzero balanced digits of φ. That bound would put all three pairs of the triple on the √N scale. It would **not** by itself give the target.

**(e) Smaller results worth keeping.** Theorem G, Theorem T (with its quantitative form for φ and √2), Theorem Z, Theorem S and Corollary C (§§2–6). All are `Paper proof` with exact `Finite certificate`s; Theorem S's sharpened form also uses Ridout and Adamczewski–Bugeaud as `External input`.

**(f) Closest previous attempt and the exact countermodel it admits (`BA-232`).** W1-B Theorem D (`GF-473`, `BA-232`) builds the window relaxation graph of pairs (window of Ost(N), window of Ost(3N)). It finds digit-1-avoiding cycles. The verifier (§S6) rebuilds the K = 4 graph from N < 12000 and gives the shortest explicit countermodels. Windows are written LSD-first, c₁c₂c₃c₄, and the label in brackets is the ternary digit on the outgoing edge:

```text
0010[2] -> 0101[0] -> 0010      witnesses N = 32 (32 -> 96), N = 83 (83 -> 249)
0100[0] -> 1001[2] -> 0100      witnesses N = 2, N = 19
0001[0] -> 0100[0] -> 1001[2] -> 0001   witnesses N = 5, 2, 6
```

The first cycle realises the digit word (20)^∞. Its edges are witnessed by *different* integers: 3·32 = 96 has window `0101`, but the next edge is witnessed by 83, not 96. This is the inconsistency recorded in `BA-232`. The sampled avoiding graph on nonzero windows (from 1 ≤ N < 12000; this finite scan certifies the existence of its witnessed edges/cycles without claiming every edge of the full relaxation is visited or that arbitrary walks share a common arithmetic witness) has one nontrivial strongly connected component: `{0001, 0010, 0100, 0101, 1001}`, with 9 labelled edges and 83 837 092 950 labelled avoiding walks of length 40 (positive entropy). Theorem S (§6) shows that the actual orbit follows any such cycle of length p, entered at time n, for at most n + 2p windows. For fixed period p, Ridout sharpens this to o(n), and by Adamczewski–Bugeaud (p(h)/h → ∞ for word length h) no digit tail of the actual orbit has linear complexity (excluding periodic, Sturmian and automatic digit tails, while permitting superlinear subexponential complexity). So `BA-232` survives in a sharper form.

## 1. Notation

For real x let x_n = {3ⁿx}, and let dₙ(x) = ⌊3x_{n−1}⌋ be the n-th fractional ternary digit. Write ‖t‖ for the distance from t to ℤ. C_d(N; x) counts the positions n ≤ N with dₙ(x) = d.

For φ, put λ = φ − 1 = 1/φ and use the W1-B Ostrowski set-up: q_k = F_{k+1}, δ_k = q_kλ − p_k = (−1)^k λ^{k+1} for k ≥ 1, and Zeckendorf digits c_k(N) ∈ {0, 1}. Then Φ(N) = Σ c_kδ_k ≡ Nλ (mod 1), and Φ lies in the window (−λ, λ²). Exactly, Φ(N) = Nλ − B(N) with B(N) = ⌊(N + 1)λ⌋. Write Φₙ = Φ(3ⁿ). The lowest index is k(N) = min{k : c_k = 1}. In CC-07's convention, where the smallest Fibonacci index i satisfies i ≥ 2, this is k(N) = i − 1. For √2 the same notation applies with λ = √2 − 1, Pell numbers and Pell–Ostrowski digits c_k ∈ {0, 1, 2}, starting at k = 0.

## 2. Theorem G — the sixth-band trichotomy (exact form of the `GF-470` triple)

**Theorem G (`Paper proof`; `Finite certificate` for φ and √2, positions 1..3000).** Let x be irrational and n ≥ 0. Put g_{n+1} = ⌊6‖3ⁿx‖⌋ ∈ {0, 1, 2}. Then

```math
d_{n+1}(x) = 1 ⟺ g_{n+1} = 2,\qquad d_{n+1}(2x) = 1 ⟺ g_{n+1} = 1,\qquad d_{n+1}(x + 1/2) = 1 ⟺ g_{n+1} = 0.
```

Equivalently:

1. *(balanced form)* Let t_j ∈ {−1, 0, 1} be the balanced-ternary digits of x. Then g_{n+1} = 0 iff t_{n+1} = 0. Otherwise g_{n+1} = 2 iff the next nonzero digit t_j (j > n + 1) equals t_{n+1}, and g_{n+1} = 1 iff it equals −t_{n+1}.
2. *(Gray-code form)* Write u = 2x, eₙ = dₙ(u) and Pₙ = ⌊3ⁿu⌋ mod 2. Then g_{n+1} = e_{n+1} if Pₙ is even and g_{n+1} = 2 − e_{n+1} if Pₙ is odd, and P_{n+1} ≡ Pₙ + e_{n+1} (mod 2). Thus (g_n) is the reflected ternary Gray code of 2x.

*Specialisation to φ.* Take x = φ, so u = 1 + √5. The digit 1s of φ are exactly the √5-digits 0 at positions where an even number of 1s of √5 precede, together with the √5-digits 2 where an odd number precede. The digit 1s of φ + 1/2 are the complementary choice. For example, √5 = 2.0201…₃ and φ = 1.1212…₃: position 1 has e = 0 with an even count, so φ has digit 1 there; position 3 is the same case; position 2 has e = 2 with an even count, so φ has no digit 1 there.

*Proof.* Put s = ‖x_n‖ ∈ (0, 1/2). Then x_n ∈ [1/3, 2/3) iff s > 1/3; {2x_n} ∈ [1/3, 2/3) iff 1/6 < s < 1/3; and {x_n + 1/2} ∈ [1/3, 2/3) iff s < 1/6. Since 3ⁿ is odd, {3ⁿ(x + 1/2)} = {x_n + 1/2}, and {3ⁿ·2x} = {2x_n}. Ties are impossible because x is irrational.

Balanced form. Let r_n = 3ⁿx − round(3ⁿx), so |r_n| = s. Then t_{n+1} = round(3r_n) and r_{n+1} = 3r_n − t_{n+1}. The sign of r_m is the sign of the first nonzero t_j with j > m, since r_m = 3^{m−J}(t_J + r_J) with |r_J| < 1/2. If 1/6 < |r_n| < 1/3, then r_{n+1} has the opposite sign to r_n; if |r_n| > 1/3, it has the same sign.

Gray form. Write 3ⁿx = (S + y)/2 with S = ⌊3ⁿu⌋ and y = {3ⁿu}. Then x_n = (Pₙ + y)/2. If Pₙ = 0, then ⌊3x_n⌋ = 1 iff y ≥ 2/3, i.e. e = 2. If Pₙ = 1, then ⌊3x_n⌋ = 1 iff y < 1/3, i.e. e = 0. The parity recursion follows from ⌊3^{n+1}u⌋ = 3⌊3ⁿu⌋ + e_{n+1}. ∎

*Remarks.* (i) Summing the three indicators reproves the `GF-470` triple identity for this triple. Theorem G also identifies *which* member receives each position. (ii) In the cosine coordinate w_n = cos 2π3ⁿx, which follows the Chebyshev map w ↦ 4w³ − 3w, the three cases are w ≤ −1/2, |w| < 1/2 and w > 1/2. The `GF-473` harmonic inequality is a cubic polynomial minorant of the first indicator in this coordinate. (iii) The halving transducer and the reflected Gray code are classical. The content here is the exact identification of the `GF-470` triple with the three Gray letters, which gives the carry coupling asked for in Attack 2.

## 3. Theorem T — two of the three; the arithmetic asymmetry runs against φ

**Theorem T (`Paper proof`).** For every irrational x, at most one of x, x + 1/2, 2x has only finitely many ternary 1s. In particular, at least two of φ, φ + 1/2, √5 have infinitely many ternary 1s, and at least two of √2, √2 + 1/2, √8 do.

*Proof.* If two of the three counts are finite, then by Theorem G the letters g_n are eventually constant, say g_n = c for all n ≥ n₀. Put z_n = 2‖x_n‖ ∈ [0, 1]. Then z_n ∈ I_c = [c/3, (c+1)/3), and z_{n+1} = Z(z_n), where Z is the zigzag map: 3z on I₀, 2 − 3z on I₁, 3z − 2 on I₂. Each branch is affine with slope ±3 onto [0, 1]. Remaining in I_c for m steps confines z_{n₀} to a nested cylinder of length 3^{−m}; passing to the closure of I_c gives the unique fixed point of Z on \overline{I_c}, which is 0, 1/2 or 1. Then ‖x_{n₀}‖ ∈ {0, 1/4, 1/2} and x is rational. ∎

**Quantitative form for φ and √2.**

| pair | equals | lower bound | label |
| --- | --- | --- | --- |
| C₁(φ) + C₁(φ + 1/2) | departures of √5 from digit 1 | liminf ⋯/√N > √B | Paper proof (W2-Exchange §4, under `GF-470`) |
| C₁(√5) + C₁(φ + 1/2) | departures of φ from digit 1 | liminf ⋯/√N > √B | Paper proof (same) |
| C₁(φ) + C₁(√5) | nonzero balanced digits of φ | ≥ T₃(N; φ)/2 ≫ (log N)^{3/2}(log log N)^{−1/2} | Paper proof via F2.2(4) + External input (Bugeaud–Evertse 2008) |

The √2 triple behaves in the same way: pairs omitting √2 or √8 are on the √N scale, and (√2, √8) is on the Bugeaud–Evertse scale.

**Proposition A (`Paper proof` from `GF-62` Thm 4.3; `Finite certificate` §S8).** Departures of a member z from digit 1 are the nonzero coefficients of the signed representation w_i = a_i − 1 of {z} − 1/2. The W1-A2 signed interval method needs a prime q ∤ 3 dividing every non-constant coefficient of an integer polynomial vanishing at z − 1/2, while not dividing its constant term. For z = φ + 1/2 we have z − 1/2 = φ, an algebraic integer. `GF-62` Thm 4.3 shows that no such q exists: reducing m·g modulo q gives a monic factor of positive degree, which cannot equal a nonzero constant. The verifier lists the primitive polynomials:

| member z | polynomial of z − 1/2 | forcing prime |
| --- | --- | --- |
| φ | 4X² − 5 | 2 |
| φ + 1/2 | X² − X − 1 | none |
| √5 | 4X² + 4X − 19 | 2 |
| √2 | 4X² + 4X − 7 | 2 |
| √2 + 1/2 | X² − 2 | none |
| √8 | 4X² + 4X − 31 | 2 |

**Answer to Attack 2.** The affine links √5 = 2φ − 1, φ + 1/2 = φ³/2 and φ̄ = 1 − φ produce exactly the Gray-code coupling of Theorem G. Under that coupling the three avoidance scenarios read as follows:
- φ avoids 1 ⟺ the Gray letters avoid 2 ⟺ the nonzero balanced digits of φ eventually alternate in sign.
- √5 avoids 1 ⟺ the Gray letters avoid 1 ⟺ those digits eventually have constant sign.
- φ + 1/2 avoids 1 ⟺ the Gray letters avoid 0 ⟺ eventually every balanced digit is nonzero.

The only arithmetic asymmetry the tools detect is Proposition A. It makes φ + 1/2 the member whose departures from 1 cannot be forced, i.e. the pair (φ, √5) is the weakly bounded one. Nothing singles out φ favourably, and no previously viable avoiding orbit of φ is eliminated by the triple alone.

## 4. Corollary C — what an eventual avoider must look like

**Corollary C (`Conditional`: implication proved on paper; the hypothesis is expected to be false).** Suppose dₙ(φ) ≠ 1 for all n > n₀. Then:

1. For n > n₀, the √5-digit at position n is 1 iff dₙ(φ) ≠ d_{n+1}(φ). Hence C₁(N; √5) = T₃(N + 1; φ) + O_{n₀}(1) and C₁(N; φ + 1/2) = N − T₃(N + 1; φ) + O_{n₀}(1).
2. The tail of the ternary expansion of √5 lies in the language (2* 1 0* 1)^ω: constant blocks of 2s and 0s alternate, separated by single 1s, and a block may be empty.
3. The nonzero balanced digits of φ eventually alternate in sign. Equivalently, the Gray letters g_n lie in {0, 1}.
4. Every run of a single Gray letter that starts at position n has length o(n) (Ridout, External input). A run of 0s is a run of ‖3^m φ‖ < 1/6, which forces ‖3^n φ‖ < 3^{−ℓ}. A run of 1s keeps x_m near ±1/4, which forces ‖4·3^n φ‖ < 3^{1−ℓ}. Both C₁(N; √5) and N − C₁(N; φ + 1/2) are ≫ (log N)^{3/2}(log log N)^{−1/2} (Bugeaud–Evertse, External input).

*Proof.* For (1): if d_{n+1} = 0 and d_{n+2} ∈ {0, 2}, then 2x_n mod 1 ∈ [1/3, 2/3) iff d_{n+2} = 2. The case d_{n+1} = 2 is symmetric. (2) is the Gray form of Theorem G with the letter 2 excluded. (3) is the balanced form. For (4), apply Ridout to 3ⁿφ and to 3ⁿ·4φ. ∎

## 5. The Lucas-shift law and Theorem Z (level-drop law for Zeck(3ⁿ))

The multiplier 3 is a Lucas number: 3 = L₂ = φ² + φ^{−2}. Hence

```math
3q_k = q_{k+2} + q_{k-2}\ (k ≥ 1,\ q_{-1} = 0),\qquad 3δ_k = δ_{k+2} + δ_{k-2}\ (k ∈ ℤ),\qquad δ_{-1} = -1.
```

So multiplying by 3 sends the Zeckendorf word c to the unnormalised word e_k = c_{k−2} + c_{k+2} with digits in {0, 1, 2}, and 3Φ(N) − Φ(3N) is the integer carry J(N) of W1-B Theorem C. Iterating gives the binomial–Lucas expansion

```math
3^n = \sum_{0 ≤ j < n/2} \binom{n}{j} L_{2n-4j} + [n\ \text{even}]\binom{n}{n/2},
```

and, since L_{2s}λ = L_{2s−1} + √5λ^{2s},

```math
3^nλ ≡ \sqrt5 \sum_{s ≡ n\ (2),\ 1 ≤ s ≤ n} \binom{n}{(n-s)/2} λ^{2s} + [n\ \text{even}]\binom{n}{n/2}λ \pmod 1.
```

Status: `Paper proof`; `Finite certificate` for n ≤ 300, k ≤ 300 and k ∈ [−12, 60]. Assessment: binomial weights much larger than 1 multiply irrational numbers, so this expansion yields no reduction modulo 1 and no occurrence statement. What the unit structure does give is the following exact law.

**Theorem Z (`Paper proof`; `Finite certificate`: all N < 60000 and N = 3ⁿ, n ≤ 1500).**
- *Golden system.* For every N ≥ 1 with k = k(N): sign Φ(N) = (−1)^k and λ^{k+2} < |Φ(N)| < λ^k. If k ≥ 5, then Φ(3N) = 3Φ(N) and k(3N) ∈ {k − 2, k − 4}. The value k(3N) = k − 2 occurs iff |Φ(N)| < λ^{k−2}/3.
- *Pell system (√2).* The same band law holds, with k counted from index 0. If k ≥ 3, then k(3N) ∈ {k, k − 2}, and both values occur.

*Proof.* By the W1-B order lemma, Φ(N) = δ_k(1 − λt) with t in the post-nonzero tail range [−1, λ]. So 1 − λt ∈ [λ, φ], giving the band (λ^{k+2}, λ^k), open because endpoints need infinite strings. For k ≥ 5 we have 3λ^k ≤ 3λ⁵ < λ², so 3Φ stays in the window and Φ(3N) = 3Φ(N). Since 3λ² > 1 and 3 < φ⁴, the band of 3Φ is strictly above level k and below level k − 4. Same-parity bands tile, and the sign is preserved, so k(3N) ∈ {k − 2, k − 4}; a value on the common boundary would be an endpoint, which is excluded. For Pell, (1 + √2)² ≈ 5.83 > 3, so 3|Φ| can stay in the same band. ∎

Census over N < 60000: golden drops of 2 occur 6960 times and drops of 4 occur 1793 times; Pell keeps the level 1180 times and drops it by 2 4850 times.

**Corollary Z (actual orbit).**
- *Monotone excursions (`Paper proof`).* While k(3ⁿ) ≥ 5 it decreases strictly, by 2 or 4 per step. It can rise only from a value ≤ 4. An excursion above level 4 that starts at level k lasts at most (k − 3)/2 steps.
- *Ceilings.* Liouville (`Paper proof`) gives k(3ⁿ) < log_φ(√5·3ⁿ + 1/2). Ridout (`External input`) gives k(3ⁿ) = o(n).
- *Digit link.* A ternary 1 at position n + 1 of φ forces k(3ⁿ) ∈ {1, 2}, because |Φₙ| > 1/3 > λ³.
- *Finite measurement.* For n ≤ 1500 the histogram of k(3ⁿ) for k = 1, 2, …, 14 is 563, 365, 210, 135, 85, 70, 23, 23, 7, 8, 4, 6, 1, 1; the maximum is 14, at n = 683.

The contrast with Pell is structural. The golden low-end level must move under ×3 because the band ratio φ² ≈ 2.618 is less than 3, whereas the Pell level can stall. This is the sense in which φ is the sharper target. It still yields no occurrence statement, because the level-1 and level-2 bands contain both digit-1 and non-1 phases.

## 6. Theorem S — no periodic `BA-232` countermodel can be shadowed

Let w_K(m) be the LSD-first K-window of Ost(3^m).

**Theorem S (`Paper proof`; constants and runs are `Finite certificate`s).** Take K ≥ 4 for φ, or K ≥ 3 for √2. If w_K(m + p) = w_K(m) for every m with n ≤ m < n + ℓ, where p ≥ 1, then ℓ ≤ n + p. Consequently, the actual window walk follows a closed walk of length p of any relaxation graph, starting at time n, for at most n + 2p consecutive windows.

*Proof (φ).* Equal K-windows give |Φ_{m+p} − Φ_m| < ε = λ^K, because the two normalised tails differ by at most λ^{K+2}(1 + φ) = λ^K. With Q = (3^p − 1)3ⁿ, this means ‖3^jQλ‖ < ε ≤ λ⁴ < 1/6 for 0 ≤ j < ℓ. Since ‖3t‖ = 3‖t‖ whenever ‖t‖ < 1/6, we get ‖Qλ‖ < ε·3^{1−ℓ}.

On the other hand, the norm gives |Φ·Φᶜ| ≥ 1 with Φᶜ = Φ − Q√5, so ‖Qλ‖ > 1/(√5Q + 1/2). Combining, 3^{ℓ−1} < ε√5·3^{n+p} + ε/2 < 3^{n+p}, because 1 − √5λ⁴ > λ⁴/2.

For √2, take ε = √2λ^K with K ≥ 3 and use Φᶜ = Φ − 2√2Q; the needed inequality 1 − 2√2ε > ε/2 holds. K = 4 and K = 3 are the least window lengths passing this sufficient width test (§S5). ∎

**Sharpened forms (`External input`).**
- *Ridout:* for each fixed period p, ‖(3^p − 1)3ⁿφ‖ > 3^{−εn} for large n, so ℓ ≤ εn + 1 (i.e., ℓ = o(n) for fixed p).
- *Adamczewski–Bugeaud 2007:* the subword complexity of the ternary expansion of φ satisfies p(h)/h → ∞ as word length h → ∞. Hence no digit tail of the actual walk has linear complexity (excluding every eventually periodic, Sturmian or automatic avoiding digit tail, while leaving superlinear subexponential walks open).

**Finite measurement.** For n ≤ 1500 and p ≤ 12, the longest equal-window runs are short (ℓ ≤ 7 for φ, ℓ ≤ 9 for √2), far below n + p. The actual walk follows the three explicit cycles of §0(f) for at most 3, 5 and 6 consecutive windows.

**Residual barrier.** The avoiding component has positive entropy. The exclusions above remove only its zero-entropy and linear-complexity walks. This is the sharper form of `BA-232` stated in §0(f).

## 7. Forcing prefixes on the actual orbit (finite measurement)

The W1-B prefixes `101`, `10001`, `010101` and `100000` are re-certified as forcing ternary 1 by exact interval arithmetic in ℚ(√5). The interval for `101` is −λ² − λ⁴ + λ⁵·[−1, λ], whose left end is exactly −λ. For n ≤ 1500 the digit 1 occurs at 505 positions. Each of them has a forcing low-end prefix of length at most 16; the distribution of minimal lengths is

| minimal forcing length | 3 | 5 | 6 | 8 | 11 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| positions | 240 | 72 | 130 | 56 | 2 | 4 | 1 |

The prefix `101` itself occurs at 240 exponents. These counts are measurements on a finite range. Infinitely many returns of 3ⁿ to the `101` cylinder remain `Open`.

## 8. √2 (secondary target)

- *Transfers:* Theorem G and Theorem T for the triple (√2, √2 + 1/2, √8); the √N pair bounds; Theorem S with K = 3.
- *Does not transfer:* 3 is not a Pell–Lucas unit sum. The relevant identity is 3 = (δ² + δ^{−2})/2, with δ = 1 + √2, and the factor 1/2 breaks integrality. The level-drop law therefore weakens to k(3N) ∈ {k, k − 2}, with stalls occurring 1180 times in the census.

So √2 gives no sharper route; φ remains the better-structured target.

## 9. Attack-by-attack verdicts

1. **×3 on Zeckendorf words, units, Pisano periods, synchronised carries.**
   - Exact laws obtained: the Lucas-shift law, the binomial–Lucas expansion and Theorem Z.
   - Pisano: residues of 3ⁿ modulo F_m or modulo 3^k fix no low window (W1-B §3.3). The identity v₃(F_{4j}) = 1 + v₃(j) only produces convergents with 3-power factors in the denominator, which are useless at the scale of 3^{−n}.
   - Norm: m_n = 9ⁿ − 3ⁿB − B² = x_n(3ⁿ√5 − x_n), with B = ⌊3ⁿλ⌋, is a positive integer and m_n ≡ −B² (mod 3ⁿ). Reading the low digits of this exact identity couples the digits at positions near n with the digits near 2n. We found no way to make the coupling exclude the {0, 2} tails it would need to exclude.
   - Verdict: no contradiction with eventual avoidance.
2. **F2.1 asymmetry.** The exact coupling is Theorem G. The only arithmetic asymmetry is Proposition A, and it disfavours the pair (φ, √5). See §3.
3. **Actual-orbit theorems.** Theorem S eliminates every periodic and every linear-complexity `BA-232` countermodel digit tail on the true orbit, with explicit bound n + 2p; for fixed period p, Ridout sharpens it to o(n). Theorem Z is an exact structural law. It is valid for every N and is applied here to Zeck(3ⁿ) (signed band checked on exponents 0..599, level drops on consecutive powers through exponent 1,500; sixth-band/Gray checked on 3,000 positions and balanced next-nonzero on 2,999); it is elementary given the W1-B order lemma. Corollary C describes any hypothetical avoider exactly. None of these reaches a positive-entropy avoider.

## 10. Evidence ledger

| statement | label |
| --- | --- |
| Theorem G (sixth-band, balanced and Gray forms; halving parity law) | Paper proof; Finite certificate (φ, √2, positions 1..3000) |
| Theorem T (two of three, any irrational x) | Paper proof |
| quantitative pair bounds for φ and √2 | Paper proof (W2-Exchange / `GF-470`); External input (Bugeaud–Evertse) for the (φ, √5) and (√2, √8) pairs |
| Proposition A (no forcing for φ + 1/2, √2 + 1/2) | Paper proof (`GF-62` Thm 4.3); Finite certificate (table) |
| Corollary C | Conditional (implication by paper proof; Ridout and Bugeaud–Evertse as External input) |
| Lucas-shift law, binomial–Lucas expansion | Paper proof; Finite certificate |
| Theorem Z and its Pell contrast | Paper proof; Finite certificate (N < 60000 and powers, n ≤ 1500) |
| Corollary Z: Liouville ceiling / Ridout o(n) | Paper proof / External input (Ridout 1957) |
| Theorem S | Paper proof; Finite certificate (constants, window widths, runs) |
| Theorem S sharpened forms | External input (Ridout 1957; Adamczewski–Bugeaud 2007) |
| explicit `BA-232` cycles, positive-entropy component, shadowing runs, prefix census, digit counts | Finite certificate (finite measurements only) |
| infinitely many ternary 1s in φ, √2, φ + 1/2 or √5 individually | Open |
| ≫ √N lower bound for nonzero balanced digits of φ (pair (φ, √5)) | Open |

No benchmark status changes. `OB-02` and the `BC-04` ternary occurrence question remain `Open`.

## 11. Replay receipt

```text
python -I -B  scripts/phase52_t_ternary_phi_opus.py
python -I -B -O scripts/phase52_t_ternary_phi_opus.py
```

- Windows, CPython 3.13.13, base commit `8b257de`. Both runs exit 0 in about 5 s with 56 named checks passed and 0 failed.
- The two stdout streams are byte-identical, 2873 bytes, SHA-256 `2aef0816229ab8d11a6707ae4e9a78312778a242c82c2013067a7436d72c0dc8`.
- Script SHA-256: `7e6a4631cd0b8a8fcf93a4fd5a449651936603176123021f1f595b3afa8e1a41`.
- The script uses only `int`, `fractions.Fraction`, `math.isqrt` and `math.comb`. Its embedded AST audit rejects float or complex literals, true division, `assert`, `float`/`complex`/`eval`/`exec`, and imports outside `ast`, `sys`, `fractions` and `math`; the audit is clean.
- Not run on Hail; this lane was instructed not to use it.

Sources: [W1-B](../phase51/w1-b-ostrowski-automata-sonnet.md), [R1-BC2W review](../phase51/r1-bc2w-anthropic-review-astra.md), [W1-F F2.1/F2.3](../phase51/w1-f-synthesis-obligations-neon.md), [W2-Exchange §§4–5](../phase51/w2-exchange-quadratics-degree-d-astra.md), [GF-62 source](../phase27/algebraic-quadratic-representations.md); D. Ridout, *Mathematika* 4 (1957) 125–131; Y. Bugeaud and J.-H. Evertse, *Acta Arithmetica* 133 (2008) 221–250 (Theorem 3.1); B. Adamczewski and Y. Bugeaud, *Ann. of Math.* 165 (2007) 547–565 (all External input). Repaired after cross-provider review `r1-tl2w2-review-astra.md` (Accept with minor fixes).
