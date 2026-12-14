# Phase 67 · Team E · Binary changes of *e* (Candidate C and its sharp obstruction)

Owner: team E worker (Sonnet 5.5, single AI pass; internal review only, not human peer review).
Baseline: repository `5a7a92ca` (Phase 65 receipt; mathematics `3d6cdd17`), Phase 66 package read from the loose files and `Referee-E.md`, `Checks-and-corrections.md`. Nothing in the repository, the Phase 66 package or any other directory was changed. All files of this directory are standalone: `proof.md`, `e_checks.py`, `run.sh`, `logs/`.

Evidence labels follow `AGENTS.md`. “Paper proof (new, pending review)” means: written here, not yet attacked by an independent reviewer. “Input” means used without re-proof, with the source named.

## 0. Answer in one paragraph

**No new theorem about the actual binary changes of *e*.** I did not prove *T*₂(*N*)/log *N* → ∞, did not prove μ\*(*e*;2) < 2, and I did not name any recurrent digit. Benchmarks `OB-15`, `OB-16`: unchanged, `Open`. What this note adds is (i) a reduction of the negation of OB-15 that needs **no marking threshold λ > √2−1 and no adjacent pairs**, valid at every large fixed index distance, (ii) the corresponding tower-sparsity theorem for **all fixed distances** with bounded 2-adic complexity, (iii) a dichotomy that states precisely how large the *unbounded coordinate* must be, and (iv) a **sharp obstruction**: both congruences are one identity valid for every integer pair, and the 2-adic isometry alone is blind above about log₂ *K* bits, so no argument built from congruences plus the isometry can remove the 2ʰ cost. The exact missing input is a 2-adic approximation statement, stated in §7.3. The Phase 66 restart exponent 1/62 cannot be transferred to the departures that the reduction needs (§7.4).

| # | Statement | Scope | Label | Status |
|---|---|---|---|---|
| C1 | *T*₂(*N*)/log *N*→∞ ⇔ log *t*ₘ/*m*→0 ⇔ marked changes have density 0 for every λ ⇔ λ-marked pairs at index distance ≤ *M* have density 0 for every λ, *M*; explicit averaging inequality | actual *e*, change indices | Paper proof (Phase 65 E3a Thm 2.1, Lemma 3.1; the explicit inequality (1) is new) | accepted |
| C2 | Exact signed sum *c* for distance *r*; both congruences are one identity; shadow region ⇔ *t*ⱼ₊ᵣ₊₁ ≥ 2*t*ⱼ+6 | all *r* ≥ 1, all irrational streams for the algebra | Paper proof + Finite certificate | accepted |
| C3 | If limsup log *t*ₘ/*m* = *c*₀ > 0 then for every *s* > 2 log 2/*c*₀ the set {*j*: *t*ⱼ₊ₛ ≥ 4*t*ⱼ} has upper density ≥ (*s c*₀ − 2 log 2)/((*s*−2) log 2) | actual *e* | Paper proof (new, pending review) | candidate |
| C4 | Tower sparsity for every fixed *r*, no marking: #{shadow blocks, *v* ≤ *X*, \|β′\| < 2ʰ, span ≤ *B*} ≪ᵣ 2ʰ*B*ʳ⁻¹(1+log\* *X*) | actual *e* | Paper proof (new, pending review); uses the Phase 66 isometry as Input | candidate |
| C5 | Dichotomy: failure of OB-15 forces Ω(log *X*) shadow blocks, all but *o*(log *X*) of complexity ≥ (log *X*)^{1/4}-ish | actual *e* | Paper proof (new, pending review) | candidate |
| O1 | Congruences (either sign, any distance) are identities for every integer pair; hybrid streams pass them | all streams | Paper proof + Finite certificate | accepted |
| O2 | Isometry blindness: the isometry constrains only ⌈log₂ *K*⌉+3 low bits of *Q*ₖ, *k* ≤ *K*; the 2ʰ dependence in C4 is sharp for isometry-only arguments | model sequences | Paper proof + Finite certificate | accepted |
| O3 | Exact missing statement: 2-adic approximation of the integers by *t*ᵨ,τ at precision *G* ≥ *v*/2 | actual *e* | Open | named |
| O4 | Restart theorem (1/62) covers only changes with *t*ⱼ − *g*ⱼ ≲ *t*ⱼ^{1/62}; no transfer to λ-marked or shadow blocks | Phase 66 `Referee-E.md` | Paper proof | accepted |

## 1. Conventions and inputs

Fractional binary digits *d*ᵢ of *e* = 10.1011011111…₂, *F*ₜ = ⌊2ᵗ*e*⌋. Literal changes *t*₁ < *t*₂ < … are the *t* ≥ 1 with *d*ₜ ≠ *d*ₜ₊₁. Put *g*ⱼ = *t*ⱼ₊₁ − *t*ⱼ, *a*ⱼ = *d*_{*t*ⱼ+1}, *q*ⱼ = 2^{*t*ⱼ}, *P*ⱼ = *F*_{*t*ⱼ} + *a*ⱼ (the nearest integer to *q*ⱼ*e*), *T*₂(*N*) = #{*j*: *t*ⱼ < *N*}. This is the convention of E3a §0 and the registry (`radixDist 2 x p` = ‖2ᵖ*x*‖, μ\*(*x*;2) = 1 + limsup *g*ⱼ/*t*ⱼ, E3a Cor. 1.5). The binary digits *a*ⱼ alternate, so σⱼ := *a*ⱼ₊₁ − *a*ⱼ = ±1 alternates.

Padé data: *Q*₀ = *Q*₁ = *E*₀ = 1, *E*₁ = 3, *V*ₖ₊₁ = (4*k*+2)*V*ₖ + *V*ₖ₋₁. For *T* ≥ 0 the **balanced index** κ(*T*) is the largest *k* with *Q*ₖ² ≤ 2^*T*. Coordinates of an integer pair (*q*,*P*): αₖ = (−1)ᵏ(*qE*ₖ₊₁ − *PQ*ₖ₊₁), βₖ = (−1)ᵏ(*PQ*ₖ − *qE*ₖ), so 2*q* = αₖ*Q*ₖ + βₖ*Q*ₖ₊₁.

Inputs used without re-proof:

* (I1) *Kernel-verified* (GF-476): *E*ₖ₊₁*Q*ₖ − *E*ₖ*Q*ₖ₊₁ = 2(−1)ᵏ and |*Q*ₖ*e* − *E*ₖ| < 2/*Q*ₖ₊₁. *Paper proof* (GF-550 §1): sign of *Q*ₖ*e*−*E*ₖ is (−1)ᵏ, *Q*ₖ₊₁ ≤ (4*k*+3)*Q*ₖ for *k* ≥ 1, *Q*ₖ odd. Elementary: *Q*ₖ ≥ 6^{*k*−1}, so κ(*T*) ≤ *T*/2.
* (I2) E3a Theorem 4.1 (*Paper proof*): for the literal change (*v*,*g*′) at the balanced index κ = κ(*v*+*g*′), β² < 9·2^{*v*−*g*′} and α² < (4κ+4)²·2^{*v*−*g*′}. Re-measured here at every change and every distance (script §C, no failure).
* (I3) Eventually *g*ⱼ < *t*ⱼ (Lean-supported, GF-476 `euler_binary_run_eventually_lt_index`). Let *j*₀ be an index after which *t*ⱼ₊₁ < 2*t*ⱼ.
* (I4) Isometry (*Paper proof*, Phase 66 `E-lift.md` and `Referee-E.md` §2, W2 Thm 3.3): for *k* ≠ *l*, *k* ≡ *l* (mod 4), *v*₂(*Q*ₖ − *Q*ₗ) = 1 + *v*₂(*k* − *l*). It fails across classes (*Q*₀ = *Q*₁). My script re-measures it for 0 ≤ *k* < *l* < 1200 (179,400 same-class pairs, no failure) and records 360,000 of 540,000 off-class pairs violating it.
* (I5) E3a Prop. 2.3 / Cor. 1.5 and the nearest-integer property of *P*ⱼ in binary.

Quantifiers: every statement below is about **change indices** *j* of the actual orbit of *e*, not about lengths, positions or measures.

## 2. Counting reduction (Candidate C, first half)

**Lemma 1 (averaging).** Let *s* ≥ 2 and *m* ≥ *s*, *m* ≥ *j*₀. Let *N*(*m*) = #{*j* ≤ *m*: *t*ⱼ₊ₛ ≥ 4*t*ⱼ}. Then

(1) *N*(*m*)·(*s*−2)·log 2 ≥ *s*(log *t*ₘ − log *t*ₛ) − 2*m* log 2 − *O*(1).

*Proof.* With λᵢ = log *t*ᵢ, Σ_{*j*=1}^{*m*}(λ_{*j*+*s*} − λⱼ) = Σ_{*i*=1}^{*s*}λ_{*m*+*i*} − Σ_{*i*=1}^{*s*}λᵢ ≥ *s*λₘ − *s*λₛ because λ increases. By (I3) every term is < *s* log 2 for *j* ≥ *j*₀ (the finitely many earlier terms are the *O*(1)); a term with *t*ⱼ₊ₛ < 4*t*ⱼ is < 2 log 2. Hence the sum is at most *N*(*m*)·*s* log 2 + (*m* − *N*(*m*))·2 log 2 + *O*(1). Compare. ∎

**Theorem 1 (C1).** Let *c*₀ = limsup log *t*ₘ/*m* ∈ [0, log 2]. For the actual *e* the following are equivalent.

1. *T*₂(*N*)/log *N* → ∞.
2. *c*₀ = 0.
3. For every λ > 0, #{*j* ≤ *m*: *g*ⱼ ≥ λ*t*ⱼ} = *o*(*m*).
4. For every λ > 0 and integer *M* ≥ 1, #{*j* ≤ *m*: *j* and some *j*′ ∈ (*j*,*j*+*M*] are both λ-marked} = *o*(*m*).
5. For every *s* ≥ 2, #{*j* ≤ *m*: *t*ⱼ₊ₛ ≥ 4*t*ⱼ} = *o*(*m*).

*Proof.* (1)⇔(2): for *N* ∈ (*t*ₘ, *t*ₘ₊₁], *T*₂(*N*) = *m* and log *N* ∈ (log *t*ₘ, log *t*ₘ + log 2) by (I3); this is the interpolation to intermediate *N*. (2)⇒(3)⇒(2): E3a Theorem 2.1; the telescoping is Σⱼ log(1+*g*ⱼ/*t*ⱼ) = log(*t*_{*J*+1}/*t*₁), unmarked terms < log(1+λ), marked terms ≤ log 2 by (I3). (3)⇒(4) is trivial. (4)⇒(3): if (3) fails for λ there are ρ > 0 and infinitely many *m* with ≥ ρ*m* marked indices ≤ *m*; the consecutive gaps of the marked set sum to ≤ *m*, so at most *m*/(*M*+1) exceed *M* = ⌈4/ρ⌉, leaving ≥ (3/4)ρ*m* − 1 consecutive marked pairs at distance ≤ *M*, contradicting (4). (2)⇒(5): by (1) with log *t*ₘ = *o*(*m*), *N*(*m*)(*s*−2) log 2 = *o*(*m*). (5)⇒(2): if *c*₀ > 0 choose *s* > 2 log 2/*c*₀ and *m* along the limsup; (1) gives *N*(*m*) ≥ (*s*(*c*₀−ε) − 2 log 2 − *o*(1))*m*/((*s*−2) log 2) > 0·*m*, contradicting (5). ∎

Remark (what is not claimed). (3) at one λ does not give (2) (E3a Counterexample 2.2). In (5) *s* must range over all values: one fixed *s* gives nothing when *s c*₀ ≤ 2 log 2. Positive upper density of the change index forces many pairs at a bounded index distance (Lemma 3.1 of E3a, re-proved above), but those pairs have intermediate unmarked changes; that is why the next section works with an exact signed sum.

## 3. Distance *r*: exact algebra, both congruences, shadow region

Fix *j* and *r* ≥ 1. Put *u* = *t*ⱼ, *v* = *t*ⱼ₊ᵣ, *g*′ = *g*ⱼ₊ᵣ, *T* = *v*+*g*′ = *t*ⱼ₊ᵣ₊₁, κ = κ(*T*), *G* = *v* − *u*, *q*′ = 2^*v*, *P*′ = *P*ⱼ₊ᵣ, and (α′,β′) the coordinates of (*q*′,*P*′) at κ. Define *c* = *P*ⱼ₊ᵣ − 2^{*v*−*u*}*P*ⱼ.

**Lemma 2 (exact signed sum).** (a) *c* = Σ_{*s*=0}^{*r*−1}(*a*ⱼ₊ₛ₊₁ − *a*ⱼ₊ₛ)·2^{*v*−*t*ⱼ₊ₛ₊₁} = σⱼ Σ_{*s*=1}^{*r*}(−1)^{*s*−1}2^{*e*ₛ} with *e*ₛ = *v* − *t*ⱼ₊ₛ, so *e*₁ > … > *e*ᵣ = 0 and *e*ₛ − *e*ₛ₊₁ = *g*ⱼ₊ₛ.
(b) |*c*| is the integer whose binary expansion has ones exactly on the intervals [*e*₂,*e*₁), [*e*₄,*e*₃), … (and bit 0 alone if *r* is odd). In particular *c* is odd, *v*₂(*c*) = 0, sgn *c* = σⱼ, and |*c*| < 2^{*e*₁} where *e*₁ = *v* − *t*ⱼ₊₁ is the **span** of the intervening gaps.
(c) *c* ≡ σⱼ(−1)^{*r*−1} (mod 2^{*g*ⱼ₊ᵣ₋₁}).

*Proof.* (a) iterate *P*ⱼ₊₁ = 2^{*g*ⱼ}*P*ⱼ + *a*ⱼ₊₁ − *a*ⱼ (E3a Lemma 1.1(2)). Alternation of binary digits gives the signed form. (b) pair the terms (+2^{*e*₁} − 2^{*e*₂}) = ones on [*e*₂,*e*₁) etc.; the intervals are disjoint since *e*ₛ − *e*ₛ₊₁ ≥ 1. (c) read the lowest block. ∎ *Finite certificate:* identity (a), oddness, sign and the run structure (b) hold at every change of *e* below 20,000 bits for *r* = 1,…,5 (script §C, 9,918–9,922 pairs per *r*, no failure).

**Lemma 3 (both congruences are one identity).** For **any** integers *P*, *c* and *u* < *v*, put *q*′ = 2^*v*, *P*′ = 2^{*v*−*u*}*P* + *c*. Then, with (α′,β′) the coordinates of (*q*′,*P*′) at any index κ,

β′ ≡ (−1)^κ *c Q*_κ,  α′ ≡ −(−1)^κ *c Q*_{κ+1}  (mod 2^{*v*−*u*}).

Conversely, given the relation 2*q*′ = α′*Q*_κ + β′*Q*_{κ+1} and *Q*_κ odd, either congruence implies the other, and α′ is determined by β′ and κ: α′ = (2^{*v*+1} − β′*Q*_{κ+1})/*Q*_κ.

*Proof.* β′ = (−1)^κ(*P*′*Q*_κ − *q*′*E*_κ) = (−1)^κ(2^{*v*−*u*}(*PQ*_κ − 2^*u E*_κ) + *cQ*_κ), and similarly for α′. For the converse reduce 2*q*′ = α′*Q*_κ + β′*Q*_{κ+1} modulo 2^{*v*−*u*} (since *v* ≥ *v*−*u*, 2*q*′ ≡ 0) and cancel the odd *Q*_κ. ∎

So the “same signs in the two congruences” is not extra information, and the **first failed hope** is any proof that treats the second column as an independent 2-adic constraint (this is the Phase 66 same-lift observation, now at every distance and without the isometry). The remaining content of the second column is Archimedean: |α′| < (4κ+4)·2^{(*v*−*g*′)/2} by (I2).

**Lemma 4 (shadow region).** If *T* ≥ 2*u* + 6 then 2|β′| < 2^{*G*}, so β′ is the centered residue of (−1)^κ*cQ*_κ modulo 2^{*G*}, and the leading run of equal bits of that residue has length ≥ (*T* − 2*u*)/2 − log₂ 3 − 1. Conversely, if *T* < 2*u* the congruence is compatible with every |β′| allowed by (I2) and carries no size information.

*Proof.* By (I2), 2|β′| < 6·2^{(*v*−*g*′)/2} ≤ 2^{*v*−*u*} ⇔ 2^{(*v*+*g*′)/2−*u*} ≥ 6 ⇐ *T*−2*u* ≥ 6. The run length is *G* − log₂|β′| − 1. ∎

So the exact shadow region for **every** distance is *t*ⱼ₊ᵣ₊₁ ≥ 2*t*ⱼ + 6: doubling across *r*+1 successive gaps. For *r* = 1 and both changes λ-marked this is *g*ⱼ + *g*ⱼ₊₁ > *t*ⱼ (λ > √2−1, Phase 66). **Marking is not what matters; doubling over the window is.** *Finite certificate:* in the shadow region (only at *u* ≤ 10 for true *e* in range, 3 pairs per *r* ≥ 2) the centered-residue equalities hold; outside it the congruences and the boxes hold at all ≈ 49,600 distance-*r* pairs.

## 4. Failure of OB-15 forces shadow blocks at every large distance

**Theorem 2 (C3).** *Paper proof (new, pending review).* Suppose *c*₀ > 0. For every integer *s* > 2 log 2/*c*₀ (so *s* ≥ 3) the set 𝒮ₛ = {*j*: *t*ⱼ₊ₛ ≥ 4*t*ⱼ} has upper density in the change index at least

*p*ₛ = (*s c*₀ − 2 log 2)/((*s*−2) log 2) > 0,

tending to *c*₀/log 2 as *s*→∞. For *j* ∈ 𝒮ₛ and *r* = *s*−1 we have *T* = *t*ⱼ₊ᵣ₊₁ ≥ 4*u* ≥ 2*u*+6 (once *u* ≥ 3), so Lemma 4 applies, and (I3) gives *G* = *v*−*u* > *v*/2.

*Proof.* Lemma 1 along *m* with log *t*ₘ ≥ (*c*₀−ε)*m*. For the last claim, *T* ≤ 2*v* by (I3) so 2*v* ≥ 4*u*. ∎

Compare with Phase 66. There the shadow needed two consecutive λ-marked changes with λ > √2−1, which Theorem 1 cannot supply from a failure at small λ. Here the shadow window is long enough that doubling is automatic on average. The cost is that the multiplier *c* now has a varying shape (Lemma 2). Data caveat: true *e* has *T*₂(*N*) ≈ *N*/2 (9,925 changes below 20,000, maximum gap 16), so all of this concerns a hypothetical sparse regime; the finite data cannot test it.

## 5. Tower sparsity at every fixed distance, bounded complexity

For a shadow block *j* (distance *r*) call **complexity** the triple (|β′ⱼ|, span *e*₁, class κ mod 4). Put 𝒥_*X*(*r*,*h*,*B*) = {*j* ≥ *j*₀: *t*ⱼ₊ᵣ ≤ *X*, *t*ⱼ₊ᵣ₊₁ ≥ 4*t*ⱼ, |β′ⱼ| < 2ʰ, *t*ⱼ₊ᵣ − *t*ⱼ₊₁ ≤ *B*}, *B* ≥ 1.

**Theorem 3 (C4).** *Paper proof (new, pending review); uses (I1)–(I4).* There is a constant *C*ᵣ (depending on *r* and *j*₀ only) with, for all *h* ≥ 0, *B* ≥ 1, *X* ≥ 2,

|𝒥_*X*(*r*,*h*,*B*)| ≤ *C*ᵣ·2ʰ·*B*^{*r*−1}·(1 + log\* *X*).

*Proof.* Large *u*. Discard the ≤ 12 indices with *t*ⱼ < 12; for the others *v* ≥ 12, *T* ≥ 14, κ ≥ 1, Lemma 4 applies and *G* > *v*/2.

Classes. By Lemma 3 and Lemma 4, β′ ≡ (−1)^κ*cQ*_κ (mod 2^{*G*}) with *c* odd. So *Q*_κ ≡ τ := (−1)^κβ′*c*^{−1} (mod 2^{*G*}) in ℤ₂. The class of *j* is (κ mod 4, β′, *c*). There are at most 4·(2^{*h*+1}−1) values of (κ mod 4, β′), and *c* is determined by the sign σⱼ and the strictly decreasing exponents *e*₁ > … > *e*_{*r*−1} ≥ 1 with *e*₁ ≤ *B*: at most 2·*B*^{*r*−1} values. So at most 16·2ʰ·*B*^{*r*−1} classes.

Spacing. Split 𝒥 into *r*+1 residue classes of *j* mod (*r*+1); inside one, any two members *j* < *j*′ have *j*′ ≥ *j*+*r*+1, hence *u*′ = *t*ⱼ′ ≥ *t*ⱼ₊ᵣ₊₁ = *T*, hence *T*′ ≥ 4*u*′ ≥ 4*T*. Then κ′ = κ(*T*′) ≥ κ+1: indeed *Q*²_{κ+1} ≤ (4κ+3)²*Q*²_κ ≤ (4κ+3)²2^*T* ≤ 2^{*T*′} because *T*′−*T* ≥ 3*T* ≥ 2 log₂(2*T*+3) and κ ≤ *T*/2. If *j*, *j*′ are in the same class, κ ≡ κ′ (mod 4), κ′ > κ, and

*Q*_κ ≡ τ (mod 2^{*G*}), *Q*_κ′ ≡ τ (mod 2^{*G*′}), *G*, *G*′ > *v*/2,

so *v*₂(*Q*_κ′ − *Q*_κ) ≥ ⌈*v*/2⌉. By (I4), 1 + *v*₂(κ′−κ) ≥ ⌈*v*/2⌉, hence κ′−κ ≥ 2^{⌈*v*/2⌉−1}. Since κ′ ≤ *T*′/2 ≤ *v*′ we get *v*′ ≥ 2^{⌈*v*/2⌉−1}. With *y* = *v*/4 ≥ 3 this reads *y*′ ≥ 2^{2*y*−3} ≥ 2^{*y*}. A chain *y*₁ ≥ 3, *y*ᵢ₊₁ ≥ 2^{*y*ᵢ}, *y*ᵢ ≤ *X*/4 has length ≤ log\* *X* + 1. Multiply by the number of classes and by *r*+1. ∎

The Phase 66 Theorem S is the case *r* = 1, *B* = 0 with λ-marked hypotheses. The new content is: (i) no marking, only the doubling window; (ii) every *r*; (iii) bounded intervening span, which is exactly where a **finite** set of multipliers *c* replaces the single unit ±1.

**Height bins (Candidate C item 1).** Bin *h* costs ≤ *C*ᵣ2^{*h*+1}*B*^{*r*−1}(1+log\* *X*), so the uniform sum over bins ≤ *H* is ≍ 2^{*H*}. The Archimedean box allows |β′| up to ≍ 2^{(*v*−*g*′)/2}, so the sum over all bins diverges. “Discarding the high bins requires a theorem” is exactly the open statement of §7.3. Nothing in the isometry can discard them (§7.2).

## 6. Dichotomy (what a counter-scenario would have to look like)

**Corollary 4 (C5).** *Paper proof (new, pending review).* Suppose *T*₂(*N*)/log *N* ↛ ∞. Then there are *s* ≥ 3 and *p* > 0 such that for infinitely many *X* there are at least *p* log₂ *X* − *O*(1) indices *j* ∈ 𝒮ₛ with *t*ⱼ₊ₛ₋₁ ≤ *X*·2ˢ, and all but *O*(√(log *X*)·log\* *X*) of them satisfy

|β′ⱼ| ≥ 2^{⌊(1/4) log₂ log *X*⌋} or span *e*₁ > ⌊(log *X*)^{1/(4(*s*−1))}⌋.

*Proof.* Theorem 2 gives *N*(*m*) ≥ *pm* along *m* = *m*ᵢ and *m* ≥ log₂ *t*ₘ − *O*(1) because *t*ⱼ₊₁ < 2*t*ⱼ. Apply Theorem 3 with 2ʰ ≤ (log *X*)^{1/4} and *B*^{*r*−1} ≤ (log *X*)^{1/4}: at most *C*ᵣ(log *X*)^{1/2}(1 + log\* *X*) = *o*(log *X*) blocks have both small. ∎

So a counter-scenario must live entirely in the **unbounded coordinate / unbounded span** regime. In terms of the problem: |β′| ≥ (log *X*)^{1/4} while the box permits ≍ 2^{*v*/4}-sized coordinates; the whole range between is untouched.

## 7. Sharp obstructions

### 7.1 Identity-level information is empty (O1)

Lemma 3 holds for every integer pair; Lemma 2(a) holds for every binary stream. So any argument that uses only Lemmas 2–3 (signed sums, valuations at 2, both congruences, determinant relations) cannot distinguish *e* from another stream. The *e*-specific content is the Archimedean box (I2), which by E3a Prop. 7.3 is equivalent to the digits of *e* up to O(log *k*) digits.

*Finite certificate (hybrid control, script §F).* Stream = first 300 bits of *e* followed by alternating runs of length ⌈0.45 *t*⌉. For 642 pairs at distances 1–4 (full mode) all of Lemma 2, both congruences and 2*q*′ = α′*Q* + β′*Q*′ hold exactly. The *e*-box holds for 606 pairs and fails for 36; the first failure is (*v*,*u*,*g*′,*T*,*r*) = (300, 299, 135, 435, 1), i.e. exactly where a run first extends past the copied prefix. In the shadow-region rows past the prefix, |β′| has 781–9819 bits against a box of 175–1616 bits, though the congruence modulo 2^{*v*−*u*} (196–1823 bits) holds. This is E3a's hybrid control moved to distance *r*.

### 7.2 Isometry blindness (O2)

**Proposition 5.** *Paper proof, with finite check.* Let *w* ≥ 4 and *K* < 2^{*w*−3}. Let *q*ₖ = *Q*ₖ + 2^{*w*}*m*ₖ for arbitrary integers *m*ₖ (0 ≤ *k* ≤ *K*). Then *v*₂(*q*ₖ − *q*ₗ) = 1 + *v*₂(*k*−*l*) for all *k* ≠ *l* ≤ *K*, *k* ≡ *l* (mod 4). In particular one may choose *m*ₖ so that for every *k* ≤ *K* and any *G* > *w* with 2^{*G*} ≤ |*Q*ₖ|, *q*ₖ ≡ *r*ₖ (mod 2^{*G*}), where *r*ₖ is the centered residue of *Q*ₖ modulo 2^{*w*}, |*r*ₖ| ≤ 2^{*w*−1}.

*Proof.* *v*₂(*k*−*l*) ≤ log₂ *K* < *w*−3, so *v*₂(*Q*ₖ−*Q*ₗ) = 1+*v*₂(*k*−*l*) < *w*; adding multiples of 2^{*w*} does not change that valuation. ∎ *Finite certificate:* *K* = 100, *w* = 10, *G* = 200, indices 45…100 (all with ≥ 205-bit *Q*ₖ): every *q*ₖ has centered residue ≤ 2⁹ modulo 2^{200}, same bit length as *Q*ₖ, and the isometry holds for all 364 same-class pairs.

**Consequence.** Any estimate for the number of hits of height 2ʰ derived from the isometry alone (counting *distinct* low-bit patterns, as in Theorem 3) must contain a factor ≥ 2^{*h*−2}: the bound of Theorem 3 is sharp in *h* for isometry-only methods, and for *h* ≥ log₂ *K* + 2 such methods give nothing at indices ≤ *K*. The real *Q*ₖ are not these model sequences, because the model breaks the recurrence *Q*ₖ₊₁ = (4*k*+2)*Q*ₖ + *Q*ₖ₋₁ modulo 2^{*G*}. So the missing premise is exactly the recurrence at precision *G* ≫ log₂ *K*, i.e. the restricted-analytic structure of *k* ↦ *Q*ₖ ∈ ℤ₂, not the isometry.

### 7.3 The exact missing statement (O3)

For a class (ρ,τ) with τ ≡ ε_ρ (mod 8) let *t*_{ρ,τ} ∈ ℤ₂ be the unique 2-adic number with *f*_ρ(*t*_{ρ,τ}) = τ (Phase 66 `E-lift.md`; *f*_ρ(*t*) = *Q*_{4*t*+ρ}). A shadow block with complexity (ρ,β′,*c*) at index *n* = (κ−ρ)/4 ≤ *v* requires

*v*₂(*n* − *t*_{ρ,τ}) ≥ *G* − 3 > *v*/2 − 3, with τ = (−1)^κ β′ *c*^{−1}.

So Theorem 3 is “few integers *n* approach one fixed 2-adic number *t* to precision 2^{−*n*/2…}”. The missing ingredient to remove the complexity bound is an *effective 2-adic irrationality (or Liouville-exponent) bound for the family t_{ρ, β′/c}*, uniform in |β′| ≤ 2^{*v*/4}-ish and in the multiplier *c*. Trivial size gives only *v*₂(*Q*ₙ − *r*) ≤ log₂|*Q*ₙ − *r*| ≈ *T*/2, which is *compatible* with the needed *G* = *v*−*u* ≤ *T*/2 for *every* shadow block, so size alone cannot close it. No 2-adic Baker theorem for P-recursive sequences is available (Phase 66 E-6, unchanged).

### 7.4 No transfer from the 1/62 restart theorem (O4, Candidate C item 3)

*Paper proof.* By `Referee-E.md` §1 (last paragraph), at a binary change *n* = *u* with first gap *g* the restart parameters are *d* = *u* − *g* + *O*(1), *m* ∈ {0,1}, and the theorem bounds the *second* gap by 1 + *C*(log *u* + *d* + *m*) when *d* ≤ *c H*_θ(*u*), *H*_θ(*n*) = *n*^θ(log *n*)^{1−θ}, θ = 1/62.

1. The covered changes are those with *t*ⱼ − *g*ⱼ ≲ *t*ⱼ^θ. A λ-marked change with λ < 1 has *d* ≍ (1−λ)*u* ≫ *H*_θ for every θ < 1. So the covered set contains no family that Theorem 1(3) or Theorem 2 needs, except in the limit λ→1.
2. Improving the exponent within the Siegel/pigeonhole route cannot reach *d* ≍ *u*: the route needs (α−3)(β−3) > 12 and error exponent *c* = α+β+1 > 7+4√3 = 13.93, while *d* ≍ *u* needs *l* ≍ *z* and *c* < 1−*x* (E-report §4, `Referee-E.md` §1). The exact limit of this budget is θ\* = 1/(31+8√15) ≈ 1/61.98.
3. Even a covered change yields a bound on the *next* gap *w* ≲ *C*(log *u* + *d*), that is, a shadow run of length (*w*−*d*)/2 = *O*(log *u*) (§3, *r* = 1): it does not produce a contradiction, it only bounds the shadow run at that one change.

Conclusion: an improvement of 1/62 is not a transfer. No theorem about positive proportions of departures follows. (E-report's synthetic square-root deficit stays outside the range for the same reason.)

### 7.5 Strict exponent (μ\*(*e*;2) < 2)

μ\*(*e*;2) < 2 ⇔ limsup *g*ⱼ/*t*ⱼ < 1 ⇔ *t*ⱼ−*g*ⱼ ≥ δ*t*ⱼ eventually (E3a Cor. 1.5(4)). Known: *t*ⱼ−*g*ⱼ ≥ 8 eventually (GF-489/503) and, finite measurement, min(*t*−*g*) = 30 for *t* ≥ 32, max *g*/*t* = 1/11 for *t* ≥ 64 (script §G, N = 20,000).

Write $u=t_j$, $d=u-g_j$, $v=u+g_j$, $w=g_{j+1}$. The threshold $v+w\ge2u+6$ is equivalent to $w\ge d+6$. The draft inference from $w\ge\eta u$ to $v+w\ge(2+\eta)u$ dropped the deficit $d$, and $g_j>v/2$ would require $g_j>u$, contradicting the eventual cap. For $d\le\delta u$ and $\eta>\delta$ the valid bounds are $v+w\ge(2+\eta-\delta)u$ and $g_j/v\ge(1-\delta)/(2-\delta)$. For any fixed positive lower bound on this last ratio the tower method can count bounded targets after thinning to disjoint pairs with a fixed growth ratio. There is no uniform control over all targets. The restart estimates bound a following wait in a restricted range only.

## 8. Verdicts for Candidate C

| Part of Candidate C | Verdict | Reason / first failed line |
|---|---|---|
| Uniform bound *g*ⱼ/*t*ⱼ < 1 for late *j*; telescoping; converse and interpolation to intermediate *N* | **Accepted** (known, E3a Thm 2.1 + Lemma 3.1, Lean-supported eventual bound) | Theorem 1; exact inequality (1) added |
| Counting reduction “positive upper density ⇒ pairs within a fixed index distance” | **Accepted** | Theorem 1 (4)⇔(3); pairs have unmarked intervening changes, so the distance-*r* algebra of Lemma 2 is needed |
| Item 1: unbounded coordinate by height bins | **Repaired to a dichotomy, not a proof.** Costs sum to 2^{*H*}; high bins need O3 | Theorem 3, Corollary 4; Proposition 5 shows isometry-only cannot discard them |
| Item 2: exact signed sum at distance *r* | **Accepted and completed** | Lemma 2 (valuation 0, run structure, span); no valuation obstruction and no cancellation obstruction; dense marked blocks are permitted by the S1(λ) controls of E3a §9 (all identities hold) |
| Item 3: transfer of the restart exponent 1/62 | **Refuted as a transfer** | §7.4: covered set is *d* ≲ *u*^{1/62}; route-intrinsic limit 1/61.98 |
| “A theorem for one λ or one distance is partial” | Theorem 3 is for all *r* and no λ but **bounded complexity** | still partial |

## 9. Next executable steps (ranked)

1. **O3 for a single low-complexity family.** Prove *v*₂(*Q*ₙ − *r*) ≤ ε*n* log *n* for every fixed small *r* from the congruence recurrence *Q*ₖ₊₁ = (4*k*+2)*Q*ₖ + *Q*ₖ₋₁ modulo 2^{*εn* log *n*}, i.e. the structure of *f*_ρ as a restricted power series. Success would remove every bounded-|β′| block (not only tower-sparse ones) and is a self-contained 2-adic theorem.
2. **Different invariant.** Give up the pair (*Q*,*β′*) and test whether the *same* shadow block simultaneously constrains two balanced indices κ(*T*) and κ(*T*″) for *T*″ the next shadow end (a coupled succession of scales); Theorem 3 only uses one index per block and loses the coupling.
3. **Prior-art check** (V): Theorem 3 at *r* = 1 reproduces the Phase 66 Theorem S; check whether Bugeaud–Kim or earlier 2-adic/Padé literature gives the O3 statement for P-recursive *Q*ₖ before spending effort.

## 10. Reproduction

Run `python3 -I -B e_checks.py full` and repeat with `-O`. The [final record](../V/standalone.log) uses exact rational ratios and explicit checks including signed-coordinate identities and the hybrid negative control. The 20,000-bit run passed 899,735 comparisons. Finite observations are not asymptotic evidence.
