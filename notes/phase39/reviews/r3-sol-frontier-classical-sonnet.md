# R3-Sonnet review: Phase 39 Wave I Sol deliverables (Frontier, Partitions & Classical)

Reviewer: R3-Sonnet (Claude Sonnet 5.5, high), independent cross-provider adversarial referee.
Base commit reviewed: `7d9607c`.
Branch: `t3/phase39-sol-frontier-review`.

**Cross-provider AI review is not independent human peer review.** This report is one model's adversarial check of another model's work. It supports triage and repair. It does not replace refereeing by mathematicians, and it changes no registry status or benchmark status.

## 1. Scope

| Track | Note | Script |
| --- | --- | --- |
| W1-E-Sol | [w1-moment-logs-sol.md](../w1-moment-logs-sol.md) | [phase39_moment_logs_sol.py](../../../scripts/phase39_moment_logs_sol.py) |
| W1-HI-Sol | [w1-partitions-states-sol.md](../w1-partitions-states-sol.md) | [phase39_partitions_states_sol.py](../../../scripts/phase39_partitions_states_sol.py) |
| W1-JKLM-Sol | [w1-classical-general-sol.md](../w1-classical-general-sol.md) | [phase39_classical_general_sol.py](../../../scripts/phase39_classical_general_sol.py) |

The reviewed notes and scripts were not edited. This file is the only deliverable.

## 2. Method and evidence

1. **Replay.** All three scripts were replayed under `python -B`, locally and on the build server `hail`. Outputs were byte-identical after normalising CRLF line endings. A local-versus-hail checksum mismatch traced to CRLF alone.
2. **Exactness.** Each script's AST audit (E, JKLM) and source audit (H, which bans all true division) passes. I found no float literal, no `float(...)` call and no true division in the three scripts. Arithmetic is `int` and `Fraction` throughout.
3. **Independent recomputation** (my own scripts, not the authors' code):
   - E: the five-term ln 2 identity (weights 44, −2, 2, −46, −43 on nodes −1/64, −1/16, 3/32, −1/8, 1/8); the rank certificates 1/4/1; the minimal support r+1 family with weights 1/(x_i Q′(x_i)); the growing-order family; the prime-band mass α = 1/2.
   - H: the square packets and their end corrections; the ray transducer cycles; the sparse-CRT obstruction at N=548, p=137; the partition collision count.
   - JKLM: the BBP rows at (L,b)=(24,4096); the divisor-summatory γ quotients and the Padé determinant; the Cahen/Sylvester continued fraction; the Newton laws; the cyclotomic family threshold K=13; the GF-179 zero run; the ± alphabet height 304374808.
4. **Proof re-derivation.** I re-derived each theorem's proof skeleton and checked quantifiers and edge cases (n=0, n=1, small primes, p² > M conditions, boundary windows).
5. **External-attribution audit.** I read the primary text for: DeVos–Goddyn–Mohar–Šámal (DGMŠ), Bourke–Hitchcock–Vinodchandran (BHV), Sondow, Brent–Johansson and Broadhurst. I checked internal references against `NormalityChecker/SmoothOrbit.lean` (`fixed_support_orbit_estimate`), `docs/registry/CC.toml` (CC-50), `docs/atlas/barriers.toml` (BA-04), `docs/registry/LS.toml` (LS-01) and the Phase 36/38 notes.
6. **Link and rendering check.** I checked relative links and anchors, and scanned the Markdown for literal TeX commands and stray characters.

### Severity definitions

- **Critical:** a stated result is false or unproven in a way that invalidates a headline claim.
- **Moderate:** a proof gap, a mis-scoped or mislabeled claim, or a verification that does not check what the prose says it checks.
- **Minor:** editorial, link, citation or clarity issue.

## 3. Summary of findings

| Track | Critical | Moderate | Minor | Verdict |
| --- | --- | --- | --- | --- |
| W1-E-Sol | 0 | 0 | 5 | Accept with repairs |
| W1-HI-Sol | 0 | 0 | 2 | Accept with repairs (effectively accept) |
| W1-JKLM-Sol | 0 | 3 | 4 | Accept with repairs |
| **Total** | **0** | **3** | **11** | |

No headline theorem was found false. The three Moderate items are scope, label and proof-completeness issues in the JKLM note.

## 4. Track E: common-cutoff ln 2 identities (accept with repairs)

**Verified.**
- The Fermat band reduction (p P_M ≡ P_h mod p for p² > M) and the resulting α = Σ_{P_h ≠ 0} 1/(h(h+1)).
- The grid identity (6) holds exactly. It gives α = 1/2, κ = 3, K₂ = 6, and rates (1/6, 1). The 2-adic depth and the radix-depth statements follow from the stated limits.
- The minimum support is r+1. The explicit family x_i = 2^{−i} − 1 with weights 1/(x_i Q′(x_i)) satisfies the first r moment conditions. The rank certificates 1/4/1 replay exactly.
- The growing-order family t_i = 2^{−(i+2)}, c = −1/4, z_i = c + (1+c)t_i with r = ⌊N^{1/12}⌋ gives ln q in [Ω(N^{3/4}), O(N^{11/12})] and radix depth Θ(N^{13/12}). I re-derived the exponent bookkeeping and found no error.
- The Bang–Zsigmondy, PNT, CC-50, BA-04, AC-01 and LS-01 attributions match the registry entries.

**Minor findings.**

- **E-m1 (editorial).** Stray backticks stand in for "§" at lines 232, 240, 373, 387, 458 and 460. The span 458–460 renders garbled. *Repair:* replace with "§" or plain "Section".
- **E-m2 (link).** The anchor `../phase16/nonflat-approximants.md#2-unbalanced-algebraic-trace-sources-m--a` does not resolve. *Repair:* point to the actual heading slug, or link the file without an anchor.
- **E-m3 (proof detail).** The positivity bound for n ≥ 2 omits the −2 node term. The conclusion still holds (my recomputation gives 2.3125 < 3), but the displayed bound is not the one actually used. *Repair:* include the term, or note that it only helps.
- **E-m4 (scope wording).** "Rate 1/6 per bit" is a rate of ln q per bit in nats. In bits it is about 0.240. The N = 96 sample shows the new identity at 15 odd bits against 16 for identity (6), so the improvement is only asymptotic. *Repair:* state the unit, and say the finite sample does not show an improvement.
- **E-m5 (stale reference).** The note states "Base commit 62524d8", but the reviewed base is `7d9607c`. *Repair:* update the base line.

## 5. Track HI: partitions and finite states (accept with repairs)

**Verified.**
- The discrepancy transfer (1) through Haar covariance, Koksma and Cauchy–Schwarz.
- The rational square packets with exact end corrections and the budget B = Σ √(qP) 2^{−j/2} 3^{−k/2}.
- The strong finite-state dimension argument through aligned block entropy.
- The ray transducer law u_{j+1} = cent(2^{d2^j+1} u_j + 1), the affine-cycle law and the local return lengths.
- The sparse CRT states: release locality ≤ 1 + ω_odd(n), the late-window height obstruction (8u ≡ 131, 3v ≡ 131 mod p) and the observation bounds (7)–(8). The N = 548, p = 137 instance replays exactly.
- **The positive dyadic partition bound M_N ≤ 2^{O(N/log log N)}.** I re-derived the chain: unit subset sums in Z/d, the triple-collision lemma, L(d), and the use of DGMŠ Theorem 1.6 (|Σ| ≥ |H| + (|H|/64) Σ ρ_j²). The cited theorem matches the note's use. I found no gap.

**Minor findings.**

- **H-m1 (verification regime).** The finite deadline replay runs with L = 6, where the candidate list is much larger than d. The collision estimate is vacuous until d ≥ 2^96. The note discloses this, but the replay does not exercise the proof regime. *Repair:* add one remark saying the replay checks the bookkeeping only, not the asymptotic estimate.
- **H-m2 (citation precision).** DGMŠ Theorem 1.6 is stated for a subset sum in an abelian group G with H the stabiliser. Cite Acta Arith. 129 (2007), Theorem 1.6, and state the specialisation to Z/d. The BHV characterisation of strong finite-state dimension (their Theorem 5.4) is proved for binary sequences. The note's "applies to a finite radix alphabet" is an unproved extension. *Repair:* add one sentence justifying the radix-b extension (for example, by an alphabet recoding or the same proof), or mark it as an extension.

## 6. Track JKLM: classical constants and general results (accept with repairs)

**Verified.**
- BBP-type rows at (L,b) = (24,4096). Numerically the rows equal π, ln 2, ln(3/2) and 672 ζ(3).
- The π² fibre (1−u)A + uB and the prime bands 24N and 12N.
- Mixed-order joint uniformity through `fixed_support_orbit_estimate` (`NormalityChecker/SmoothOrbit.lean`, line 207). The Lean statement matches how the note quotes it.
- The divisor-summatory γ quotients (72 poles) and the Padé reflection, determinant and gcd.
- The Newton laws for √2, φ and the plastic number.
- L: the dense cyclotomic family a_k = Σ 3^{−j} 2^{−2k·3^j}, with threshold K = 13. With the masks, equal dimension α is realised, sharp at 13 for the greedy covering. The two-prime NN cells and the F_p mantissa law replay.
- M: the Stoneham cubic correction; the C₁(3)³ gaps with the CRT modulus cost through Gauss sums.

### Moderate findings

**JKLM-M1 (K3: Cahen/Legendre exhaustiveness).**
- *Issue.* The note proves that the partial sums of the Cahen/Legendre series are convergents. The inference that only finitely many (or no) further convergents arise needs the converse: every convergent is a partial sum. This is the exhaustiveness step, and the note does not prove it. Numerically it holds: the continued fraction is [0; 1, 1, 1, 4, 9, 196, 16641, 639988804, …], and every convergent I tested is a partial sum. The cited arXiv:2009.14644 is Sondow's general alternating-series paper, not a Cahen paper, so the citation does not supply the step.
- *Consequence.* The finiteness conclusion rests on an unproved direction. The statement is probably true, so I rate this a proof gap, not a falsity.
- *Repair.* Prove exhaustiveness (the Sylvester recursion with the Legendre property gives q_{n+1} = q_n² − q_n + 1 type growth that forces each convergent to be a partial sum). Alternatively cite Davison–Shallit or Sondow precisely, or restrict the conclusion to what is proved.

**JKLM-M2 (L1: weak replay, strong headline).**
- *Issue.* The finite replay checks two scalar inequalities only. It does not replay the greedy covering or the gaps. The headline, "every equal pair is realized in a genuine dense cyclotomic family", is correct, but with K ≥ 13 the achievable set fills [0, 13 Σ a_k] ⊇ [0, 1). So any real target is attained, with a non-effective, α-dependent, non-sparse coefficient sequence. That sequence violates L2's N^{o(1)} hypothesis, so the family does not give the effective or sparse realisation a reader may infer.
- *Repair.* State this scope and the sharpness of 13 in the abstract. Add a replay of the greedy covering and the gap inequality for the stated K.

**JKLM-M3 (L3: evidence label hides an external input).**
- *Issue.* L3 is labelled "Paper proof using GF-179". It inherits External input: Li's oscillatory estimate (GF-126), through GF-179. The calibration constant is not computed. The range is only 1 ≤ M ≤ T^θ with θ < 1/2 and a constant O_{y,b}.
- *Repair.* Relabel as "Paper proof using External input (GF-126 / GF-179)". Record the range and the dependence of the constant in the statement.

### Minor findings

- **JKLM-m1 (citation and replay).** Broadhurst's formula (1) is mis-cited. It should be (48)–(49). The script checks the formal rank of the rows only. *Repair:* fix the equation numbers and add a value replay (the rows equal π, ln 2, ln(3/2) and 672 ζ(3), which I verified numerically).
- **JKLM-m2 (undefined term).** The table column "aliases" is undefined. *Repair:* define it or rename the column.
- **JKLM-m3 (J1 statement).** "In 6N < p ≤ 12N only 2p can contribute" holds for B (u = 1) only. A has pole order two there too (numerically verified). *Repair:* restrict the sentence to B, or treat A.
- **JKLM-m4 (M2 wording).** "Blocks of length at most two" is ambiguous: locally excluded runs have length ≤ 2, while admissible runs have length ≤ 7. *Repair:* state which runs are meant.
- **Shared item (counted once, under E-m5).** The JKLM note carries the same stale "Base commit 62524d8" line as the E note. The repair is the same and the item is counted once in the total of 11.

Per-track Minor counts used throughout: E 5, HI 2, JKLM 4 (m1–m4).

## 7. External-attribution audit

| Attribution | Status |
| --- | --- |
| DGMŠ Theorem 1.6 (|Σ| ≥ |H| + (|H|/64) Σ ρ_j²) | Confirmed against the paper; specialisation to Z/d needs one line (H-m2) |
| BHV Theorem 5.4 (strong finite-state dimension as block entropy) | Confirmed for binary sequences; radix-b extension unproved (H-m2) |
| Sondow, arXiv:2009.14644 | Real paper, but general alternating series; does not supply Cahen exhaustiveness (JKLM-M1) |
| Broadhurst BBP rows | Values confirmed numerically; equation number wrong (JKLM-m1) |
| Brent–Johansson / Brent–McMillan γ quotients | Components replayed; statements beyond those read not checked |
| Li oscillatory estimate (GF-126) | Not independently verified; inherited as External input (JKLM-M3) |
| CC-50, BA-04, LS-01, AC-01 | Match registry/atlas entries |
| `fixed_support_orbit_estimate` | Statement matches the note's quotation |

## 8. Residual risks and unverified items

- Li's oscillatory estimate (GF-126) and the internals of GF-179, GF-207 and GF-211 were not re-derived.
- The full J2 and L2 proof chains were checked only through the components I could test, not end to end.
- The Padé, Broadhurst and Sondow statements were checked only as far as I read them.
- The BHV extension to radix b is unproved here and in the note.
- The ± alphabet height 304374808 was verified only by my own sympy rank-and-solve, not by a second independent method.
- None of the three notes registers results in `docs/registry/` or runs the portal build. This is outside the scope of the deliverables and is recorded as a process note, not counted as a finding.
- Finite replays are finite certificates. They do not establish any asymptotic claim, and I have treated them only as such.

## 9. Verdicts

| Track | Verdict |
| --- | --- |
| W1-E-Sol | **Accept with repairs** (0 Critical, 0 Moderate, 5 Minor) |
| W1-HI-Sol | **Accept with repairs** (0 Critical, 0 Moderate, 2 Minor) |
| W1-JKLM-Sol | **Accept with repairs** (0 Critical, 3 Moderate, 4 Minor) |

**Totals: 0 Critical, 3 Moderate, 11 Minor.**

Recommended order of repair: JKLM-M1 (prove exhaustiveness), JKLM-M3 (relabel evidence), JKLM-M2 (scope statement and replay), then the Minor items.

Cross-provider AI review is not independent human peer review.
