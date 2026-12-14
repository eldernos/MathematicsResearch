# Phase 66 · Repair of T1 Theorem 4.2 (Euler-tail Möbius cousin): accepted scope, hybrid 2-adic/3-adic version, ratio pinned to (4k+2, 4k+3)

- **Scope.** This note repairs T1 §4.2 (Theorem 4.2 and the "Consequence for coupled Padé attacks" paragraph) and nothing else. No repository edits, commits or delegates. Evidence labels follow the project scheme. The finite checks in §6 are finite measurements. Cross-model analysis is not independent human peer review.
- **Status of `OB-16` / `BC-16`.** Unchanged (`Open`). The cousin is a rational Möbius image of *e*, not *e*. It bounds what *Padé-only* arguments can prove. It proves nothing about *e*.

## 1. What was wrong in T1 Theorem 4.2

1. **Parity claim over-stated.** Item 4 asserted "exact parity constancy (Thm. 3.3) … for all *j* ≥ *k*". Theorem 3.3(2) is an implication whose hypothesis is eventual `1`-avoidance. The cousin *x′* is only built to be `1`-free on the chosen word. Constancy of *A′ₖ,ᵢ* mod 2 therefore holds **only on the indices carried by the word**. Nothing is claimed for *x′* beyond them, and *x′* may have `1`s after the word. The same applies to "all C1 inequalities". The C1 avoidance bands hold on the word indices only. The Padé inequalities, the determinant, the recurrence and the coupling (⋆) are unconditional and hold for all *j* ≥ *k*.
2. **Window boundaries move.** The ranges *I*ⱼ = {*i* : *Q*ⱼ ≤ 6·3ⁱ < *Q*ⱼ₊₁} are defined by the denominators. Changing *Q*ₖ₊₁ to *Q′*ₖ₊₁ moves the top boundaries of *I*ₖ, …, *I*ₖ₊ₘ₋₁. T1 proved the word on the **actual** window [*i*₀, *i*₁] but built *Q′*ⱼ whose own windows differ. The proof uses 6·3^{*i*₁} < *Q*ₖ₊ₘ, which is not 6·3^{*i*₁} < *Q′*ₖ₊ₘ.
3. **Ratio not preserved.** T1 used *c* ∈ {0, …, 29}, so *Q′*ₖ₊₁/*Q*ₖ ∈ (4*k*+2, 4*k*+32). The original ratio lies in (4*k*+2, 4*k*+3). The mod-30 matching, which costs the large *c*, was the only reason for the loss. It is avoidable (§3).
4. **Smaller points.** "Fixed *m*, all large *k*" does not give the claimed "*m* = *o*(*k*)" without explicit uniformity (§3 gives it). That *x′* is a Möbius image of *e* needs a line: (*Qₖ*, *Qₖ*₊₁) and (*Eₖ*, *Eₖ*₊₁) have determinant ±2, so they are independent over ℚ. Hence *Q′*ⱼ = α*Q*ⱼ + β*E*ⱼ and *E′*ⱼ = γ*Q*ⱼ + δ*E*ⱼ with rational coefficients, and *E′*ⱼ/*Q′*ⱼ → (γ + δ*e*)/(α + β*e*). The determinant 2(−1)ʲ forces αδ − βγ = 1.

## 2. Notation

Fix *k* ≥ 2, *q* := *Q*ₖ and *m* ≥ 1. Put *i*₀ := min *I*ₖ, i.e. 6·3^{*i*₀−1} < *q* ≤ 6·3^{*i*₀}. Let *u*ⱼ, *v*ⱼ (*j* ≥ *k*) solve *V*ⱼ₊₁ = (4*j*+2)*V*ⱼ + *V*ⱼ₋₁ with (*u*ₖ, *u*ₖ₊₁) = (1, 4*k*+2) and (*v*ₖ, *v*ₖ₊₁) = (0, 1). A cousin with *Q′*ₖ = *q* and *Q′*ₖ₊₁ = (4*k*+2)*q* + *r* (0 < *r* < *q*) has *Q′*ⱼ = *q*(*u*ⱼ + *v*ⱼ*r*/*q*). Hence *q·uⱼ* < *Q′*ⱼ < *q*(*u*ⱼ + *v*ⱼ). The actual *e* has the same form with *r* = *rₑ* := *Q*ₖ₊₁ − (4*k*+2)*q*. Define the **common top index**

> *i*₁⁻ := max{*i* : 6·3ⁱ < *q·u*ₖ₊ₘ}, *L* := *i*₁⁻ − *i*₀ + 1.

**Lemma W (windows).** (a) For every *r* ∈ (0, *q*) and every *j* ∈ [*k*+1, *k*+*m*]: *vⱼ*/*uⱼ* ≤ 1/(4*k*+2), so *Q′*ⱼ/*Q*ⱼ ∈ ((4*k*+3)/(4*k*+2))^{±1} ⊂ (1/3, 3). (b) Each boundary of *I*ⱼ and *I′*ⱼ differs by at most one index. The union *I′*ₖ ∪ … ∪ *I′*ₖ₊ₘ₋₁ contains [*i*₀, *i*₁⁻], and so does the actual union, up to the last index. The index *i*₀ is identical, because *Q′*ₖ = *Q*ₖ. (c) 3^L < 3*u*ₖ₊ₘ ≤ 3(4(*k*+*m*))ᵐ.
*Proof* (`Paper proof`). (a) The ratio *v*ⱼ/*u*ⱼ is a mediant of *v*ⱼ₋₁/*u*ⱼ₋₁ and *v*ⱼ₋₂/*u*ⱼ₋₂, starting from 0 and 1/(4*k*+2). (b) The ratio in (a) is below 3, so at most one value 6·3ⁱ lies between *Qⱼ* and *Q′*ⱼ. (c) 3^{*i*₀} ≥ *q*/6 and 3^{*i*₁⁻} < *q·u*ₖ₊ₘ/6. ∎

T1's honest limit stands. A same-window statement with *exactly equal* boundaries is **not** claimed. It would need *r* confined to the side of every threshold 6·3ⁱ/*q* = *u*ⱼ + *v*ⱼρ that contains *rₑ*/*q*. Since only |*Q*ⱼ − 6·3ⁱ| ≥ 1 is known, that side can be arbitrarily short. Lemma W(b) is the correct substitute.

## 3. Accepted results

Throughout, *M* is a multiple of 6 with gcd(*M*, *q*) = 1. Here *M* = 2ᵃ3ᵃ·(anything coprime to *q*) is allowed, and the condition holds automatically for 2ᵃ3ᵃ because gcd(*Qₖ*, 6) = 1. A "cousin" is a pair of integer sequences (*Q′*ⱼ, *E′*ⱼ)ⱼ≥ₖ with *Q′*ₖ = *q*, 4*k*+2 < *Q′*ₖ₊₁/*q* < 4*k*+3 and the Euler recurrence for *j* ≥ *k*+1.

**Theorem R (hybrid cousin; `Paper proof` modulo External input K below).**
Let *M* and *m* satisfy *M*·3^L ≤ *q*^{1/2−2ε} and *m* ≤ *k*/8, with *k* ≥ *k*₀(ε). For **every** word *w* ∈ {0, 1, 2}^L (in particular every `1`-free word in {0, 2}^L) there are integers *r*, *E′*ₖ and a cousin with:

1. *Q′*ₖ = *Q*ₖ, *Q′*ₖ₊₁ = (4*k*+2)*q* + *r*, 0 < *r* < *q*, so **4*k*+2 < *Q′*ₖ₊₁/*Q*ₖ < 4*k*+3**.
2. **(*Q′*ⱼ, *E′*ⱼ) ≡ (*Q*ⱼ, *E*ⱼ) (mod *M*) for all *j* ≥ *k*.** In particular (*M* even) every *E′*ⱼ and *Q′*ⱼ is odd, gcd(*Q′*ⱼ, *E′*ⱼ) = 1, the mod-6 pattern of *Q′*ⱼ is that of *Q*ⱼ, and 2-adic and 3-adic data are matched to precision *M*.
3. *Q′*ⱼ*E′*ⱼ₊₁ − *Q′*ⱼ₊₁*E′*ⱼ = 2(−1)ʲ for all *j* ≥ *k*. The limit *x′* = lim *E′*ⱼ/*Q′*ⱼ is an irrational element of (γ + δ*e*)/(α + β*e*) with αδ − βγ = 1 (rational entries), and (−1)ʲ(*Q′*ⱼ*x′* − *E′*ⱼ) ∈ (0, 2/*Q′*ⱼ₊₁) for all *j* ≥ *k*.
4. dᵢ₊₁(*x′*; 3) = *w*ᵢ₋ᵢ₀ for *i*₀ ≤ *i* ≤ *i*₁⁻ (zero `1`s when *w* is `1`-free). By Lemma W, this word sits inside the cousin's own *I′*ₖ ∪ … ∪ *I′*ₖ₊ₘ₋₁ and inside the actual union up to at most one index.
5. **Scope of parity (corrected).** Let *A′*ⱼ,ᵢ = (3ⁱ*E′*ⱼ) mod *Q′*ⱼ. If *w* is `1`-free, then *A′*ₖ,ᵢ mod 2 is a single constant ρ′ on {*i* ∈ [*i*₀, *i*₁⁻] : 6·3ⁱ < *Q′*ₖ₊₁}. The same ρ′ holds for *A′*ⱼ,ᵢ at every *j* ∈ [*k*, *k*+*m*−1] on *i* ∈ *R′*ⱼ ∩ [*i*₀, *i*₁⁻], since (⋆) gives *A′*ⱼ₊₁,ᵢ ≡ *A′*ⱼ,ᵢ (mod 2). This is a consequence of the word and not an extra constraint. Both values of ρ′ are attainable, because ρ′ ≡ 1 + #{`1` among the first *i*₀ digits of *x′*} and the prefix is free. This needs the parity refinement in step (iv) of the proof, with the same error term and a main term halved. **No parity, avoidance or Cantor-band statement is made for *i* > *i*₁⁻ or for *i* < *i*₀.**

*Proof.* Put ε₀ = (−1)ᵏ and λ := 2(−ε₀)·3^{*i*₀} mod *q*.

(i) *Reduction to a count.* Take any integer *r* ∈ [1, *q*−1] with gcd(*r*, *q*) = 1 and *r* ≡ *rₑ* (mod *M*). Let *Ēₖ* := 2(−1)^{k+1}·*r*⁻¹ mod *q*, so that *rĒₖ* ≡ 2(−1)^{k+1} (mod *q*). Put *A*₀ := (3^{*i*₀}*Ēₖ*) mod *q* = λ·*r*⁻¹ mod *q*. We need *A*₀ ∈ *J* := [⌈*Wq*/3^L⌉ + 1, ⌈(*W*+1)*q*/3^L⌉ − 1], where *W* is the integer with base-3 digits *w*. Then |*J*| ≥ *q*/3^L − 3.

(ii) *Lift.* By CRT (*q* and *M* coprime), pick *E′*ₖ ≡ *Ēₖ* (mod *q*) and *E′*ₖ ≡ *Eₖ* (mod *M*), and make it odd by adding *qM* if needed. Set *Q′*ₖ₊₁ = (4*k*+2)*q* + *r* and *E′*ₖ₊₁ := (*Q′*ₖ₊₁*E′*ₖ + 2ε₀)/*q*. This is an integer since *rĒₖ* ≡ 2(−1)^{k+1}. It satisfies the determinant *qE′*ₖ₊₁ − *Q′*ₖ₊₁*E′*ₖ = 2ε₀. Reducing mod *M*, with *r* ≡ *rₑ*, *E′*ₖ ≡ *Eₖ* and *q* invertible, gives *E′*ₖ₊₁ ≡ *E*ₖ₊₁ and *Q′*ₖ₊₁ ≡ *Q*ₖ₊₁. The recurrence then propagates items 2 and 3 to every *j*. Oddness: *M* is even, so *Q′*ⱼ ≡ *Q*ⱼ and *E′*ⱼ ≡ *E*ⱼ (mod 2). The sequences are positive and increasing. Item 3 follows from the alternating series *x′* − *E′*ₖ/*q* = Σⱼ≥ₖ 2(−1)ʲ/(*Q′*ⱼ*Q′*ⱼ₊₁), whose terms decrease. That *x′* is irrational follows from *Q′*ⱼ → ∞ with *Q′*ⱼ*x′* − *E′*ⱼ ≠ 0 for every *j*.

(iii) *Digits.* 6·3^{*i*₀−1} < *q* gives 2·3^{*i*₀} < *q*. Hence |3^{*i*₀}(*x′* − *E′*ₖ/*q*)| < 2·3^{*i*₀}/(*qQ′*ₖ₊₁) < 1/*Q′*ₖ₊₁ < 1/*q*. So {3^{*i*₀}*x′*} ∈ (*W*/3^L, (*W*+1)/3^L) when *A*₀ ∈ *J*, which fixes dᵢ₊₁(*x′*; 3) for *i*₀ ≤ *i* < *i*₀ + *L*.

(iv) *Existence (counting).* Writing *y* := *A*₀ ∈ *J* and *x* := *r*, we need
 N := #{(*x*, *y*) : 1 ≤ *x* < *q*, *x* ≡ *rₑ* (*M*), *y* ∈ *J*, *xy* ≡ λ (*q*)} > 0.
(Coprimality of *x* with *q* is automatic.) Write *x* = *x*₀ + *Ms*, 0 ≤ *s* < *S* ≈ *q*/*M*, and expand the indicator functions of *s* and *y* in additive characters mod *q*. Substituting *z* = *x*₀ + *Ms* gives Kloosterman sums *K*(*a*M⁻¹, *b*λ; *q*) with (*a*M⁻¹, *b*λ, *q*) = (*a*, *b*, *q*). External input K (below) gives
 N = (*q*/*M*)·(|*J*|/*q*)·(φ(*q*)/*q*) + O_ε(*q*^{1/2+ε}),
with the implied constant independent of *M*. The main term is ≥ *q*^{1−}·(*M*3^L)⁻¹/ loglog *q*, which beats *q*^{1/2+ε} under the hypothesis *M*·3^L ≤ *q*^{1/2−2ε}. For the parity refinement in item 5, add the condition *y* ≡ ρ″ (mod 2). Replace the *y*-interval by an arithmetic progression of difference 2 and *J* by length |*J*|/2. The error term is unchanged. (v) Lemma W(c) with *m* ≤ *k*/8 and *Q*ₖ ≥ *k*! gives 3^L ≤ *q*^{1/4}, so the hypothesis reads *M* ≤ *q*^{1/4−2ε}, which allows 2ᵃ3ᵃ with *a* up to ≈ 0.13·log *q*/log 6 ~ *ck* log *k*. ∎

**External input K** (`External input`; statement used, not re-proved here). For *q* ≥ 1, integers *m*, *n*, and *c* the Kloosterman sum *S*(*m*, *n*; *c*) = Σ_{*x* mod *c*, (*x*,*c*)=1} *e*((*mx* + *n x̄*)/*c*) obeys the Weil–Estermann bound |*S*(*m*, *n*; *c*)| ≤ τ(*c*)(*m*, *n*, *c*)^{1/2}*c*^{1/2}. Consequently, lattice points on the modular hyperbola *xy* ≡ λ (mod *q*), gcd(λ, *q*) = 1, in a box have the expected count with error O_ε(*q*^{1/2+ε}).
**Source verification** (I did only a web search for existence; page-level theorem numbers were **not** checked):
- Weil, *On some exponential sums*, PNAS 34 (1948), for prime moduli.
- Estermann, *On Kloosterman's sum*, Mathematika 8 (1961), for composite moduli. This is cited from memory and not re-fetched.
- Shparlinski, *Modular hyperbolas*, survey, arXiv [1103.2879](https://arxiv.org/pdf/1103.2879). The search snippet quotes |*K*ₘ(*r*, *s*)| ≤ (*m* gcd(*r*, *s*, *m*))^{1/2+o(1)} and the box counts of the form used here.
- Convex-hull paper, arXiv [1012.1444](https://arxiv.org/pdf/1012.1444). Its snippet says the box-count asymptotic is immediate from the Weil bound, and that the cited reference treats λ = 1 and extends to gcd(λ, *q*) = 1.

The twist by the progression *x* ≡ *x*₀ (mod *M*) and the interval *s* ∈ [0, *S*) is the substitution in (iv). I did not locate this exact form in the literature. It is a routine completion, but it is **my derivation**. A reader must check it, or replace it by the cited box-count with a Fourier expansion of 1_{*x*≡*x*₀ (*M*)} over characters mod *M* (combined modulus *Mq*, giving an error of order (*Mq*)^{1/2+ε}, and a stricter hypothesis *M*²3^L ≤ *q*^{1−}). Either way the theorem needs only *M*·3^L ≤ *q*^{1/2−} or the stricter variant.

**Theorem R₀ (elementary fallback; `Paper proof`, zero external inputs).** T1's sieve proof, corrected. Fix *M* as above (any *M* ≤ *k*) and *m* ≤ *k*/8. For all large *k* and all *w* ∈ {0, 1, 2}^L there is a cousin satisfying items 2–5 of Theorem R and *Q′*ₖ = *Q*ₖ, but with *Q′*ₖ₊₁/*Q*ₖ ∈ (4*k*+2, 4*k*+2+*M*) instead of (4*k*+2, 4*k*+3).
*Proof.* Choose *A*₀ ∈ *J* with gcd(*A*₀, *q*) = 1 by the Möbius count of T1 §4.2. This needs *q*/3^L − 3 ≥ 2^{ω(*q*)}(ω(*q*) + 1), true for large *k*. Set *Ēₖ* := 3^{−*i*₀}*A*₀ mod *q*, lift *E′*ₖ by CRT as in (ii) and take *r* by the determinant. Let *c* ∈ [0, *M*−1] be the unique value with (4*k*+2+*c*)*q* + *r* ≡ *Q*ₖ₊₁ (mod *M*). Then *Q′*ₖ₊₁ := (4*k*+2+*c*)*q* + *r*. Items 2–4 follow as in Theorem R, and Lemma W holds with *M* ≤ *k* because *Q′*ⱼ/*Q*ⱼ stays within ((4*k*+2+*M*)/(4*k*+2))^{±1} ⊂ (1/3, 3). ∎ This recovers T1's result with 30 replaced by *M*. The loss of the (4*k*+2, 4*k*+3) ratio is the price of avoiding Kloosterman sums.

**Corollary (what a Padé-only argument cannot do; label `Paper proof` + `External input K`).** For *s* ∈ {1, 2, 8} (any unit mod *q*), replace 6·3^{*i*₀−1} < *q* by 6*s*·3^{*i*₀−1} < *q* and *A*₀ by (*s*3^{*i*₀}*E′*ₖ) mod *q*. The proof of Theorem R is unchanged, since *s* is invertible mod *q*. Hence for *s·x′* the same freedom holds: any word of length *L* ≲ *m* log₃(4*k*) in the digits of *sx′* occurs together with all the invariants listed in items 1–3 (to precision *M* in the 2-adic/3-adic sense), the Padé determinant and error inequalities, the coupling (⋆), and (on the word) the parity law. So no argument that uses **only** Euler's recurrence, the determinant 2(−1)ʲ, the Padé error bounds, residues of *Qⱼ*, *Eⱼ* modulo 2ᵃ3ᵃ for a ≲ *ck* log *k*, and the size ratio *Qₖ*₊₁/*Qₖ* ∈ (4*k*+2, 4*k*+3) can force a ternary `1` in *e*, *2e* or *8e* on *m* ≤ *k*/8 consecutive ranges. This supersedes T1's "Consequence" paragraph.
The residual information that the cousin does not share with *e* is **the actual residue *Q*ₖ₊₁ mod *Q*ₖ** (equivalently *Eₖ* mod *Qₖ*), i.e. the exact value *rₑ*, not its class mod *M*. T1 §6 "falsifiable step 2" is answered *negatively* for the 2-adic/3-adic invariants *Qₖ* mod 2ᵃ3ᵃ, *a* ≤ *ck* log *k*: they cannot, alone, constrain *A*ₖ,ᵢ mod 2 on a range. They are matched exactly by cousins whose word realises either parity.

## 4. Cross-check with T2 (the 1/4 threshold) and Appendix C1

- **C1 as stated** (|*u*ₚ| = 1/3 − 3^{−*h*}|*u*ₚ₊ₕ| at successive 1/4-hits) is false. Both T1 §2.2 and T2 §1 give the same counterexample family, 0.02022… with `1` absent. T2 uses *y* = (62+*w*)/243 with *w* ∈ *C* ∩ (0, 1). T1 uses 0.02022222202…. **Consistent.**
- **Two branches.** T2's table (δ = 0: *a* = 1/3 − 3^{−*h*}*v*, sign −σ; δ = 1: *a* = 1/3 − 3^{−*h*}(1−*v*), sign σ) and T1's Branch 1 / Branch 2 of Proposition 2.1(1) coincide row by row. The integer identity of T2, *P*ₚ₊ₕ = 3ʰ*P*ₚ + 3^{h−1}σ − δσ, matches T1 Prop. 2.1(3) after a unit index shift. I re-derived it: iterate *P*ⱼ₊₁ = 3*P*ⱼ + *c*ⱼ with *c*ₚ = σ and (δ = 1) *c*ₚ₊ₕ₋₁ = −σ. **Consistent.**
- **1/6 repair vs 1/4.** T1 Prop. 2.1(2) (hits at |*u*| > 1/6, one branch, strict sign alternation, |*u*ₚⱼ| = 1/3 − 3^{−*h*ⱼ}|*u*ₚⱼ₊₁|) is the **composition** of T2's bounce: the bounce in (2/9, 1/4) is itself a 1/6-hit with *h* = 1 after the 1/4-hit. The two repairs are equivalent descriptions of the Cantor-set dynamics *a*ᵢ₊₁ = 3*a*ᵢ or 1 − 3*a*ᵢ. T2's "all admissible itineraries occur" matches the freedom in Theorem R. A Padé-only argument cannot distinguish the two branches, which is the conclusion T2 reaches for *s* = 2 (Padé lower bound and overlap congruences allow both).
- **Transfer.** T2's statement that "sharp universal count coefficient 1/4 for `111` in 8*e*" is a statement about *carry-proof cylinders*. It is independent of Theorem R. The Corollary of §3 shows that the unbounded-visits step T2 flags as missing for 2*e* and 8*e* cannot come from the invariants listed there. That agrees with T2's own "Open".
- **No conflict found.** T1 §3.2–3.3 (coupling, parity law) are independent of the repaired theorem and remain as T1 stated, subject to T1's own audit.

## 5. Replacement text for T1 (what to adopt)

- **Table row for §4.2:** "Exact cousin obstruction (repaired): for *m* ≤ *k*/8 and *M* ≤ *Q*ₖ^{1/4−}, every word in {0, 1, 2}^L on [*i*₀, *i*₁⁻] is realised by a cousin with *Q′*ₖ = *Qₖ*, ratio ∈ (4*k*+2, 4*k*+3), (*Q′*ⱼ, *E′*ⱼ) ≡ (*Qⱼ*, *Eⱼ*) mod *M* (Theorem R, `Paper proof` + `External input K`); elementary version with ratio ∈ (4*k*+2, 4*k*+2+*M*) (Theorem R₀, `Paper proof`)."
- Delete "exact parity constancy … for all *j* ≥ *k*" and "all C1/C2 inequalities". Replace them with the word-local scope of item 5.
- Replace the CRT-with-*c* ≤ 29 argument by Theorem R₀ or Theorem R.
- Keep the finite certificate at *k* = 10 only as an illustration. Its stated window must be recomputed with Lemma W.

## 6. Finite checks (`Finite certificate`, finite measurement only)

A Python script (exact integer arithmetic, scratchpad path `local-scratch`, driver `run2.py`; not durable, no repository copy) implements steps (i)–(iii) of Theorem R by brute force over *r* ≡ *rₑ* (mod *M*). For each instance it asserts the following, with *x′* approximated by *E′*ⱼ/*Q′*ⱼ at *j* = *k*+38:
- the determinant for 39 consecutive *j*;
- (*Q′*ⱼ, *E′*ⱼ) ≡ (*Q*ⱼ, *E*ⱼ) (mod *M*) for *j* ≤ *k*+*m*+2;
- *E′*ⱼ odd;
- 4*k*+2 < *Q′*ₖ₊₁/*Qₖ* < 4*k*+3;
- the digits of *x′* on [*i*₀, *i*₁⁻] equal the random word.

Result: **22 of 22 instances passed** (*k* = 7, *q* = 10 391 023, *m* ∈ {1, 2}, *M* ∈ {2, 6, 36, 216}, three random {0, 2}-words each, *L* ∈ {3, 6}). The observed ρ′ was 0 or 1 depending on the word, matching item 5. The *k* = 8 and larger runs timed out: the brute-force loop is O(*q*/*M*), and the bound *M*·3^L ≤ *q*^{1/2−} is **not** met at *k* = 7, so these instances test the construction, not the Kloosterman regime. They do not verify Lemma K's constants or the asymptotic hypothesis.

## 7. Limits

- Theorem R rests on External input K with an in-house twist (§3). Theorem R₀ does not. Neither says anything about the actual *e*.
- Lemma W gives windows equal up to one index at each boundary, not exactly equal.
- The cousin avoids `1` only on the word. It is not a model of eventual avoidance.
- No benchmark status changes. `OB-16`, `BC-16` remain `Open`. Cross-model review is not independent human peer review.
